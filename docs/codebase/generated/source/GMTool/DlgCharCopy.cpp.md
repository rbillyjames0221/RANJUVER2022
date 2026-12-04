# RanSource/GMTool/DlgCharCopy.cpp

Source: [RanSource/GMTool/DlgCharCopy.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp)

- Encoding: `utf-8-sig`; lines: 161
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L6) `DlgCharCopy.h` — relative-exact: [RanSource/GMTool/DlgCharCopy.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L7) `GLCharData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L9) `Logic/GMToolOdbcBase.h` — relative-exact: [RanSource/GMTool/Logic/GMToolOdbcBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L10) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L11) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)

## Function list
- [L18–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L18-L31) `CDlgCharCopy::CDlgCharCopy(CWnd* pParent /*=NULL*/, DWORD dwCHARID /*= SNATIVEID::ID_NULL*/, DWORD dwUSERID /*= SNATIVEID::ID_NULL */, std::string strNAME /*= "<string>"*/) : CDialog(CDlgCharCopy::IDD, pParent) , m_dwCHARID(SNATIVEID::ID_NULL) , m_dwUSERID(SNATIVEID::ID_NULL) , m_strNAME("<string>") , m_pData(NULL)` → [`CDlgCharCopy`](../../symbols/a0.md#sym-a067a77acf563f9a3d5ec0bb4bd6ebebbc6afdf3)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L33-L36) `CDlgCharCopy::~CDlgCharCopy()` → [`~CDlgCharCopy`](../../symbols/42.md#sym-4292cb27726654d8c1f01fdac9893803cbc6b0d7)
- [L38–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L38-L41) `void CDlgCharCopy::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L52–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L52-L71) `BOOL CDlgCharCopy::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L73–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L73-L91) `BOOL CDlgCharCopy::CheckUser()` → [`CheckUser`](../../symbols/04.md#sym-0421b1a65e1895a4490a5cefb0d573e3648b6b0b)
- [L93–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L93-L125) `BOOL CDlgCharCopy::CheckName()` → [`CheckName`](../../symbols/d5.md#sym-d503aabeb9db81a544321d4557bfd5b82da1795b)
- [L127–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L127-L132) `void CDlgCharCopy::OnBnClickedCopyButtonCheckuser()` → [`OnBnClickedCopyButtonCheckuser`](../../symbols/96.md#sym-96a01805a554ab4b49d1da8e490e8f4a1c6ed64e)
- [L134–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L134-L139) `void CDlgCharCopy::OnBnClickedCopyButtonCheckname()` → [`OnBnClickedCopyButtonCheckname`](../../symbols/85.md#sym-85d28050ed05a47f215f58450536ccdea7062c5c)
- [L141–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L141-L161) `void CDlgCharCopy::OnBnClickedCopyButtonCopy()` → [`OnBnClickedCopyButtonCopy`](../../symbols/35.md#sym-35d9c38b4cc1ff975a76bca2e7ccb8f598a9251d)

### CDlgCharCopy::CDlgCharCopy — [L18–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L18-L31)

`CDlgCharCopy::CDlgCharCopy(CWnd* pParent /*=NULL*/, DWORD dwCHARID /*= SNATIVEID::ID_NULL*/, DWORD dwUSERID /*= SNATIVEID::ID_NULL */, std::string strNAME /*= "<string>"*/) : CDialog(CDlgCharCopy::IDD, pParent) , m_dwCHARID(SNATIVEID::ID_NULL) , m_dwUSERID(SNATIVEID::ID_NULL) , m_strNAME("<string>") , m_pData(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L28) **assignment_expression** `m_dwCHARID = dwCHARID`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L29) **assignment_expression** `m_dwUSERID = dwUSERID`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L30) **assignment_expression** `m_strNAME = strNAME.c_str()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L30) **call_expression** `strNAME.c_str()`

### CDlgCharCopy::~CDlgCharCopy — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L33-L36)

`CDlgCharCopy::~CDlgCharCopy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L35) **call_expression** `SAFE_DELETE( m_pData )`

### CDlgCharCopy::DoDataExchange — [L38–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L38-L41)

