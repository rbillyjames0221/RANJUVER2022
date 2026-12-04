# RanSource/GMTool/DlgUserItemBank.cpp

Source: [RanSource/GMTool/DlgUserItemBank.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp)

- Encoding: `utf-8-sig`; lines: 207
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L6) `DlgUserItemBank.h` — relative-exact: [RanSource/GMTool/DlgUserItemBank.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L9) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L10) `PageUser.h` — relative-exact: [RanSource/GMTool/PageUser.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PageUser.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L11) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L12) `Logic/GMToolOdbcBase.h` — relative-exact: [RanSource/GMTool/Logic/GMToolOdbcBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L13) `Logic/GMToolShopData.h` — relative-exact: [RanSource/GMTool/Logic/GMToolShopData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolShopData.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L14) `Logic/GMToolOdbcBase.h` — relative-exact: [RanSource/GMTool/Logic/GMToolOdbcBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L15) `DlgShopItemList.h` — relative-exact: [RanSource/GMTool/DlgShopItemList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemList.h)

## Function list
- [L22–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L22-L29) `CDlgUserItemBank::CDlgUserItemBank(CWnd* pParent /*=NULL*/) : CDialog(CDlgUserItemBank::IDD, pParent) , m_pParentWnd(NULL) , m_nDialogID(-1) , m_dwID(0) , m_strNAME("<string>")` → [`CDlgUserItemBank`](../../symbols/4f.md#sym-4f42ccb3d259b528c994ae43da9af07ddcc7d85e)
- [L31–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L31-L38) `CDlgUserItemBank::CDlgUserItemBank(int nDialogID, DWORD dwID, std::string strNAME, CWnd* pParent /*= NULL*/) : CDialog(CDlgUserItemBank::IDD, pParent) , m_pParentWnd(pParent) , m_nDialogID(nDialogID) , m_dwID(dwID) , m_strNAME(strNAME)` → [`CDlgUserItemBank`](../../symbols/4f.md#sym-4f42ccb3d259b528c994ae43da9af07ddcc7d85e)
- [L40–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L40-L42) `CDlgUserItemBank::~CDlgUserItemBank()` → [`~CDlgUserItemBank`](../../symbols/31.md#sym-317e08c00d75d38bf518ee0c02f0e332f6dff3ed)
- [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L44-L48) `void CDlgUserItemBank::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L61–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L61-L85) `BOOL CDlgUserItemBank::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L87–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L87-L96) `void CDlgUserItemBank::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L98–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L98-L103) `void CDlgUserItemBank::OnOK()` → [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d)
- [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L105-L108) `void CDlgUserItemBank::OnCancel()` → [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768)
- [L110–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L110-L118) `void CDlgUserItemBank::DataGet()` → [`DataGet`](../../symbols/99.md#sym-9972a08709eaf9ccd9e1b0815de75ac2a4a3b998)
- [L120–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L120-L140) `void CDlgUserItemBank::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L142-L146) `void CDlgUserItemBank::OnBnClickedUserItembankButtonRefresh()` → [`OnBnClickedUserItembankButtonRefresh`](../../symbols/76.md#sym-768152cad76d14e6ad556be667c6a2ab543eaed3)
- [L148–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L148-L163) `void CDlgUserItemBank::OnBnClickedUserItembankButtonInsertitem()` → [`OnBnClickedUserItembankButtonInsertitem`](../../symbols/3f.md#sym-3f536940bad84c12bebd1182d8b7475b017d7016)
- [L165–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L165-L190) `void CDlgUserItemBank::OnBnClickedUserItembankButtonDelete()` → [`OnBnClickedUserItembankButtonDelete`](../../symbols/40.md#sym-40d624a413bf98af95549910f8ccd416d064f76f)
- [L192–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L192-L202) `void CDlgUserItemBank::OnBnClickedUserItembankButtonClear()` → [`OnBnClickedUserItembankButtonClear`](../../symbols/af.md#sym-afdc47caab81a895e0490b83391331c3a784fcda)
- [L204–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L204-L207) `void CDlgUserItemBank::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)

### CDlgUserItemBank::CDlgUserItemBank — [L22–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L22-L29)

`CDlgUserItemBank::CDlgUserItemBank(CWnd* pParent /*=NULL*/) : CDialog(CDlgUserItemBank::IDD, pParent) , m_pParentWnd(NULL) , m_nDialogID(-1) , m_dwID(0) , m_strNAME("<string>")`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgUserItemBank::CDlgUserItemBank — [L31–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L31-L38)

`CDlgUserItemBank::CDlgUserItemBank(int nDialogID, DWORD dwID, std::string strNAME, CWnd* pParent /*= NULL*/) : CDialog(CDlgUserItemBank::IDD, pParent) , m_pParentWnd(pParent) , m_nDialogID(nDialogID) , m_dwID(dwID) , m_strNAME(strNAME)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgUserItemBank::~CDlgUserItemBank — [L40–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L40-L42)

`CDlgUserItemBank::~CDlgUserItemBank()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgUserItemBank::DoDataExchange — [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L44-L48)

`void CDlgUserItemBank::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L46) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L47) **call_expression** `DDX_Control(pDX, IDC_LIST_USER_ITEMBANK, m_List )`

### CDlgUserItemBank::OnInitDialog — [L61–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L61-L85)

`BOOL CDlgUserItemBank::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L63) **call_expression** `CDialog::OnInitDialog()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L66) **call_expression** `m_strNAME.c_str()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L66) **call_expression** `strWindowText.Format( "<string>", m_dwID, m_strNAME.c_str() )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L67) **call_expression** `SetWindowText( strWindowText.GetString() )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L67) **call_expression** `strWindowText.GetString()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L69) **call_expression** `SetWin_Num_int( this, IDC_USER_ITEMBANK_EDIT_NUM, m_dwID )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L70) **call_expression** `SetWin_Text( this, IDC_USER_ITEMBANK_EDIT_NAME, m_strNAME.c_str() )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L70) **call_expression** `m_strNAME.c_str()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L73) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L73) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L73) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L73) **call_expression** `m_List.GetExtendedStyle()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L73) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L74) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L75) **binary_expression** `( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L75) **binary_expression** `5* ( rectCtrl.right - rectCtrl.left )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L75) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L75) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L76) **binary_expression** `( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L76) **binary_expression** `20* ( rectCtrl.right - rectCtrl.left )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L76) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L76) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L77) **binary_expression** `( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L77) **binary_expression** `15* ( rectCtrl.right - rectCtrl.left )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L77) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L77) **call_expression** `m_List.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L78) **binary_expression** `( 30* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L78) **binary_expression** `30* ( rectCtrl.right - rectCtrl.left )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L78) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L78) **call_expression** `m_List.InsertColumn( 3, "<string>", LVCFMT_LEFT, ( 30* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L79) **binary_expression** `( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L79) **binary_expression** `25* ( rectCtrl.right - rectCtrl.left )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L79) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L79) **call_expression** `m_List.InsertColumn( 4, "<string>", LVCFMT_LEFT, ( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L81) **call_expression** `DataGet()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L82) **call_expression** `DataShow()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L84) **return_statement** `return TRUE;`

### CDlgUserItemBank::PostNcDestroy — [L87–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L87-L96)

`void CDlgUserItemBank::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L89) **call_expression** `CDialog::PostNcDestroy()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L91) **if_statement** `if ( m_pParentWnd )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L92) **call_expression** `((CPageUser*)m_pParentWnd)->DialogDeleteID(m_nDialogID)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L92) **cast_expression** `(CPageUser*)m_pParentWnd`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L95) **delete_expression** `delete this`

### CDlgUserItemBank::OnOK — [L98–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L98-L103)

`void CDlgUserItemBank::OnOK()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L100) **call_expression** `UpdateData(true)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L100) **if_statement** `if(UpdateData(true))`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L101) **call_expression** `DestroyWindow()`

### CDlgUserItemBank::OnCancel — [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L105-L108)

`void CDlgUserItemBank::OnCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L107) **call_expression** `DestroyWindow()`

