# RanSource/GMTool/CharEditPageSlotAction.cpp

Source: [RanSource/GMTool/CharEditPageSlotAction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp)

- Encoding: `utf-8-sig`; lines: 194
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L6) `CharEditPageSlotAction.h` — relative-exact: [RanSource/GMTool/CharEditPageSlotAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L7) `CharEditTab.h` — relative-exact: [RanSource/GMTool/CharEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditTab.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L10) `GLCharData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L11) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L12) `DlgInvenList.h` — relative-exact: [RanSource/GMTool/DlgInvenList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgInvenList.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L13) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)

## Function list
- [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L19-L29) `CCharEditPageSlotAction::CCharEditPageSlotAction(LOGFONT logfont, SCHARDATA2* pData) : CPropertyPage(CCharEditPageSlotAction::IDD) , m_pFont ( NULL ) , m_pData( NULL )` → [`CCharEditPageSlotAction`](../../symbols/10.md#sym-10dd7c072fa8278934f5476101e745449994dfa4)
- [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L31-L34) `CCharEditPageSlotAction::~CCharEditPageSlotAction()` → [`~CCharEditPageSlotAction`](../../symbols/e4.md#sym-e44491d027e48e60e87c244f412cf67d37dba97d)
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L36-L40) `void CCharEditPageSlotAction::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L52–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L52-L68) `BOOL CCharEditPageSlotAction::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L70–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L70-L97) `void CCharEditPageSlotAction::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L99–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L99-L145) `void CCharEditPageSlotAction::DataEdit()` → [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622)
- [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L147-L150) `void CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonEdit()` → [`OnBnClickedChareditActionslotButtonEdit`](../../symbols/6c.md#sym-6c3247e3c576bc13aba711fdee917d57b71b2cce)
- [L152–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L152-L174) `void CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonDelete()` → [`OnBnClickedChareditActionslotButtonDelete`](../../symbols/4e.md#sym-4e25da904d3a4d3c0e05ba968515ba43464a4ff2)
- [L176–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L176-L185) `void CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonClear()` → [`OnBnClickedChareditActionslotButtonClear`](../../symbols/ba.md#sym-ba9e54f2ca1f62336bb5398312983fe67a5a305e)
- [L187–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L187-L194) `void CCharEditPageSlotAction::OnNMDblclkChareditActionslotList(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkChareditActionslotList`](../../symbols/5e.md#sym-5e27331760494372c0a77a62cf22a591dc44b0f1)

### CCharEditPageSlotAction::CCharEditPageSlotAction — [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L19-L29)

`CCharEditPageSlotAction::CCharEditPageSlotAction(LOGFONT logfont, SCHARDATA2* pData) : CPropertyPage(CCharEditPageSlotAction::IDD) , m_pFont ( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L24) **assignment_expression** `m_bDlgInit = FALSE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L25) **assignment_expression** `m_pFont = new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L25) **new_expression** `new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L26) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L28) **assignment_expression** `m_pData = pData`

### CCharEditPageSlotAction::~CCharEditPageSlotAction — [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L31-L34)

`CCharEditPageSlotAction::~CCharEditPageSlotAction()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L33) **call_expression** `SAFE_DELETE ( m_pFont )`

### CCharEditPageSlotAction::DoDataExchange — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L36-L40)

`void CCharEditPageSlotAction::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L38) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L39) **call_expression** `DDX_Control(pDX, IDC_CHAREDIT_ACTIONSLOT_LIST, m_List)`

### CCharEditPageSlotAction::OnInitDialog — [L52–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L52-L68)

`BOOL CCharEditPageSlotAction::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L54) **call_expression** `CPropertyPage::OnInitDialog()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L55) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L56) **assignment_expression** `m_bDlgInit = TRUE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L59) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L59) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L59) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L59) **call_expression** `m_List.GetExtendedStyle()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L59) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L60) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L61) **binary_expression** `( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L61) **binary_expression** `5* ( rectCtrl.right - rectCtrl.left )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L61) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L61) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L62) **binary_expression** `( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L62) **binary_expression** `20* ( rectCtrl.right - rectCtrl.left )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L62) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L62) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L63) **binary_expression** `( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L63) **binary_expression** `70* ( rectCtrl.right - rectCtrl.left )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L63) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L63) **call_expression** `m_List.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L65) **call_expression** `DataShow()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L67) **return_statement** `return TRUE;`

### CCharEditPageSlotAction::DataShow — [L70–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L70-L97)

