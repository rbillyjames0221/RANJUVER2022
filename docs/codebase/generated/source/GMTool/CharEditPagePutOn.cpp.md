# RanSource/GMTool/CharEditPagePutOn.cpp

Source: [RanSource/GMTool/CharEditPagePutOn.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp)

- Encoding: `utf-8-sig`; lines: 190
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L6) `CharEditPagePutOn.h` — relative-exact: [RanSource/GMTool/CharEditPagePutOn.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L7) `CharEditTab.h` — relative-exact: [RanSource/GMTool/CharEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditTab.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L10) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L11) `GLCharData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L12) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L13) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L14) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L16) `DlgSItemCustomEdit.h` — relative-exact: [RanSource/GMTool/DlgSItemCustomEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.h)

## Function list
- [L21–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L21-L31) `CCharEditPagePutOn::CCharEditPagePutOn(LOGFONT logfont, SCHARDATA2* pData) : CPropertyPage(CCharEditPagePutOn::IDD) , m_pFont ( NULL ) , m_pData( NULL )` → [`CCharEditPagePutOn`](../../symbols/94.md#sym-94b940c218a5b7915accfce37212f1aa78f306e3)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L33-L36) `CCharEditPagePutOn::~CCharEditPagePutOn()` → [`~CCharEditPagePutOn`](../../symbols/15.md#sym-1581318ca7fdeed7d97070927cb0ec85db50dc56)
- [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L38-L42) `void CCharEditPagePutOn::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L54–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L54-L70) `BOOL CCharEditPagePutOn::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L72–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L72-L99) `void CCharEditPagePutOn::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L101–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L101-L137) `void CCharEditPagePutOn::DataEdit()` → [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622)
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L139-L142) `void CCharEditPagePutOn::OnBnClickedChareditPutonButtonEdit()` → [`OnBnClickedChareditPutonButtonEdit`](../../symbols/93.md#sym-93e2857d44db6e06dd9f55db333b033e80b170b2)
- [L144–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L144-L166) `void CCharEditPagePutOn::OnBnClickedChareditPutonButtonDelete()` → [`OnBnClickedChareditPutonButtonDelete`](../../symbols/82.md#sym-82348517098ff1844cfd684bd42bf241d522dfb5)
- [L168–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L168-L181) `void CCharEditPagePutOn::OnBnClickedChareditPutonButtonClear()` → [`OnBnClickedChareditPutonButtonClear`](../../symbols/f9.md#sym-f905b44a0b20823471485724ed3b85ffec95eaf6)
- [L183–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L183-L190) `void CCharEditPagePutOn::OnNMDblclkChareditPutonList(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkChareditPutonList`](../../symbols/bc.md#sym-bc902c4ae5be8c60ad511d6a81f716ae5d47188a)

### CCharEditPagePutOn::CCharEditPagePutOn — [L21–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L21-L31)

`CCharEditPagePutOn::CCharEditPagePutOn(LOGFONT logfont, SCHARDATA2* pData) : CPropertyPage(CCharEditPagePutOn::IDD) , m_pFont ( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L26) **assignment_expression** `m_bDlgInit = FALSE`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L27) **assignment_expression** `m_pFont = new CFont()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L27) **new_expression** `new CFont()`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L28) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L30) **assignment_expression** `m_pData = pData`

### CCharEditPagePutOn::~CCharEditPagePutOn — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L33-L36)

`CCharEditPagePutOn::~CCharEditPagePutOn()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L35) **call_expression** `SAFE_DELETE ( m_pFont )`

### CCharEditPagePutOn::DoDataExchange — [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L38-L42)

`void CCharEditPagePutOn::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L40) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L41) **call_expression** `DDX_Control(pDX, IDC_CHAREDIT_PUTON_LIST, m_List)`

### CCharEditPagePutOn::OnInitDialog — [L54–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L54-L70)

