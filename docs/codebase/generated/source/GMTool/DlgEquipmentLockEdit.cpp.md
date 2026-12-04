# RanSource/GMTool/DlgEquipmentLockEdit.cpp

Source: [RanSource/GMTool/DlgEquipmentLockEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp)

- Encoding: `utf-8-sig`; lines: 182
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L6) `DlgEquipmentLockEdit.h` — relative-exact: [RanSource/GMTool/DlgEquipmentLockEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L7) `.\DlgEquipmentLockEdit.h` — relative-exact: [RanSource/GMTool/DlgEquipmentLockEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L8) `PageEquipmentLock.h` — relative-exact: [RanSource/GMTool/PageEquipmentLock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageEquipmentLock.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L9) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L10) `Logic/GMToolData.h` — relative-exact: [RanSource/GMTool/Logic/GMToolData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L11) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L12) `Logic/GMToolOdbcBase.h` — relative-exact: [RanSource/GMTool/Logic/GMToolOdbcBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L13) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L19–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L19-L26) `CDlgEquipmentLockEdit::CDlgEquipmentLockEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgEquipmentLockEdit::IDD, pParent) , m_pParentWnd(NULL) , m_nDialogID(-1) , m_dwNum(0) , m_pData( NULL )` → [`CDlgEquipmentLockEdit`](../../symbols/d6.md#sym-d6e497e8b5be33ac1f3d901ce9e0c4f4e4430b2f)
- [L28–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L28-L35) `CDlgEquipmentLockEdit::CDlgEquipmentLockEdit(int nDialogID, DWORD dwNum, CWnd* pParent /*= NULL*/) : CDialog(CDlgEquipmentLockEdit::IDD, pParent) , m_pParentWnd(pParent) , m_nDialogID(nDialogID) , m_dwNum(dwNum) , m_pData( NULL )` → [`CDlgEquipmentLockEdit`](../../symbols/d6.md#sym-d6e497e8b5be33ac1f3d901ce9e0c4f4e4430b2f)
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L37-L40) `CDlgEquipmentLockEdit::~CDlgEquipmentLockEdit()` → [`~CDlgEquipmentLockEdit`](../../symbols/a0.md#sym-a00519e902ca80953180efd3b9a6f8593b7d6d82)
- [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L42-L45) `void CDlgEquipmentLockEdit::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L56–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L56-L82) `BOOL CDlgEquipmentLockEdit::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L84–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L84-L93) `void CDlgEquipmentLockEdit::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L95–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L95-L100) `void CDlgEquipmentLockEdit::OnOK()` → [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L102-L105) `void CDlgEquipmentLockEdit::OnCancel()` → [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768)
- [L107–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L107-L112) `void CDlgEquipmentLockEdit::OnBnClickedOk2()` → [`OnBnClickedOk2`](../../symbols/3e.md#sym-3e4ad03c427261b75bb965fff1f77ad751e991aa)
- [L114–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L114-L119) `void CDlgEquipmentLockEdit::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L121–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L121-L124) `void CDlgEquipmentLockEdit::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)
- [L126–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L126-L182) `BOOL CDlgEquipmentLockEdit::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)

### CDlgEquipmentLockEdit::CDlgEquipmentLockEdit — [L19–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L19-L26)

`CDlgEquipmentLockEdit::CDlgEquipmentLockEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgEquipmentLockEdit::IDD, pParent) , m_pParentWnd(NULL) , m_nDialogID(-1) , m_dwNum(0) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgEquipmentLockEdit::CDlgEquipmentLockEdit — [L28–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L28-L35)

`CDlgEquipmentLockEdit::CDlgEquipmentLockEdit(int nDialogID, DWORD dwNum, CWnd* pParent /*= NULL*/) : CDialog(CDlgEquipmentLockEdit::IDD, pParent) , m_pParentWnd(pParent) , m_nDialogID(nDialogID) , m_dwNum(dwNum) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgEquipmentLockEdit::~CDlgEquipmentLockEdit — [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L37-L40)

