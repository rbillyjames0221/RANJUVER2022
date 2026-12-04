# RanSource/GMTool/VehicleEditPageInven.cpp

Source: [RanSource/GMTool/VehicleEditPageInven.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp)

- Encoding: `utf-8-sig`; lines: 174
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L6) `VehicleEditPageInven.h` — relative-exact: [RanSource/GMTool/VehicleEditPageInven.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L7) `VehicleEditTab.h` — relative-exact: [RanSource/GMTool/VehicleEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L9) `GLVEHICLE.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLVEHICLE.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L10) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L11) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L12) `DlgSItemCustomEdit.h` — relative-exact: [RanSource/GMTool/DlgSItemCustomEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.h)

## Function list
- [L18–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L18-L28) `CVehicleEditPageInven::CVehicleEditPageInven(LOGFONT logfont, GLVEHICLE* pData) : CPropertyPage(CVehicleEditPageInven::IDD) , m_pFont ( NULL ) , m_pData( NULL )` → [`CVehicleEditPageInven`](../../symbols/cc.md#sym-ccf0bdd0dd4875cfac008e6867c474b35ded6ff8)
- [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L30-L33) `CVehicleEditPageInven::~CVehicleEditPageInven()` → [`~CVehicleEditPageInven`](../../symbols/a4.md#sym-a4542ead1baad047caf4ffadec7115deb3f86cac)
- [L35–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L35-L39) `void CVehicleEditPageInven::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L51–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L51-L67) `BOOL CVehicleEditPageInven::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L69–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L69-L96) `void CVehicleEditPageInven::ShowData()` → [`ShowData`](../../symbols/b7.md#sym-b71a65070b4077c32b191ebaddbe152ce438a4be)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L98-L101) `void CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonEdit()` → [`OnBnClickedVehicleeditinvenButtonEdit`](../../symbols/05.md#sym-055793b99b14398041d08b130d10bcf0d7795a18)
- [L103–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L103-L121) `void CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonDelete()` → [`OnBnClickedVehicleeditinvenButtonDelete`](../../symbols/4c.md#sym-4c8a4c027043f1fa2bf094868ffa00edcfb70928)
- [L123–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L123-L136) `void CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonClear()` → [`OnBnClickedVehicleeditinvenButtonClear`](../../symbols/a5.md#sym-a574dfd0f2d2600c706ad23f85657e3c819a9419)
- [L138–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L138-L145) `void CVehicleEditPageInven::OnNMDblclkListVehicleinven(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListVehicleinven`](../../symbols/d4.md#sym-d44355ebab94b27a5c3eee5001a08f71c0a5bfcc)
- [L147–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L147-L174) `void CVehicleEditPageInven::EditItem()` → [`EditItem`](../../symbols/e1.md#sym-e1b75dff2476e0f24e2e4b56be14c951281aa8b1)

### CVehicleEditPageInven::CVehicleEditPageInven — [L18–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L18-L28)

`CVehicleEditPageInven::CVehicleEditPageInven(LOGFONT logfont, GLVEHICLE* pData) : CPropertyPage(CVehicleEditPageInven::IDD) , m_pFont ( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L23) **assignment_expression** `m_bDlgInit = FALSE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L24) **assignment_expression** `m_pFont = new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L24) **new_expression** `new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L25) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L27) **assignment_expression** `m_pData = pData`

### CVehicleEditPageInven::~CVehicleEditPageInven — [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L30-L33)

`CVehicleEditPageInven::~CVehicleEditPageInven()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L32) **call_expression** `SAFE_DELETE ( m_pFont )`

### CVehicleEditPageInven::DoDataExchange — [L35–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L35-L39)

`void CVehicleEditPageInven::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L37) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L38) **call_expression** `DDX_Control(pDX, IDC_LIST_VEHICLEINVEN, m_List)`

### CVehicleEditPageInven::OnInitDialog — [L51–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L51-L67)

`BOOL CVehicleEditPageInven::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L53) **call_expression** `CPropertyPage::OnInitDialog()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L54) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L55) **assignment_expression** `m_bDlgInit = TRUE`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L58) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L58) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L58) **call_expression** `m_List.GetExtendedStyle()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L58) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L59) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L60) **binary_expression** `( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L60) **binary_expression** `5* ( rectCtrl.right - rectCtrl.left )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L60) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L60) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L61) **binary_expression** `( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L61) **binary_expression** `40* ( rectCtrl.right - rectCtrl.left )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L61) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L61) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L62) **binary_expression** `( 55* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L62) **binary_expression** `55* ( rectCtrl.right - rectCtrl.left )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L62) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L62) **call_expression** `m_List.InsertColumn( 3, "<string>", LVCFMT_LEFT, ( 55* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L64) **call_expression** `ShowData()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L66) **return_statement** `return TRUE;`

