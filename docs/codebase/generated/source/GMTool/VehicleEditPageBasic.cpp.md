# RanSource/GMTool/VehicleEditPageBasic.cpp

Source: [RanSource/GMTool/VehicleEditPageBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp)

- Encoding: `utf-8-sig`; lines: 107
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L6) `VehicleEditPageBasic.h` — relative-exact: [RanSource/GMTool/VehicleEditPageBasic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L7) `VehicleEditTab.h` — relative-exact: [RanSource/GMTool/VehicleEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L9) `GLVEHICLE.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLVEHICLE.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L10) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L16–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L16-L26) `CVehicleEditPageBasic::CVehicleEditPageBasic(LOGFONT logfont, GLVEHICLE* pData) : CPropertyPage(CVehicleEditPageBasic::IDD) , m_pFont ( NULL ) , m_pData( NULL )` → [`CVehicleEditPageBasic`](../../symbols/8c.md#sym-8c2ec1db61df1cc621564747d3d11779cd6d63eb)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L28-L31) `CVehicleEditPageBasic::~CVehicleEditPageBasic()` → [`~CVehicleEditPageBasic`](../../symbols/4c.md#sym-4cf9a4a95ddccfaabb35524d808ac73a822ab9aa)
- [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L33-L37) `void CVehicleEditPageBasic::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L46–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L46-L59) `BOOL CVehicleEditPageBasic::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L61–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L61-L69) `void CVehicleEditPageBasic::DataDefault()` → [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501)
- [L71–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L71-L82) `void CVehicleEditPageBasic::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L84–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L84-L97) `BOOL CVehicleEditPageBasic::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L99–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L99-L107) `void CVehicleEditPageBasic::OnNMCustomdrawVehicleeditbasicSliderVehiclefull(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMCustomdrawVehicleeditbasicSliderVehiclefull`](../../symbols/31.md#sym-314427d1a34801e81b9d7ea7e07a90a398717f45)

### CVehicleEditPageBasic::CVehicleEditPageBasic — [L16–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L16-L26)

`CVehicleEditPageBasic::CVehicleEditPageBasic(LOGFONT logfont, GLVEHICLE* pData) : CPropertyPage(CVehicleEditPageBasic::IDD) , m_pFont ( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L21) **assignment_expression** `m_bDlgInit = FALSE`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L22) **assignment_expression** `m_pFont = new CFont()`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L22) **new_expression** `new CFont()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L23) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L25) **assignment_expression** `m_pData = pData`

### CVehicleEditPageBasic::~CVehicleEditPageBasic — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L28-L31)

`CVehicleEditPageBasic::~CVehicleEditPageBasic()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L30) **call_expression** `SAFE_DELETE ( m_pFont )`

### CVehicleEditPageBasic::DoDataExchange — [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L33-L37)

`void CVehicleEditPageBasic::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L35) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L36) **call_expression** `DDX_Control(pDX, IDC_VEHICLEEDITBASIC_SLIDER_VEHICLEFULL, m_slider_Battery )`

### CVehicleEditPageBasic::OnInitDialog — [L46–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L46-L59)

`BOOL CVehicleEditPageBasic::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L48) **call_expression** `CPropertyPage::OnInitDialog()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L49) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L50) **assignment_expression** `m_bDlgInit = TRUE`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L52) **call_expression** `SetWin_Combo_Init( this, IDC_VEHICLEEDITBASIC_COMBO_VEHICLETYPE, COMMENT::VEHICLE_TYPE, VEHICLE_TYPE_SIZE )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L53) **call_expression** `m_slider_Battery.SetRange(0, 1000, TRUE)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L55) **call_expression** `DataDefault()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L56) **call_expression** `DataShow()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L58) **return_statement** `return TRUE;`

### CVehicleEditPageBasic::DataDefault — [L61–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L61-L69)

`void CVehicleEditPageBasic::DataDefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L63) **call_expression** `SetWin_Combo_Sel( this, IDC_VEHICLEEDITBASIC_COMBO_VEHICLETYPE, 0 )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L64) **call_expression** `m_slider_Battery.SetPos(0)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L65) **call_expression** `SetWin_Num_int ( this, IDC_VEHICLEEDITBASIC_EDIT_VEHICLEFULL, 0 )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L68) **call_expression** `SetWin_Check( this, IDC_VEHICLEEDITBASIC_CHECK_BOOSTER, FALSE )`

### CVehicleEditPageBasic::DataShow — [L71–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L71-L82)

`void CVehicleEditPageBasic::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L73) **if_statement** `if ( !m_pData )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L73) **unary_expression** `!m_pData`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L74) **return_statement** `return;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L77) **call_expression** `COMMENT::VEHICLE_TYPE[m_pData->m_emTYPE].c_str()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L77) **call_expression** `SetWin_Combo_Sel( this, IDC_VEHICLEEDITBASIC_COMBO_VEHICLETYPE, COMMENT::VEHICLE_TYPE[m_pData->m_emTYPE].c_str() )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L78) **call_expression** `m_slider_Battery.SetPos(m_pData->m_nFull)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L81) **call_expression** `SetWin_Check( this, IDC_VEHICLEEDITBASIC_CHECK_BOOSTER, m_pData->m_bBooster )`

### CVehicleEditPageBasic::DataSave — [L84–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L84-L97)

`BOOL CVehicleEditPageBasic::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L86) **if_statement** `if( !m_pData )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L86) **unary_expression** `!m_pData`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L87) **return_statement** `return FALSE;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L90) **assignment_expression** `m_pData->m_emTYPE = static_cast<VEHICLE_TYPE> ( GetWin_Combo_Sel( this, IDC_VEHICLEEDITBASIC_COMBO_VEHICLETYPE) )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L90) **call_expression** `GetWin_Combo_Sel( this, IDC_VEHICLEEDITBASIC_COMBO_VEHICLETYPE)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L90) **call_expression** `static_cast<VEHICLE_TYPE> ( GetWin_Combo_Sel( this, IDC_VEHICLEEDITBASIC_COMBO_VEHICLETYPE) )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L91) **assignment_expression** `m_pData->m_nFull = m_slider_Battery.GetPos()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L91) **call_expression** `m_slider_Battery.GetPos()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L94) **assignment_expression** `m_pData->m_bBooster = GetWin_Check( this, IDC_VEHICLEEDITBASIC_CHECK_BOOSTER )? true:false`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L94) **call_expression** `GetWin_Check( this, IDC_VEHICLEEDITBASIC_CHECK_BOOSTER )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L94) **conditional_expression** `GetWin_Check( this, IDC_VEHICLEEDITBASIC_CHECK_BOOSTER )? true:false`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L96) **return_statement** `return TRUE;`