### CDlgUserItemBank::DataGet — [L110–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L110-L118)

`void CDlgUserItemBank::DataGet()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L112) **call_expression** `m_mapUserBank.clear()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L114) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L114) **call_expression** `CGMToolOdbcBase::GetInstance()->UserBankGet( m_strNAME.c_str(), m_mapUserBank )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L114) **call_expression** `m_strNAME.c_str()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L114) **init_declarator** `nRESULT = CGMToolOdbcBase::GetInstance()->UserBankGet( m_strNAME.c_str(), m_mapUserBank )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L115) **binary_expression** `nRESULT == DB_ERROR`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L115) **if_statement** `if ( nRESULT == DB_ERROR )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L116) **call_expression** `CDebugSet::MsgBox( "<string>", m_dwID, m_strNAME.c_str() )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L116) **call_expression** `m_strNAME.c_str()`

### CDlgUserItemBank::DataShow — [L120–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L120-L140)

`void CDlgUserItemBank::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L122) **call_expression** `m_List.DeleteAllItems()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L124) **call_expression** `m_List.SetRedraw( FALSE )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L126) **call_expression** `m_mapUserBank.begin()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L126) **init_declarator** `iterpos = m_mapUserBank.begin()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L127) **binary_expression** `iterpos != m_mapUserBank.end()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L127) **call_expression** `m_mapUserBank.end()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L127) **for_statement** `for( int i=0; iterpos != m_mapUserBank.end(); ++ iterpos, ++i )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L127) **init_declarator** `i=0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L127) **update_expression** `++ iterpos`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L127) **update_expression** `++i`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L128) **init_declarator** `sData = (*iterpos).second`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L130) **call_expression** `m_List.InsertItem( i, "<string>" )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L131) **call_expression** `_HLIB::cstring_dword(sData.dwPurKey)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L131) **call_expression** `_HLIB::cstring_dword(sData.dwPurKey).GetString()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L131) **call_expression** `m_List.SetItemText( i, 1, _HLIB::cstring_dword(sData.dwPurKey).GetString() )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L132) **call_expression** `_HLIB::cstring_dword(sData.dwProductNum)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L132) **call_expression** `_HLIB::cstring_dword(sData.dwProductNum).GetString()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L132) **call_expression** `m_List.SetItemText( i, 2, _HLIB::cstring_dword(sData.dwProductNum).GetString() )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L133) **call_expression** `_HLIB::cstringformat( "<string>", sData.wItemMain, sData.wItemSub, sData.szItemName )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L133) **call_expression** `_HLIB::cstringformat( "<string>", sData.wItemMain, sData.wItemSub, sData.szItemName ).GetString()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L133) **call_expression** `m_List.SetItemText( i, 3, _HLIB::cstringformat( "<string>", sData.wItemMain, sData.wItemSub, sData.szItemName ).GetString() )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L134) **call_expression** `_HLIB::cstring_timet12(sData.tPurchaseDate)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L134) **call_expression** `_HLIB::cstring_timet12(sData.tPurchaseDate).GetString()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L134) **call_expression** `m_List.SetItemText( i, 4, _HLIB::cstring_timet12(sData.tPurchaseDate).GetString() )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L136) **call_expression** `m_List.SetItemData ( i, sData.dwPurKey )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L139) **call_expression** `m_List.SetRedraw( TRUE )`