`void CCharEditPageSlotAction::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L72) **call_expression** `m_List.DeleteAllItems()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L74) **if_statement** `if ( !m_pData )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L74) **unary_expression** `!m_pData`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L75) **return_statement** `return;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L78) **call_expression** `m_List.SetRedraw( FALSE )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L80) **binary_expression** `i<EMACTIONQUICK_SIZE`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L80) **for_statement** `for( int i=0; i<EMACTIONQUICK_SIZE; ++i )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L80) **init_declarator** `i=0`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L80) **update_expression** `++i`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L82) **init_declarator** `sID = m_pData->m_sACTIONQUICK[i].sNID`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L84) **init_declarator** `strName = "<string>"`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L85) **call_expression** `GLItemMan::GetInstance()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L85) **call_expression** `GLItemMan::GetInstance().GetItem( sID )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L85) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sID )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L86) **if_statement** `if ( pItem )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L87) **assignment_expression** `strName = pItem->GetName()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L87) **call_expression** `pItem->GetName()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L90) **call_expression** `m_List.InsertItem( i, "<string>" )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L91) **call_expression** `_HLIB::cstringformat( "<string>", i )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L91) **call_expression** `_HLIB::cstringformat( "<string>", i ).GetString()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L91) **call_expression** `m_List.SetItemText( i, 1, _HLIB::cstringformat( "<string>", i ).GetString() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92) **call_expression** `_HLIB::cstringformat( "<string>", sID.wMainID, sID.wSubID, strName.c_str() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92) **call_expression** `_HLIB::cstringformat( "<string>", sID.wMainID, sID.wSubID, strName.c_str() ).GetString()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92) **call_expression** `m_List.SetItemText( i, 2, _HLIB::cstringformat( "<string>", sID.wMainID, sID.wSubID, strName.c_str() ).GetString() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92) **call_expression** `strName.c_str()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L93) **call_expression** `m_List.SetItemData( i, i )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L96) **call_expression** `m_List.SetRedraw( TRUE )`

### CCharEditPageSlotAction::DataEdit — [L99–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L99-L145)

`void CCharEditPageSlotAction::DataEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L101) **if_statement** `if ( !m_pData )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L101) **unary_expression** `!m_pData`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L102) **return_statement** `return;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L105) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L105) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L105) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L106) **binary_expression** `nSelect == -1`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L106) **if_statement** `if( nSelect == -1 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L106) **return_statement** `return;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L107) **call_expression** `m_List.GetItemData ( nSelect )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L107) **cast_expression** `(DWORD) m_List.GetItemData ( nSelect )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L107) **init_declarator** `dwSLOT = (DWORD) m_List.GetItemData ( nSelect )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L109) **binary_expression** `dwSLOT >= EMACTIONQUICK_SIZE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L109) **if_statement** `if ( dwSLOT >= EMACTIONQUICK_SIZE )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L110) **return_statement** `return;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L114) **binary_expression** `dlg.DoModal() == IDOK`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L114) **call_expression** `dlg.DoModal()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L114) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L116) **init_declarator** `sINVEN = dlg.m_SELECTED`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L118) **call_expression** `GLItemMan::GetInstance()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L118) **call_expression** `GLItemMan::GetInstance().GetItem( sINVEN.sItemCustom.sNativeID )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L118) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( sINVEN.sItemCustom.sNativeID )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L119) **if_statement** `if ( pITEM )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L120) **init_declarator** `emTYPE = pITEM->sBasicOp.emItemType`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L121) **binary_expression** `emTYPE != ITEM_CURE`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L121) **if_statement** `if ( emTYPE != ITEM_CURE && emTYPE != ITEM_TELEPORT_CARD && emTYPE != ITEM_RECALL && emTYPE != ITEM_PET_CARD )`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L121-L122) **binary_expression** `emTYPE != ITEM_CURE && emTYPE != ITEM_TELEPORT_CARD`
- [L121–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L121-L123) **binary_expression** `emTYPE != ITEM_CURE && emTYPE != ITEM_TELEPORT_CARD && emTYPE != ITEM_RECALL`
- [L121–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L121-L124) **binary_expression** `emTYPE != ITEM_CURE && emTYPE != ITEM_TELEPORT_CARD && emTYPE != ITEM_RECALL && emTYPE != ITEM_PET_CARD`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L122) **binary_expression** `emTYPE != ITEM_TELEPORT_CARD`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L123) **binary_expression** `emTYPE != ITEM_RECALL`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L124) **binary_expression** `emTYPE != ITEM_PET_CARD`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L126) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L126) **call_expression** `GetSafeHwnd()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L127) **return_statement** `return;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L130) **assignment_expression** `m_pData->m_sACTIONQUICK[dwSLOT].sNID = sINVEN.sItemCustom.sNativeID`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L131) **assignment_expression** `m_pData->m_sACTIONQUICK[dwSLOT].wACT = EMACT_SLOT_DRUG`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L133) **call_expression** `DataShow()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L135) **binary_expression** `nItem<m_List.GetItemCount()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L135) **call_expression** `m_List.GetItemCount()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L135) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L135) **init_declarator** `nItem=0`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L135) **update_expression** `nItem++`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L136) **call_expression** `m_List.GetItemData( nItem )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L136) **init_declarator** `dwID = m_List.GetItemData( nItem )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L137) **binary_expression** `dwID == dwSLOT`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L137) **if_statement** `if( dwID == dwSLOT )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L138) **call_expression** `m_List.EnsureVisible( nItem, TRUE )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L139) **call_expression** `m_List.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L140) **call_expression** `GetDlgItem(m_List.GetDlgCtrlID())`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L140) **call_expression** `GotoDlgCtrl(GetDlgItem(m_List.GetDlgCtrlID()))`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L140) **call_expression** `m_List.GetDlgCtrlID()`

### CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonEdit — [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L147-L150)

`void CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L149) **call_expression** `DataEdit()`

### CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonDelete — [L152–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L152-L174)

`void CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L154) **if_statement** `if ( !m_pData )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L154) **unary_expression** `!m_pData`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L155) **return_statement** `return;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L158) **init_declarator** `nCHECKED = 0`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L159) **binary_expression** `nItem<m_List.GetItemCount()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L159) **call_expression** `m_List.GetItemCount()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L159) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++ )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L159) **init_declarator** `nItem=0`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L159) **update_expression** `nItem++`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L161) **call_expression** `m_List.GetCheck( nItem )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L161) **init_declarator** `bChecked = m_List.GetCheck( nItem )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L162) **if_statement** `if( bChecked)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L163) **call_expression** `m_List.GetItemData ( nItem )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L163) **cast_expression** `(DWORD) m_List.GetItemData ( nItem )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L163) **init_declarator** `dwID = (DWORD) m_List.GetItemData ( nItem )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L164) **call_expression** `m_pData->m_sACTIONQUICK[dwID].RESET()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L165) **update_expression** `nCHECKED ++`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L169) **binary_expression** `nCHECKED == 0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L169) **if_statement** `if ( nCHECKED == 0 )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L170) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L170) **call_expression** `GetSafeHwnd()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L173) **call_expression** `DataShow()`

### CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonClear — [L176–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L176-L185)

`void CCharEditPageSlotAction::OnBnClickedChareditActionslotButtonClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L178) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L178) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L178) **call_expression** `GetSafeHwnd()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L178) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L179) **binary_expression** `i<EMACTIONQUICK_SIZE`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L179) **for_statement** `for( int i=0; i<EMACTIONQUICK_SIZE; ++i )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L179) **init_declarator** `i=0`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L179) **update_expression** `++i`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L180) **call_expression** `m_pData->m_sACTIONQUICK[i].RESET()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L183) **call_expression** `DataShow()`

### CCharEditPageSlotAction::OnNMDblclkChareditActionslotList — [L187–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L187-L194)

`void CCharEditPageSlotAction::OnNMDblclkChareditActionslotList(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L189) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L189) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L191) **assignment_expression** `*pResult = 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L193) **call_expression** `DataEdit()`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CCharEditPageSlotAction, CPropertyPage)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L43) **call_expression** `BEGIN_MESSAGE_MAP(CCharEditPageSlotAction, CPropertyPage)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_ACTIONSLOT_BUTTON_EDIT, OnBnClickedChareditActionslotButtonEdit)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_ACTIONSLOT_BUTTON_DELETE, OnBnClickedChareditActionslotButtonDelete)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_ACTIONSLOT_BUTTON_CLEAR, OnBnClickedChareditActionslotButtonClear)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L47) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_CHAREDIT_ACTIONSLOT_LIST, OnNMDblclkChareditActionslotList)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L48) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L43)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L55)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L26)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L39)
- [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L149), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L193)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L65), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L133), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L173), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L183)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L72)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L38)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L114)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L48)
- [`EnsureVisible`](../../symbols/94.md#sym-949588cf2052fe7ad510b7ed0051e3a2e6970527): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L138)
- [`GetCheck`](../../symbols/75.md#sym-757158b114efe6c4045d9301989f063f1153579e): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L161)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L60)
- [`GetDlgCtrlID`](../../symbols/90.md#sym-90560121e7ea663c3c1acd7f94ff0031e314d00b): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L140)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L140)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L59)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L85), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L118)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L85), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L118)
- [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L135), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L159)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L107), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L136), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L163)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L87)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L105)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L126), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L170), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L178)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92)
- [`GotoDlgCtrl`](../../symbols/b9.md#sym-b94aa393dcacdb444cdda64893c52becaef05bb0): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L140)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L17)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L63)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L90)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L126), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L170)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L178)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L46)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L47)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L54)
- [`RESET`](../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L164), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L180)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L33)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L59)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L93)
- [`SetItemState`](../../symbols/8e.md#sym-8e520b99341a3d3d343acbd73ca16945501e1c91): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L139)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L78), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L96)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L92)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L189)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L19) `CCharEditPageSlotAction::CCharEditPageSlotAction(LOGFONT logfont, SCHARDATA2* pData)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L36) `void CCharEditPageSlotAction::DoDataExchange(CDataExchange* pDX)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotAction.cpp#L187) `void CCharEditPageSlotAction::OnNMDblclkChareditActionslotList(NMHDR *pNMHDR, LRESULT *pResult)`