`void CDlgCharCopy::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L40) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgCharCopy::OnInitDialog — [L52–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L52-L71)

`BOOL CDlgCharCopy::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L54) **call_expression** `CDialog::OnInitDialog()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L56) **assignment_expression** `m_pData = new SCHARDATA2`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L56) **new_expression** `new SCHARDATA2`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L58) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L58) **call_expression** `CGMToolOdbcBase::GetInstance()->CharDataGet( m_dwUSERID, m_dwCHARID, m_pData )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L58) **init_declarator** `nRETURN = CGMToolOdbcBase::GetInstance()->CharDataGet( m_dwUSERID, m_dwCHARID, m_pData )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L59) **binary_expression** `nRETURN != DB_OK`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L59) **if_statement** `if ( nRETURN != DB_OK )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L60) **call_expression** `SAFE_DELETE( m_pData )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L61) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", m_dwUSERID, m_dwCHARID, m_strNAME.c_str() )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L61) **call_expression** `GetSafeHwnd()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L61) **call_expression** `m_strNAME.c_str()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L62) **return_statement** `return TRUE;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L65) **call_expression** `SetWin_Num_int( this, IDC_COPY_CHARUSER, m_pData->GetUserID() )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L65) **call_expression** `m_pData->GetUserID()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L66) **call_expression** `SetWin_Num_int( this, IDC_COPY_CHARID, m_pData->m_dwCharID )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L67) **call_expression** `SetWin_Text( this, IDC_COPY_CHARNAME, m_pData->m_szName )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L68) **call_expression** `SetWin_Text( this, IDC_COPY_NEWNAME, m_pData->m_szName )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L70) **return_statement** `return TRUE;`

### CDlgCharCopy::CheckUser — [L73–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L73-L91)

`BOOL CDlgCharCopy::CheckUser()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L75) **call_expression** `GetWin_Num_int( this, IDC_COPY_NEWUSER )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L75) **init_declarator** `nUSER = GetWin_Num_int( this, IDC_COPY_NEWUSER )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L76) **binary_expression** `nUSER <= 0`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L76) **if_statement** `if ( nUSER <= 0 )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L77) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", nUSER )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L77) **call_expression** `GetSafeHwnd()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L78) **call_expression** `GetDlgItem(IDC_COPY_NEWUSER)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L78) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_COPY_NEWUSER))`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L79) **return_statement** `return FALSE;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L83) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L83) **call_expression** `CGMToolOdbcBase::GetInstance()->UserDataGet( nUSER, &sUser )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L83) **init_declarator** `nReturn = CGMToolOdbcBase::GetInstance()->UserDataGet( nUSER, &sUser )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L84) **binary_expression** `nReturn != DB_OK`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L84) **if_statement** `if ( nReturn != DB_OK )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L85) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", nUSER )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L85) **call_expression** `GetSafeHwnd()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L86) **call_expression** `GetDlgItem(IDC_COPY_NEWUSER)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L86) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_COPY_NEWUSER))`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L87) **return_statement** `return FALSE;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L90) **return_statement** `return TRUE;`

### CDlgCharCopy::CheckName — [L93–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L93-L125)

`BOOL CDlgCharCopy::CheckName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L95) **call_expression** `GetWin_Text( this, IDC_COPY_NEWNAME )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L95) **init_declarator** `strName = GetWin_Text( this, IDC_COPY_NEWNAME )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L97) **binary_expression** `strName.size() < MIN_CHAR_ID`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L97) **binary_expression** `strName.size() < MIN_CHAR_ID \|\| strName.size() > MAX_CHAR_ID`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L97) **binary_expression** `strName.size() > MAX_CHAR_ID`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L97) **call_expression** `strName.size()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L97) **if_statement** `if ( strName.size() < MIN_CHAR_ID \|\| strName.size() > MAX_CHAR_ID )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L98) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", MIN_CHAR_ID, MAX_CHAR_ID )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L98) **call_expression** `GetSafeHwnd()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L99) **call_expression** `GetDlgItem(IDC_COPY_NEWNAME)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L99) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_COPY_NEWNAME))`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L100) **return_statement** `return FALSE;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L103) **call_expression** `GMTOOL_GLOBAL::IsBadString( strName.c_str() )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L103) **call_expression** `strName.c_str()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L103) **if_statement** `if ( GMTOOL_GLOBAL::IsBadString( strName.c_str() ) )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L104) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L104) **call_expression** `GetSafeHwnd()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L105) **call_expression** `GetDlgItem(IDC_COPY_NEWNAME)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L105) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_COPY_NEWNAME))`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L106) **return_statement** `return FALSE;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L109) **init_declarator** `bExist = FALSE`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L110) **init_declarator** `nChaNum = 0`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L111) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L111) **call_expression** `CGMToolOdbcBase::GetInstance()->CharNameCheck( strName.c_str(), bExist, nChaNum )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L111) **call_expression** `strName.c_str()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L111) **init_declarator** `nReturn = CGMToolOdbcBase::GetInstance()->CharNameCheck( strName.c_str(), bExist, nChaNum )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L112) **binary_expression** `nReturn == DB_ERROR`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L112) **if_statement** `if ( nReturn == DB_ERROR )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L113) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L113) **call_expression** `GetSafeHwnd()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L114) **return_statement** `return FALSE;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L117) **if_statement** `if( bExist )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L119) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strName.c_str(), nChaNum )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L119) **call_expression** `GetSafeHwnd()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L119) **call_expression** `strName.c_str()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L120) **call_expression** `GetDlgItem(IDC_COPY_NEWNAME)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L120) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_COPY_NEWNAME))`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L121) **return_statement** `return FALSE;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L124) **return_statement** `return TRUE;`

### CDlgCharCopy::OnBnClickedCopyButtonCheckuser — [L127–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L127-L132)