### CDlgUserItemBank::OnBnClickedUserItembankButtonRefresh — [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L142-L146)

`void CDlgUserItemBank::OnBnClickedUserItembankButtonRefresh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L144) **call_expression** `DataGet()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L145) **call_expression** `DataShow()`

### CDlgUserItemBank::OnBnClickedUserItembankButtonInsertitem — [L148–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L148-L163)

`void CDlgUserItemBank::OnBnClickedUserItembankButtonInsertitem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L150) **init_declarator** `dlg( this )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L151) **binary_expression** `dlg.DoModal() == IDOK`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L151) **call_expression** `dlg.DoModal()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L151) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L153) **call_expression** `GMTOOL_SHOP_DATA::gmtoolSHOPDATA.find(dlg.m_dwSELECTED)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L153) **init_declarator** `iterpos = GMTOOL_SHOP_DATA::gmtoolSHOPDATA.find(dlg.m_dwSELECTED)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L154) **binary_expression** `iterpos != GMTOOL_SHOP_DATA::gmtoolSHOPDATA.end()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L154) **call_expression** `GMTOOL_SHOP_DATA::gmtoolSHOPDATA.end()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L154) **if_statement** `if ( iterpos != GMTOOL_SHOP_DATA::gmtoolSHOPDATA.end() )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L155) **init_declarator** `sDATA = (*iterpos).second`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L157) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L157) **call_expression** `CGMToolOdbcBase::GetInstance()->UserBankInsert( m_strNAME.c_str(), sDATA.dwProductNum )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L157) **call_expression** `m_strNAME.c_str()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L159) **call_expression** `DataGet()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L160) **call_expression** `DataShow()`

### CDlgUserItemBank::OnBnClickedUserItembankButtonDelete — [L165–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L165-L190)

`void CDlgUserItemBank::OnBnClickedUserItembankButtonDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L167) **init_declarator** `nCHECKED = 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L168) **binary_expression** `nItem<m_List.GetItemCount()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L168) **call_expression** `m_List.GetItemCount()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L168) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++ )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L168) **init_declarator** `nItem=0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L168) **update_expression** `nItem++`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L169) **call_expression** `m_List.GetCheck( nItem )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L169) **init_declarator** `bChecked = m_List.GetCheck( nItem )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L170) **if_statement** `if( bChecked)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L171) **call_expression** `m_List.GetItemData ( nItem )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L171) **cast_expression** `(DWORD) m_List.GetItemData ( nItem )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L171) **init_declarator** `dwPurKey = (DWORD) m_List.GetItemData ( nItem )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L173) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L173) **call_expression** `CGMToolOdbcBase::GetInstance()->UserBankMarkTaken( m_strNAME.c_str(), dwPurKey )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L173) **call_expression** `m_strNAME.c_str()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L173) **init_declarator** `nRESULT = CGMToolOdbcBase::GetInstance()->UserBankMarkTaken( m_strNAME.c_str(), dwPurKey )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L174) **binary_expression** `nRESULT == DB_OK`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L174) **if_statement** `if ( nRESULT == DB_OK )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L175) **call_expression** `m_mapUserBank.find(dwPurKey)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L175) **init_declarator** `iterpos = m_mapUserBank.find(dwPurKey)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L176) **binary_expression** `iterpos != m_mapUserBank.end()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L176) **call_expression** `m_mapUserBank.end()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L176) **if_statement** `if ( iterpos != m_mapUserBank.end() )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L177) **call_expression** `m_mapUserBank.erase( iterpos )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L181) **update_expression** `nCHECKED ++`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L185) **binary_expression** `nCHECKED == 0`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L185) **if_statement** `if ( nCHECKED == 0 )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L186) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L186) **call_expression** `GetSafeHwnd()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L189) **call_expression** `DataShow()`