### CVehicleEditPageInven::ShowData — [L69–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L69-L96)

`void CVehicleEditPageInven::ShowData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L71) **call_expression** `m_List.DeleteAllItems()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L73) **if_statement** `if ( !m_pData )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L73) **unary_expression** `!m_pData`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L74) **return_statement** `return;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L77) **call_expression** `m_List.SetRedraw( FALSE )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L79) **binary_expression** `i<VEHICLE_ACCETYPE_SIZE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L79) **for_statement** `for ( int i=0; i<VEHICLE_ACCETYPE_SIZE; ++i )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L79) **init_declarator** `i=0`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L79) **update_expression** `++i`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L81) **init_declarator** `sITEMCUSTOM = m_pData->m_PutOnItems[i]`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L83) **init_declarator** `strNAME = "<string>"`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L84) **call_expression** `GLItemMan::GetInstance()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L84) **call_expression** `GLItemMan::GetInstance().GetItem( sITEMCUSTOM.sNativeID )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L84) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( sITEMCUSTOM.sNativeID )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L85) **if_statement** `if ( pITEM )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L86) **assignment_expression** `strNAME = pITEM->GetName()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L86) **call_expression** `pITEM->GetName()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L89) **call_expression** `m_List.InsertItem( i, "<string>" )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90) **call_expression** `COMMENT::ITEMSLOT_VEHICLE[i].c_str()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90) **call_expression** `_HLIB::cstringformat( "<string>", i, COMMENT::ITEMSLOT_VEHICLE[i].c_str() )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90) **call_expression** `_HLIB::cstringformat( "<string>", i, COMMENT::ITEMSLOT_VEHICLE[i].c_str() ).GetString()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90) **call_expression** `m_List.SetItemText( i, 1, _HLIB::cstringformat( "<string>", i, COMMENT::ITEMSLOT_VEHICLE[i].c_str() ).GetString() )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91) **call_expression** `_HLIB::cstringformat( "<string>", sITEMCUSTOM.sNativeID.wMainID, sITEMCUSTOM.sNativeID.wSubID, strNAME.c_str() )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91) **call_expression** `_HLIB::cstringformat( "<string>", sITEMCUSTOM.sNativeID.wMainID, sITEMCUSTOM.sNativeID.wSubID, strNAME.c_str() ).GetString()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91) **call_expression** `m_List.SetItemText( i, 2, _HLIB::cstringformat( "<string>", sITEMCUSTOM.sNativeID.wMainID, sITEMCUSTOM.sNativeID.wSubID, strNAME.c_str() ).GetString() )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91) **call_expression** `strNAME.c_str()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L92) **call_expression** `m_List.SetItemData ( i, i )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L95) **call_expression** `m_List.SetRedraw( TRUE )`

### CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonEdit — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L98-L101)

`void CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L100) **call_expression** `EditItem()`

### CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonDelete — [L103–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L103-L121)

`void CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L105) **if_statement** `if ( !m_pData )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L105) **unary_expression** `!m_pData`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L106) **return_statement** `return;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L109) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L109) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L109) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L110) **binary_expression** `nSelect == -1`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L110) **if_statement** `if( nSelect == -1 )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L111) **return_statement** `return;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L114) **call_expression** `m_List.GetItemData ( nSelect )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L114) **cast_expression** `(WORD) m_List.GetItemData ( nSelect )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L114) **init_declarator** `wSlot = (WORD) m_List.GetItemData ( nSelect )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L115) **binary_expression** `wSlot >= VEHICLE_ACCETYPE_SIZE`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L115) **if_statement** `if ( wSlot >= VEHICLE_ACCETYPE_SIZE )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L116) **return_statement** `return;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L119) **assignment_expression** `m_pData->m_PutOnItems[wSlot] = SITEMCUSTOM( SNATIVEID(false) )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L119) **call_expression** `SITEMCUSTOM( SNATIVEID(false) )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L119) **call_expression** `SNATIVEID(false)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L120) **call_expression** `ShowData()`

### CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonClear — [L123–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L123-L136)