### CVehicleEditPageBasic::OnNMCustomdrawVehicleeditbasicSliderVehiclefull — [L99–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L99-L107)

`void CVehicleEditPageBasic::OnNMCustomdrawVehicleeditbasicSliderVehiclefull(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L101) **call_expression** `reinterpret_cast<LPNMCUSTOMDRAW>(pNMHDR)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L101) **init_declarator** `pNMCD = reinterpret_cast<LPNMCUSTOMDRAW>(pNMHDR)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L103) **assignment_expression** `*pResult = 0`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L105) **call_expression** `m_slider_Battery.GetPos()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L105) **init_declarator** `nData = m_slider_Battery.GetPos()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L106) **call_expression** `SetWin_Num_int ( this, IDC_VEHICLEEDITBASIC_EDIT_VEHICLEFULL, nData )`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L14) **call_expression** `IMPLEMENT_DYNAMIC(CVehicleEditPageBasic, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L40) **call_expression** `BEGIN_MESSAGE_MAP(CVehicleEditPageBasic, CPropertyPage)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L41) **call_expression** `ON_NOTIFY(NM_CUSTOMDRAW, IDC_VEHICLEEDITBASIC_SLIDER_VEHICLEFULL, OnNMCustomdrawVehicleeditbasicSliderVehiclefull)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L42) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L40)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L49)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L23)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L36)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L55)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L56)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L35)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L42)
- [`GetPos`](../../symbols/61.md#sym-619d039126d25dda6691f70d5bbd1338b5b8bb0e): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L91), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L105)
- [`GetWin_Check`](../../symbols/dc.md#sym-dc16109b2f34ce07d1a29b3f67a5f15bacc6a3ce): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L94)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L90)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L14)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L41)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L48)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L30)
- [`SetPos`](../../symbols/f1.md#sym-f1f700cbb4241d2fef4f801e7e687f7f5159ed98): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L64), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L78)
- [`SetRange`](../../symbols/f0.md#sym-f038bac34a1da408d6b1c55f941520f09dbf3c10): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L53)
- [`SetWin_Check`](../../symbols/e3.md#sym-e3b1815c4661a3bfef92e276eef076797ac55a61): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L68), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L81)
- [`SetWin_Combo_Init`](../../symbols/47.md#sym-47c7e4e32b2cc7b9f27b7eaaeaa6756458954709): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L52)
- [`SetWin_Combo_Sel`](../../symbols/15.md#sym-15314add2f0ee5869c108e25673bbbe3fdefb677): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L63), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L77)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L65), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L106)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L77)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L101)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L90)

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L16) `CVehicleEditPageBasic::CVehicleEditPageBasic(LOGFONT logfont, GLVEHICLE* pData)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L33) `void CVehicleEditPageBasic::DoDataExchange(CDataExchange* pDX)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/VehicleEditPageBasic.cpp#L99) `void CVehicleEditPageBasic::OnNMCustomdrawVehicleeditbasicSliderVehiclefull(NMHDR *pNMHDR, LRESULT *pResult)`