`void CDlgCharCopy::OnBnClickedCopyButtonCheckuser()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L129) **call_expression** `CheckUser()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L129) **if_statement** `if ( CheckUser() )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L130) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L130) **call_expression** `GetSafeHwnd()`

### CDlgCharCopy::OnBnClickedCopyButtonCheckname — [L134–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L134-L139)

`void CDlgCharCopy::OnBnClickedCopyButtonCheckname()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L136) **call_expression** `CheckName()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L136) **if_statement** `if ( CheckName() )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L137) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L137) **call_expression** `GetSafeHwnd()`

### CDlgCharCopy::OnBnClickedCopyButtonCopy — [L141–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L141-L161)

`void CDlgCharCopy::OnBnClickedCopyButtonCopy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L143) **if_statement** `if ( !m_pData )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L143) **return_statement** `return;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L143) **unary_expression** `!m_pData`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L144) **call_expression** `CheckUser()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L144) **if_statement** `if ( !CheckUser() )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L144) **return_statement** `return;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L144) **unary_expression** `!CheckUser()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L145) **call_expression** `CheckName()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L145) **if_statement** `if ( !CheckName() )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L145) **return_statement** `return;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L145) **unary_expression** `!CheckName()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L147) **call_expression** `GetWin_Num_int( this, IDC_COPY_NEWUSER )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L147) **init_declarator** `nUSER = GetWin_Num_int( this, IDC_COPY_NEWUSER )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L148) **call_expression** `GetWin_Text( this, IDC_COPY_NEWNAME )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L148) **init_declarator** `strName = GetWin_Text( this, IDC_COPY_NEWNAME )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L150) **call_expression** `StringCchCopy( m_pData->m_szName, CHAR_SZNAME, strName.c_str() )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L150) **call_expression** `strName.c_str()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L151) **call_expression** `StringCchCopy( m_pData->m_szNick, CHAR_SZNAME, "<string>" )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L152) **assignment_expression** `m_pData->m_dwGuild = CLUB_NULL`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L154) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L154) **call_expression** `CGMToolOdbcBase::GetInstance()->CharDataCopy( nUSER, m_pData )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L154) **init_declarator** `nReturn = CGMToolOdbcBase::GetInstance()->CharDataCopy( nUSER, m_pData )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L155) **binary_expression** `nReturn != DB_OK`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L155) **if_statement** `if ( nReturn != DB_OK )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L156) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L156) **call_expression** `GetSafeHwnd()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L157) **return_statement** `return;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L160) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L160) **call_expression** `GetSafeHwnd()`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L16) **call_expression** `IMPLEMENT_DYNAMIC(CDlgCharCopy, CDialog)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L44) **call_expression** `BEGIN_MESSAGE_MAP(CDlgCharCopy, CDialog)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_COPY_BUTTON_CHECKUSER, OnBnClickedCopyButtonCheckuser)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_COPY_BUTTON_CHECKNAME, OnBnClickedCopyButtonCheckname)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_COPY_BUTTON_COPY, OnBnClickedCopyButtonCopy)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L48) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L44)
- [`CharDataCopy`](../../symbols/b0.md#sym-b04a46a65de7af9694731c40c569cb53931e2c4e): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L154)
- [`CharDataGet`](../../symbols/6b.md#sym-6b65a12d5162ee5dff05e5513115a41a25f7eed1): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L58)
- [`CharNameCheck`](../../symbols/96.md#sym-96708d83dfaaeffb5ed5991d09ce00d2c935405a): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L111)
- [`CheckName`](../../symbols/d5.md#sym-d503aabeb9db81a544321d4557bfd5b82da1795b): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L136), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L145)
- [`CheckUser`](../../symbols/04.md#sym-0421b1a65e1895a4490a5cefb0d573e3648b6b0b): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L129), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L144)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L40)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L48)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L78), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L86), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L99), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L105), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L120)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L58), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L83), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L111), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L154)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L61), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L77), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L85), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L98), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L104), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L113), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L119), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L130), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L137), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L156), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L160)
- [`GetUserID`](../../symbols/2f.md#sym-2fbc44262dcb31ee38ec147b4132b8977fb71c7b): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L65)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L75), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L147)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L95), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L148)
- [`GotoDlgCtrl`](../../symbols/b9.md#sym-b94aa393dcacdb444cdda64893c52becaef05bb0): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L78), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L86), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L99), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L105), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L120)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L16)
- [`IsBadString`](../../symbols/88.md#sym-880703e64c5bf37548390e38caf12afa3961483d): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L103)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L61), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L77), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L85), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L98), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L104), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L113), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L119), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L130), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L137), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L156), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L160)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L47)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L54)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L35), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L60)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L66)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L68)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L150), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L151)
- [`UserDataGet`](../../symbols/49.md#sym-4992b60efacda4ba187910584955e7a6f3009da8): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L83)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L30), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L61), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L103), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L111), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L119), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L150)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L97)

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L18) `CDlgCharCopy::CDlgCharCopy(CWnd* pParent ,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgCharCopy.cpp#L38) `void CDlgCharCopy::DoDataExchange(CDataExchange* pDX)`