`void CVehicleEditPageInven::OnBnClickedVehicleeditinvenButtonClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L125) **if_statement** `if ( !m_pData )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L125) **unary_expression** `!m_pData`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L126) **return_statement** `return;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L129) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L129) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L129) **call_expression** `GetSafeHwnd()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L129) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L130) **binary_expression** `i<VEHICLE_ACCETYPE_SIZE`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L130) **for_statement** `for ( int i=0; i<VEHICLE_ACCETYPE_SIZE; ++i )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L130) **init_declarator** `i=0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L130) **update_expression** `++i`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L131) **assignment_expression** `m_pData->m_PutOnItems[i] = SITEMCUSTOM ( SNATIVEID(false) )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L131) **call_expression** `SITEMCUSTOM ( SNATIVEID(false) )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L131) **call_expression** `SNATIVEID(false)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L134) **call_expression** `ShowData()`

### CVehicleEditPageInven::OnNMDblclkListVehicleinven — [L138–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L138-L145)

`void CVehicleEditPageInven::OnNMDblclkListVehicleinven(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L140) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L140) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L142) **assignment_expression** `*pResult = 0`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L144) **call_expression** `EditItem()`

### CVehicleEditPageInven::EditItem — [L147–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L147-L174)

`void CVehicleEditPageInven::EditItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L149) **if_statement** `if ( !m_pData )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L149) **unary_expression** `!m_pData`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L150) **return_statement** `return;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L153) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L153) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L153) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L154) **binary_expression** `nSelect == -1`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L154) **if_statement** `if( nSelect == -1 )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L155) **return_statement** `return;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L158) **call_expression** `m_List.GetItemData ( nSelect )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L158) **cast_expression** `(WORD) m_List.GetItemData ( nSelect )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L158) **init_declarator** `wSlot = (WORD) m_List.GetItemData ( nSelect )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L159) **binary_expression** `wSlot >= VEHICLE_ACCETYPE_SIZE`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L159) **if_statement** `if ( wSlot >= VEHICLE_ACCETYPE_SIZE )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L160) **return_statement** `return;`
- [L163–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L163-L169) **init_declarator** `dlgItemEdit( &m_pData->m_PutOnItems[wSlot], EMITEMEDIT_TYPE_PUTON_VEHICLE, wSlot, -1, -1, this )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L171) **binary_expression** `dlgItemEdit.DoModal() == IDOK`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L171) **call_expression** `dlgItemEdit.DoModal()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L171) **if_statement** `if ( dlgItemEdit.DoModal() == IDOK )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L172) **call_expression** `ShowData()`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L16) **call_expression** `IMPLEMENT_DYNAMIC(CVehicleEditPageInven, CPropertyPage)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L42) **call_expression** `BEGIN_MESSAGE_MAP(CVehicleEditPageInven, CPropertyPage)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_VEHICLEEDITINVEN_BUTTON_EDIT, OnBnClickedVehicleeditinvenButtonEdit)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_VEHICLEEDITINVEN_BUTTON_DELETE, OnBnClickedVehicleeditinvenButtonDelete)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_VEHICLEEDITINVEN_BUTTON_CLEAR, OnBnClickedVehicleeditinvenButtonClear)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L46) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST_VEHICLEINVEN, OnNMDblclkListVehicleinven)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L47) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L42)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L54)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L25)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L38)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L71)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L37)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L171)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L47)
- [`EditItem`](../../symbols/e1.md#sym-e1b75dff2476e0f24e2e4b56be14c951281aa8b1): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L100), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L144)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L59)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L58)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L84)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L84)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L114), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L158)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L86)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L109), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L153)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L129)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L16)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L62)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L89)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L129)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L45)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L46)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L53)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L32)
- [`SITEMCUSTOM`](../../symbols/98.md#sym-98f2e92d3d8622f1cafe59688de9e639a78e817a): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L119), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L131)
- [`SNATIVEID`](../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L119), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L131)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L58)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L92)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L77), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L95)
- [`ShowData`](../../symbols/b7.md#sym-b71a65070b4077c32b191ebaddbe152ce438a4be): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L64), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L120), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L134), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L172)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L91)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L140)

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L18) `CVehicleEditPageInven::CVehicleEditPageInven(LOGFONT logfont, GLVEHICLE* pData)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L35) `void CVehicleEditPageInven::DoDataExchange(CDataExchange* pDX)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageInven.cpp#L138) `void CVehicleEditPageInven::OnNMDblclkListVehicleinven(NMHDR *pNMHDR, LRESULT *pResult)`