`CDlgEquipmentLockEdit::~CDlgEquipmentLockEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L39) **call_expression** `SAFE_DELETE( m_pData )`

### CDlgEquipmentLockEdit::DoDataExchange — [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L42-L45)

`void CDlgEquipmentLockEdit::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L44) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgEquipmentLockEdit::OnInitDialog — [L56–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L56-L82)

`BOOL CDlgEquipmentLockEdit::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L58) **call_expression** `CDialog::OnInitDialog()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L60) **assignment_expression** `m_pData = new SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L60) **new_expression** `new SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L62) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L62) **call_expression** `CGMToolOdbcBase::GetInstance()->EquipmentLock_Get( m_dwNum, m_pData )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L62) **init_declarator** `nRETURN = CGMToolOdbcBase::GetInstance()->EquipmentLock_Get( m_dwNum, m_pData )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L63) **binary_expression** `nRETURN != DB_OK`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L63) **if_statement** `if ( nRETURN != DB_OK )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L64) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", m_dwNum )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L64) **call_expression** `GetSafeHwnd()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L65) **return_statement** `return TRUE;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L68) **if_statement** `if ( m_pData )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L70) **call_expression** `SetWin_Num_int( this, IDC_EQUIPMENT_LOCK_EDIT_NUM, m_pData->dwNum )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L71) **call_expression** `SetWin_Num_int( this, IDC_EQUIPMENT_LOCK_EDIT_CHANUM, m_pData->dwChaNum )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L72) **call_expression** `SetWin_Text( this, IDC_EQUIPMENT_LOCK_EDIT_CHANAME, m_pData->szChaName )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L73) **call_expression** `SetWin_Text( this, IDC_EQUIPMENT_LOCK_EDIT_EPASS, m_pData->szEPin )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L74) **call_expression** `SetWin_Text( this, IDC_EQUIPMENT_LOCK_EDIT_DATE, _HLIB::cstring_timet12( m_pData->tDate ).GetString() )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L74) **call_expression** `_HLIB::cstring_timet12( m_pData->tDate )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L74) **call_expression** `_HLIB::cstring_timet12( m_pData->tDate ).GetString()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L77) **call_expression** `strWindowText.Format( "<string>", m_pData->dwChaNum, m_pData->szChaName )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L78) **call_expression** `SetWindowText( strWindowText.GetString() )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L78) **call_expression** `strWindowText.GetString()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L81) **return_statement** `return TRUE;`

### CDlgEquipmentLockEdit::PostNcDestroy — [L84–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L84-L93)

`void CDlgEquipmentLockEdit::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L86) **call_expression** `CDialog::PostNcDestroy()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L88) **if_statement** `if ( m_pParentWnd )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L89) **call_expression** `((CPageEquipmentLock*)m_pParentWnd)->DialogDeleteID(m_nDialogID)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L89) **cast_expression** `(CPageEquipmentLock*)m_pParentWnd`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L92) **delete_expression** `delete this`

### CDlgEquipmentLockEdit::OnOK — [L95–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L95-L100)

`void CDlgEquipmentLockEdit::OnOK()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L97) **call_expression** `UpdateData(true)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L97) **if_statement** `if(UpdateData(true))`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L98) **call_expression** `DestroyWindow()`

### CDlgEquipmentLockEdit::OnCancel — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L102-L105)

`void CDlgEquipmentLockEdit::OnCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L104) **call_expression** `DestroyWindow()`

### CDlgEquipmentLockEdit::OnBnClickedOk2 — [L107–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L107-L112)

`void CDlgEquipmentLockEdit::OnBnClickedOk2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L109) **call_expression** `DataSave()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L109) **if_statement** `if ( DataSave())`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L110) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L110) **call_expression** `GetSafeHwnd()`

### CDlgEquipmentLockEdit::OnBnClickedOk — [L114–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L114-L119)

`void CDlgEquipmentLockEdit::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L116) **call_expression** `DataSave()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L116) **if_statement** `if ( DataSave())`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L117) **call_expression** `OnOK()`

### CDlgEquipmentLockEdit::OnBnClickedCancel — [L121–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L121-L124)

`void CDlgEquipmentLockEdit::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L123) **call_expression** `OnCancel()`