`BOOL CCharEditPagePutOn::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L56) **call_expression** `CPropertyPage::OnInitDialog()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L57) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L58) **assignment_expression** `m_bDlgInit = TRUE`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L61) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L61) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L61) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L61) **call_expression** `m_List.GetExtendedStyle()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L61) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L62) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L63) **binary_expression** `( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L63) **binary_expression** `5* ( rectCtrl.right - rectCtrl.left )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L63) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L63) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L64) **binary_expression** `( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L64) **binary_expression** `20* ( rectCtrl.right - rectCtrl.left )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L64) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L64) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L65) **binary_expression** `( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L65) **binary_expression** `70* ( rectCtrl.right - rectCtrl.left )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L65) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L65) **call_expression** `m_List.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L67) **call_expression** `DataShow()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L69) **return_statement** `return TRUE;`

### CCharEditPagePutOn::DataShow — [L72–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L72-L99)

`void CCharEditPagePutOn::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L74) **call_expression** `m_List.DeleteAllItems()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L76) **if_statement** `if ( !m_pData )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L76) **unary_expression** `!m_pData`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L77) **return_statement** `return;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L80) **call_expression** `m_List.SetRedraw( FALSE )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L82) **binary_expression** `i<SLOT_NSIZE_S_2`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L82) **for_statement** `for ( int i=0; i<SLOT_NSIZE_S_2; ++i )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L82) **init_declarator** `i=0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L82) **update_expression** `++i`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L84) **init_declarator** `sITEMCUSTOM = m_pData->m_PutOnItems[i]`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L86) **init_declarator** `strNAME = "<string>"`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L87) **call_expression** `GLItemMan::GetInstance()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L87) **call_expression** `GLItemMan::GetInstance().GetItem( sITEMCUSTOM.sNativeID )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L87) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( sITEMCUSTOM.sNativeID )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L88) **if_statement** `if ( pITEM )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L89) **assignment_expression** `strNAME = pITEM->GetName()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L89) **call_expression** `pITEM->GetName()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L92) **call_expression** `m_List.InsertItem( i, "<string>" )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93) **call_expression** `COMMENT::ITEMSLOT_CHAR[i].c_str()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93) **call_expression** `_HLIB::cstringformat( "<string>", i, COMMENT::ITEMSLOT_CHAR[i].c_str() )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93) **call_expression** `_HLIB::cstringformat( "<string>", i, COMMENT::ITEMSLOT_CHAR[i].c_str() ).GetString()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93) **call_expression** `m_List.SetItemText( i, 1, _HLIB::cstringformat( "<string>", i, COMMENT::ITEMSLOT_CHAR[i].c_str() ).GetString() )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94) **call_expression** `_HLIB::cstringformat( "<string>", sITEMCUSTOM.sNativeID.wMainID, sITEMCUSTOM.sNativeID.wSubID, strNAME.c_str() )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94) **call_expression** `_HLIB::cstringformat( "<string>", sITEMCUSTOM.sNativeID.wMainID, sITEMCUSTOM.sNativeID.wSubID, strNAME.c_str() ).GetString()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94) **call_expression** `m_List.SetItemText( i, 2, _HLIB::cstringformat( "<string>", sITEMCUSTOM.sNativeID.wMainID, sITEMCUSTOM.sNativeID.wSubID, strNAME.c_str() ).GetString() )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94) **call_expression** `strNAME.c_str()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L95) **call_expression** `m_List.SetItemData ( i, i )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L98) **call_expression** `m_List.SetRedraw( TRUE )`

### CCharEditPagePutOn::DataEdit — [L101–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L101-L137)

`void CCharEditPagePutOn::DataEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L103) **if_statement** `if ( !m_pData )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L103) **unary_expression** `!m_pData`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L104) **return_statement** `return;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L107) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L107) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L107) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L108) **binary_expression** `nSelect == -1`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L108) **if_statement** `if( nSelect == -1 )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L109) **return_statement** `return;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L112) **call_expression** `m_List.GetItemData ( nSelect )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L112) **cast_expression** `(WORD) m_List.GetItemData ( nSelect )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L112) **init_declarator** `wSlot = (WORD) m_List.GetItemData ( nSelect )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L113) **binary_expression** `wSlot >= SLOT_NSIZE_S_2`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L113) **if_statement** `if ( wSlot >= SLOT_NSIZE_S_2 )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L114) **return_statement** `return;`
- [L117–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L117-L123) **init_declarator** `dlgItemEdit( &m_pData->m_PutOnItems[wSlot], EMITEMEDIT_TYPE_PUTON_CHAR, wSlot, -1, -1, this )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L125) **binary_expression** `dlgItemEdit.DoModal() == IDOK`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L125) **call_expression** `dlgItemEdit.DoModal()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L125) **if_statement** `if ( dlgItemEdit.DoModal() == IDOK )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L126) **call_expression** `DataShow()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L128) **binary_expression** `nItem<m_List.GetItemCount()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L128) **call_expression** `m_List.GetItemCount()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L128) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L128) **init_declarator** `nItem=0`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L128) **update_expression** `nItem++`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L129) **call_expression** `m_List.GetItemData( nItem )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L129) **cast_expression** `(WORD)m_List.GetItemData( nItem )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L129) **init_declarator** `wID = (WORD)m_List.GetItemData( nItem )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L130) **binary_expression** `wID == wSlot`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L130) **if_statement** `if( wID == wSlot )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L131) **call_expression** `m_List.EnsureVisible( nItem, TRUE )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L132) **call_expression** `m_List.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L133) **call_expression** `GetDlgItem(m_List.GetDlgCtrlID())`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L133) **call_expression** `GotoDlgCtrl(GetDlgItem(m_List.GetDlgCtrlID()))`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L133) **call_expression** `m_List.GetDlgCtrlID()`

### CCharEditPagePutOn::OnBnClickedChareditPutonButtonEdit — [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L139-L142)