### CDlgUserItemBank::OnBnClickedUserItembankButtonClear — [L192–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L192-L202)

`void CDlgUserItemBank::OnBnClickedUserItembankButtonClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L194) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L194) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L194) **call_expression** `GetSafeHwnd()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L194) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L195) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L195) **call_expression** `CGMToolOdbcBase::GetInstance()->UserBankWipe( m_strNAME.c_str() )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L195) **call_expression** `m_strNAME.c_str()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L195) **init_declarator** `nRESULT = CGMToolOdbcBase::GetInstance()->UserBankWipe( m_strNAME.c_str() )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L196) **binary_expression** `nRESULT == DB_OK`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L196) **if_statement** `if ( nRESULT == DB_OK )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L197) **call_expression** `m_mapUserBank.clear()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L198) **call_expression** `DataGet()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L199) **call_expression** `DataShow()`

### CDlgUserItemBank::OnBnClickedCancel — [L204–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L204-L207)

`void CDlgUserItemBank::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L206) **call_expression** `OnCancel()`

## Global, member initializer and inline expression evidence
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L20) **call_expression** `IMPLEMENT_DYNAMIC(CDlgUserItemBank, CDialog)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L51) **call_expression** `BEGIN_MESSAGE_MAP(CDlgUserItemBank, CDialog)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_USER_ITEMBANK_BUTTON_REFRESH, OnBnClickedUserItembankButtonRefresh)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L53) **call_expression** `ON_BN_CLICKED(IDC_USER_ITEMBANK_BUTTON_INSERTITEM, OnBnClickedUserItembankButtonInsertitem)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_USER_ITEMBANK_BUTTON_DELETE, OnBnClickedUserItembankButtonDelete)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_USER_ITEMBANK_BUTTON_CLEAR, OnBnClickedUserItembankButtonClear)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L56) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L57) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L51)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L47)
- [`DataGet`](../../symbols/99.md#sym-9972a08709eaf9ccd9e1b0815de75ac2a4a3b998): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L81), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L144), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L159), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L198)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L82), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L145), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L160), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L189), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L199)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L122)
- [`DestroyWindow`](../../symbols/8c.md#sym-8c13ab8d1e1e9cb414fd9695011b4351ec1ad441): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L101), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L107)
- [`DialogDeleteID`](../../symbols/6b.md#sym-6b6e55c23f80862333c893acbbc004b49bbe72d9): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L92)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L46)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L151)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L57)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L66)
- [`GetCheck`](../../symbols/75.md#sym-757158b114efe6c4045d9301989f063f1153579e): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L169)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L74)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L73)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L114), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L157), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L173), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L195)
- [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L168)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L171)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L186), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L194)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L67), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L131), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L132), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L133), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L134)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L20)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L75), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L77), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L78), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L79)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L130)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L116), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L186)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L194)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L56)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L206)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L63)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L89)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L73)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L136)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L131), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L132), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L133), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L134)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L124), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L139)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L69)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L70)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L67)
- [`UpdateData`](../../symbols/f0.md#sym-f04017512076a443613226bde3706aaf12b80c17): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L100)
- [`UserBankGet`](../../symbols/93.md#sym-93c52c26b0c52b5c0510324dbddc95db78bca1a3): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L114)
- [`UserBankInsert`](../../symbols/a7.md#sym-a72dd4479c2ecd870f99257ec2d01fbdd6fcbc30): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L157)
- [`UserBankMarkTaken`](../../symbols/89.md#sym-89e2e981dc7cfbc117b007cda7bf81fed7756de1): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L173)
- [`UserBankWipe`](../../symbols/61.md#sym-61844dcba45711739737264761d18e032de89724): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L195)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L126)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L66), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L70), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L114), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L116), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L157), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L173), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L195)
- [`clear`](../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L112), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L197)
- [`cstring_dword`](../../symbols/14.md#sym-14fc62cb8fc04c2a166ff8fd21077d3b07c9de4b): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L131), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L132)
- [`cstring_timet12`](../../symbols/b5.md#sym-b5880446ef00a0b1e105c472d897382a739203d7): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L134)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L133)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L127), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L154), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L176)
- [`erase`](../../symbols/f9.md#sym-f9423825bbdc0bb8f4adc5b2b82bf13d7b5a9d50): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L177)
- [`find`](../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L153), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L175)

## Lexical fallback (review macro or parser coverage)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L22) `CDlgUserItemBank::CDlgUserItemBank(CWnd* pParent )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L25) `, m_nDialogID(-1)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L31) `CDlgUserItemBank::CDlgUserItemBank(int nDialogID, DWORD dwID, std::string strNAME, CWnd* pParent )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgUserItemBank.cpp#L44) `void CDlgUserItemBank::DoDataExchange(CDataExchange* pDX)`