### CDlgEquipmentLockEdit::DataSave — [L126–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L126-L182)

`BOOL CDlgEquipmentLockEdit::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L128) **if_statement** `if ( !m_pData )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L128) **unary_expression** `!m_pData`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L129) **return_statement** `return FALSE;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L132) **call_expression** `GetWin_Text( this, IDC_EQUIPMENT_LOCK_EDIT_CHANAME )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L132) **init_declarator** `strName = GetWin_Text( this, IDC_EQUIPMENT_LOCK_EDIT_CHANAME )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L133) **call_expression** `GetWin_Text( this, IDC_EQUIPMENT_LOCK_EDIT_EPASS )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L133) **init_declarator** `strPass = GetWin_Text( this, IDC_EQUIPMENT_LOCK_EDIT_EPASS )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L135) **binary_expression** `strName.size() < MIN_CHAR_ID`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L135) **binary_expression** `strName.size() < MIN_CHAR_ID \|\| strName.size() > MAX_CHAR_ID`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L135) **binary_expression** `strName.size() > MAX_CHAR_ID`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L135) **call_expression** `strName.size()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L135) **if_statement** `if ( strName.size() < MIN_CHAR_ID \|\| strName.size() > MAX_CHAR_ID )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L136) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", MIN_CHAR_ID, MAX_CHAR_ID )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L136) **call_expression** `GetSafeHwnd()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L137) **call_expression** `GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_CHANAME)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L137) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_CHANAME))`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L138) **return_statement** `return FALSE;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L141) **binary_expression** `strPass.size() < CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L141) **binary_expression** `strPass.size() < CHAR_EQUIPMENT_LOCK_PASS_SIZE \|\| strPass.size() > CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L141) **binary_expression** `strPass.size() > CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L141) **call_expression** `strPass.size()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L141) **if_statement** `if ( strPass.size() < CHAR_EQUIPMENT_LOCK_PASS_SIZE \|\| strPass.size() > CHAR_EQUIPMENT_LOCK_PASS_SIZE )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L142) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", CHAR_EQUIPMENT_LOCK_PASS_SIZE, CHAR_EQUIPMENT_LOCK_PASS_SIZE )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L142) **call_expression** `GetSafeHwnd()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L143) **call_expression** `GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_EPASS)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L143) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_EPASS))`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L144) **return_statement** `return FALSE;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L147) **call_expression** `GMTOOL_GLOBAL::IsBadString( strName.c_str() )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L147) **call_expression** `strName.c_str()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L147) **if_statement** `if ( GMTOOL_GLOBAL::IsBadString( strName.c_str() ) )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L148) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L148) **call_expression** `GetSafeHwnd()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L149) **call_expression** `GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_CHANAME)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L149) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_CHANAME))`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L150) **return_statement** `return FALSE;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L153) **call_expression** `GMTOOL_GLOBAL::IsBadString2( strName.c_str() )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L153) **call_expression** `strName.c_str()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L153) **if_statement** `if ( GMTOOL_GLOBAL::IsBadString2( strName.c_str() ) )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L154) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L154) **call_expression** `GetSafeHwnd()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L155) **call_expression** `GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_CHANAME)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L155) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_CHANAME))`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L156) **return_statement** `return FALSE;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L159) **call_expression** `GMTOOL_GLOBAL::IsBadString( strPass.c_str() )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L159) **call_expression** `strPass.c_str()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L159) **if_statement** `if ( GMTOOL_GLOBAL::IsBadString( strPass.c_str() ) )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L160) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L160) **call_expression** `GetSafeHwnd()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L161) **call_expression** `GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_EPASS)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L161) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_EPASS))`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L162) **return_statement** `return FALSE;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L165) **call_expression** `GMTOOL_GLOBAL::IsBadString2( strPass.c_str() )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L165) **call_expression** `strPass.c_str()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L165) **if_statement** `if ( GMTOOL_GLOBAL::IsBadString2( strPass.c_str() ) )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L166) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L166) **call_expression** `GetSafeHwnd()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L167) **call_expression** `GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_EPASS)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L167) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_EQUIPMENT_LOCK_EDIT_EPASS))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L168) **return_statement** `return FALSE;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L171) **assignment_expression** `m_pData->dwChaNum = GetWin_Num_int( this, IDC_EQUIPMENT_LOCK_EDIT_CHANUM )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L171) **call_expression** `GetWin_Num_int( this, IDC_EQUIPMENT_LOCK_EDIT_CHANUM )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L172) **binary_expression** `CHR_ID_LENGTH+1`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L172) **call_expression** `StringCchCopy( m_pData->szChaName, CHR_ID_LENGTH+1, strName.c_str() )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L172) **call_expression** `strName.c_str()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L173) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L173) **call_expression** `StringCchCopy( m_pData->szEPin, CHAR_EQUIPMENT_LOCK_PASS_SIZE+1, strPass.c_str() )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L173) **call_expression** `strPass.c_str()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L175) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L175) **call_expression** `CGMToolOdbcBase::GetInstance()->EquipmentLock_Save( m_pData )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L175) **init_declarator** `nRETURN = CGMToolOdbcBase::GetInstance()->EquipmentLock_Save( m_pData )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L176) **binary_expression** `nRETURN != DB_OK`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L176) **if_statement** `if( nRETURN != DB_OK )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L177) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", m_dwNum )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L177) **call_expression** `GetSafeHwnd()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L178) **return_statement** `return FALSE;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L181) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L18) **call_expression** `IMPLEMENT_DYNAMIC(CDlgEquipmentLockEdit, CDialog)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L48) **call_expression** `BEGIN_MESSAGE_MAP(CDlgEquipmentLockEdit, CDialog)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L49) **call_expression** `ON_BN_CLICKED(IDOK2, OnBnClickedOk2)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L50) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L51) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L52) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L48)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L109), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L116)
- [`DestroyWindow`](../../symbols/8c.md#sym-8c13ab8d1e1e9cb414fd9695011b4351ec1ad441): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L98), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L104)
- [`DialogDeleteID`](../../symbols/6b.md#sym-6b6e55c23f80862333c893acbbc004b49bbe72d9): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L89)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L44)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L52)
- [`EquipmentLock_Get`](../../symbols/69.md#sym-69589070d052ce933a0ad01774a0476dff89e608): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L62)
- [`EquipmentLock_Save`](../../symbols/1e.md#sym-1e64d1832526a5be9d88a291fd21b5e4e0be70b4): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L175)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L77)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L137), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L143), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L149), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L155), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L161), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L167)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L62), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L175)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L64), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L110), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L136), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L142), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L148), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L154), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L160), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L166), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L177)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L74), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L78)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L171)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L132), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L133)
- [`GotoDlgCtrl`](../../symbols/b9.md#sym-b94aa393dcacdb444cdda64893c52becaef05bb0): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L137), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L143), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L149), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L155), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L161), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L167)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L18)
- [`IsBadString`](../../symbols/88.md#sym-880703e64c5bf37548390e38caf12afa3961483d): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L147), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L159)
- [`IsBadString2`](../../symbols/49.md#sym-4978650e646f7838b503c39f3784462d6f2358df): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L153), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L165)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L64), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L110), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L136), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L142), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L148), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L154), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L160), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L166), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L177)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L51)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L123)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L58)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L117)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L86)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L39)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L71)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L74)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L78)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L172), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L173)
- [`UpdateData`](../../symbols/f0.md#sym-f04017512076a443613226bde3706aaf12b80c17): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L97)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L147), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L153), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L159), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L165), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L172), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L173)
- [`cstring_timet12`](../../symbols/b5.md#sym-b5880446ef00a0b1e105c472d897382a739203d7): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L74)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L135), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L141)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L19) `CDlgEquipmentLockEdit::CDlgEquipmentLockEdit(CWnd* pParent )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L22) `, m_nDialogID(-1)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L28) `CDlgEquipmentLockEdit::CDlgEquipmentLockEdit(int nDialogID, DWORD dwNum, CWnd* pParent )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgEquipmentLockEdit.cpp#L42) `void CDlgEquipmentLockEdit::DoDataExchange(CDataExchange* pDX)`