`void CCharEditPagePutOn::OnBnClickedChareditPutonButtonEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L141) **call_expression** `DataEdit()`

### CCharEditPagePutOn::OnBnClickedChareditPutonButtonDelete — [L144–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L144-L166)

`void CCharEditPagePutOn::OnBnClickedChareditPutonButtonDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L146) **if_statement** `if ( !m_pData )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L146) **unary_expression** `!m_pData`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L147) **return_statement** `return;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L150) **init_declarator** `nCHECKED = 0`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L151) **binary_expression** `nItem<m_List.GetItemCount()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L151) **call_expression** `m_List.GetItemCount()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L151) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++ )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L151) **init_declarator** `nItem=0`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L151) **update_expression** `nItem++`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L152) **call_expression** `m_List.GetCheck( nItem )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L152) **init_declarator** `bChecked = m_List.GetCheck( nItem )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L153) **if_statement** `if( bChecked)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L154) **call_expression** `m_List.GetItemData ( nItem )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L154) **cast_expression** `(DWORD) m_List.GetItemData ( nItem )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L154) **init_declarator** `dwID = (DWORD) m_List.GetItemData ( nItem )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L155) **binary_expression** `dwID >= SLOT_NSIZE_S_2`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L155) **continue_statement** `continue;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L155) **if_statement** `if ( dwID >= SLOT_NSIZE_S_2 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L156) **assignment_expression** `m_pData->m_PutOnItems[dwID] = SITEMCUSTOM( SNATIVEID(false) )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L156) **call_expression** `SITEMCUSTOM( SNATIVEID(false) )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L156) **call_expression** `SNATIVEID(false)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L157) **update_expression** `nCHECKED ++`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L161) **binary_expression** `nCHECKED == 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L161) **if_statement** `if ( nCHECKED == 0 )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L162) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L162) **call_expression** `GetSafeHwnd()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L165) **call_expression** `DataShow()`

### CCharEditPagePutOn::OnBnClickedChareditPutonButtonClear — [L168–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L168-L181)

`void CCharEditPagePutOn::OnBnClickedChareditPutonButtonClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L170) **if_statement** `if ( !m_pData )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L170) **unary_expression** `!m_pData`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L171) **return_statement** `return;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L174) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L174) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L174) **call_expression** `GetSafeHwnd()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L174) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L175) **binary_expression** `i<SLOT_NSIZE_S_2`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L175) **for_statement** `for ( int i=0; i<SLOT_NSIZE_S_2; ++i )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L175) **init_declarator** `i=0`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L175) **update_expression** `++i`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L176) **assignment_expression** `m_pData->m_PutOnItems[i] = SITEMCUSTOM ( SNATIVEID(false) )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L176) **call_expression** `SITEMCUSTOM ( SNATIVEID(false) )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L176) **call_expression** `SNATIVEID(false)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L179) **call_expression** `DataShow()`

### CCharEditPagePutOn::OnNMDblclkChareditPutonList — [L183–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L183-L190)

`void CCharEditPagePutOn::OnNMDblclkChareditPutonList(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L185) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L185) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L187) **assignment_expression** `*pResult = 0`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L189) **call_expression** `DataEdit()`

## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L19) **call_expression** `IMPLEMENT_DYNAMIC(CCharEditPagePutOn, CPropertyPage)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L45) **call_expression** `BEGIN_MESSAGE_MAP(CCharEditPagePutOn, CPropertyPage)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_PUTON_BUTTON_EDIT, OnBnClickedChareditPutonButtonEdit)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_PUTON_BUTTON_DELETE, OnBnClickedChareditPutonButtonDelete)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L48) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_PUTON_BUTTON_CLEAR, OnBnClickedChareditPutonButtonClear)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L49) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_CHAREDIT_PUTON_LIST, OnNMDblclkChareditPutonList)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L50) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L45)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L57)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L28)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L41)
- [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L141), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L189)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L67), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L126), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L165), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L179)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L74)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L40)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L125)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L50)
- [`EnsureVisible`](../../symbols/94.md#sym-949588cf2052fe7ad510b7ed0051e3a2e6970527): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L131)
- [`GetCheck`](../../symbols/75.md#sym-757158b114efe6c4045d9301989f063f1153579e): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L152)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L62)
- [`GetDlgCtrlID`](../../symbols/90.md#sym-90560121e7ea663c3c1acd7f94ff0031e314d00b): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L133)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L133)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L61)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L87)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L87)
- [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L128), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L151)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L112), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L129), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L154)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L89)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L107)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L162), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L174)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94)
- [`GotoDlgCtrl`](../../symbols/b9.md#sym-b94aa393dcacdb444cdda64893c52becaef05bb0): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L133)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L19)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L65)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L92)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L162)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L174)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L48)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L49)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L56)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L35)
- [`SITEMCUSTOM`](../../symbols/98.md#sym-98f2e92d3d8622f1cafe59688de9e639a78e817a): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L156), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L176)
- [`SNATIVEID`](../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L156), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L176)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L61)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L95)
- [`SetItemState`](../../symbols/8e.md#sym-8e520b99341a3d3d343acbd73ca16945501e1c91): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L132)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L80), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L98)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L94)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L185)

## Lexical fallback (review macro or parser coverage)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L21) `CCharEditPagePutOn::CCharEditPagePutOn(LOGFONT logfont, SCHARDATA2* pData)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L38) `void CCharEditPagePutOn::DoDataExchange(CDataExchange* pDX)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPagePutOn.cpp#L183) `void CCharEditPagePutOn::OnNMDblclkChareditPutonList(NMHDR *pNMHDR, LRESULT *pResult)`
