# RanSource/GMTool/CharEditPageSlotSkill.cpp

Source: [RanSource/GMTool/CharEditPageSlotSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp)

- Encoding: `utf-8-sig`; lines: 186
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L6) `CharEditPageSlotSkill.h` — relative-exact: [RanSource/GMTool/CharEditPageSlotSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L7) `CharEditTab.h` — relative-exact: [RanSource/GMTool/CharEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditTab.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L10) `GLCharData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L11) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L12) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L13) `DlgSkillList.h` — relative-exact: [RanSource/GMTool/DlgSkillList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.h)

## Function list
- [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L19-L29) `CCharEditPageSlotSkill::CCharEditPageSlotSkill(LOGFONT logfont, SCHARDATA2* pData) : CPropertyPage(CCharEditPageSlotSkill::IDD) , m_pFont ( NULL ) , m_pData( NULL )` → [`CCharEditPageSlotSkill`](../../symbols/3e.md#sym-3ed6631b08732e0c78685380760d58f556d5840b)
- [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L31-L34) `CCharEditPageSlotSkill::~CCharEditPageSlotSkill()` → [`~CCharEditPageSlotSkill`](../../symbols/c2.md#sym-c284cfe23272fd2bfacc10da2a689463ff8d1581)
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L36-L40) `void CCharEditPageSlotSkill::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L52–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L52-L68) `BOOL CCharEditPageSlotSkill::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L70–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L70-L97) `void CCharEditPageSlotSkill::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L99–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L99-L137) `void CCharEditPageSlotSkill::DataEdit()` → [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622)
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L139-L142) `void CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonEdit()` → [`OnBnClickedChareditSkillslotButtonEdit`](../../symbols/96.md#sym-96d0e0bcd59fc9bd8dddbc4b7d739492d4298ffc)
- [L144–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L144-L166) `void CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonDelete()` → [`OnBnClickedChareditSkillslotButtonDelete`](../../symbols/2b.md#sym-2b287f692a25a6fe6d73c1136360ae2b2b9a6b17)
- [L168–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L168-L177) `void CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonClear()` → [`OnBnClickedChareditSkillslotButtonClear`](../../symbols/e1.md#sym-e1a4fe664fb03bd515040543ace23bcbb84fcfd9)
- [L179–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L179-L186) `void CCharEditPageSlotSkill::OnNMDblclkChareditSkillslotList(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkChareditSkillslotList`](../../symbols/1d.md#sym-1d259059d2908a21da957025d6796bda95a46317)

### CCharEditPageSlotSkill::CCharEditPageSlotSkill — [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L19-L29)

`CCharEditPageSlotSkill::CCharEditPageSlotSkill(LOGFONT logfont, SCHARDATA2* pData) : CPropertyPage(CCharEditPageSlotSkill::IDD) , m_pFont ( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L24) **assignment_expression** `m_bDlgInit = FALSE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L25) **assignment_expression** `m_pFont = new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L25) **new_expression** `new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L26) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L28) **assignment_expression** `m_pData = pData`

### CCharEditPageSlotSkill::~CCharEditPageSlotSkill — [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L31-L34)

`CCharEditPageSlotSkill::~CCharEditPageSlotSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L33) **call_expression** `SAFE_DELETE ( m_pFont )`

### CCharEditPageSlotSkill::DoDataExchange — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L36-L40)

`void CCharEditPageSlotSkill::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L38) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L39) **call_expression** `DDX_Control(pDX, IDC_CHAREDIT_SKILLSLOT_LIST, m_List)`

### CCharEditPageSlotSkill::OnInitDialog — [L52–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L52-L68)

`BOOL CCharEditPageSlotSkill::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L54) **call_expression** `CPropertyPage::OnInitDialog()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L55) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L56) **assignment_expression** `m_bDlgInit = TRUE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L59) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L59) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L59) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L59) **call_expression** `m_List.GetExtendedStyle()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L59) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L60) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L61) **binary_expression** `( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L61) **binary_expression** `5* ( rectCtrl.right - rectCtrl.left )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L61) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L61) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L62) **binary_expression** `( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L62) **binary_expression** `20* ( rectCtrl.right - rectCtrl.left )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L62) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L62) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L63) **binary_expression** `( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L63) **binary_expression** `70* ( rectCtrl.right - rectCtrl.left )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L63) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L63) **call_expression** `m_List.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L65) **call_expression** `DataShow()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L67) **return_statement** `return TRUE;`

### CCharEditPageSlotSkill::DataShow — [L70–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L70-L97)

`void CCharEditPageSlotSkill::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L72) **call_expression** `m_List.DeleteAllItems()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L74) **if_statement** `if ( !m_pData )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L74) **unary_expression** `!m_pData`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L75) **return_statement** `return;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L78) **call_expression** `m_List.SetRedraw( FALSE )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L80) **binary_expression** `i<EMSKILLQUICK_SIZE`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L80) **for_statement** `for( int i=0; i<EMSKILLQUICK_SIZE; ++i )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L80) **init_declarator** `i=0`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L80) **update_expression** `++i`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L82) **init_declarator** `sID = m_pData->m_sSKILLQUICK[i]`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L84) **init_declarator** `strName = "<string>"`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L85) **call_expression** `GLSkillMan::GetInstance()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L85) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L85) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData( sID )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L86) **if_statement** `if ( pSkill )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L87) **assignment_expression** `strName = pSkill->GetName()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L87) **call_expression** `pSkill->GetName()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L90) **call_expression** `m_List.InsertItem( i, "<string>" )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L91) **call_expression** `_HLIB::cstringformat( "<string>", i )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L91) **call_expression** `_HLIB::cstringformat( "<string>", i ).GetString()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L91) **call_expression** `m_List.SetItemText( i, 1, _HLIB::cstringformat( "<string>", i ).GetString() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92) **call_expression** `_HLIB::cstringformat( "<string>", sID.wMainID, sID.wSubID, strName.c_str() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92) **call_expression** `_HLIB::cstringformat( "<string>", sID.wMainID, sID.wSubID, strName.c_str() ).GetString()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92) **call_expression** `m_List.SetItemText( i, 2, _HLIB::cstringformat( "<string>", sID.wMainID, sID.wSubID, strName.c_str() ).GetString() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92) **call_expression** `strName.c_str()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L93) **call_expression** `m_List.SetItemData( i, i )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L96) **call_expression** `m_List.SetRedraw( TRUE )`

### CCharEditPageSlotSkill::DataEdit — [L99–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L99-L137)

`void CCharEditPageSlotSkill::DataEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L101) **if_statement** `if ( !m_pData )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L101) **unary_expression** `!m_pData`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L102) **return_statement** `return;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L105) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L105) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L105) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L106) **binary_expression** `nSelect == -1`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L106) **if_statement** `if( nSelect == -1 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L106) **return_statement** `return;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L107) **call_expression** `m_List.GetItemData ( nSelect )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L107) **cast_expression** `(DWORD) m_List.GetItemData ( nSelect )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L107) **init_declarator** `dwSLOT = (DWORD) m_List.GetItemData ( nSelect )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L109) **binary_expression** `dwSLOT >= EMSKILLQUICK_SIZE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L109) **if_statement** `if ( dwSLOT >= EMSKILLQUICK_SIZE )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L110) **return_statement** `return;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L114) **binary_expression** `dlg.DoModal() == IDOK`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L114) **call_expression** `dlg.DoModal()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L114) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L116) **init_declarator** `sID = dlg.m_SELECTED`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L117) **call_expression** `GLSkillMan::GetInstance()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L117) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L117) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sID )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L118) **if_statement** `if ( pSKILL )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L119) **binary_expression** `pSKILL->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L119) **if_statement** `if ( pSKILL->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L120) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L120) **call_expression** `GetSafeHwnd()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L121) **return_statement** `return;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L124) **assignment_expression** `m_pData->m_sSKILLQUICK[dwSLOT] = dlg.m_SELECTED`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L125) **call_expression** `DataShow()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L127) **binary_expression** `nItem<m_List.GetItemCount()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L127) **call_expression** `m_List.GetItemCount()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L127) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L127) **init_declarator** `nItem=0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L127) **update_expression** `nItem++`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L128) **call_expression** `m_List.GetItemData( nItem )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L128) **init_declarator** `dwID = m_List.GetItemData( nItem )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L129) **binary_expression** `dwID == dwSLOT`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L129) **if_statement** `if( dwID == dwSLOT )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L130) **call_expression** `m_List.EnsureVisible( nItem, TRUE )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L131) **call_expression** `m_List.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L132) **call_expression** `GetDlgItem(m_List.GetDlgCtrlID())`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L132) **call_expression** `GotoDlgCtrl(GetDlgItem(m_List.GetDlgCtrlID()))`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L132) **call_expression** `m_List.GetDlgCtrlID()`

### CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonEdit — [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L139-L142)

`void CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L141) **call_expression** `DataEdit()`

### CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonDelete — [L144–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L144-L166)

`void CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L146) **if_statement** `if ( !m_pData )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L146) **unary_expression** `!m_pData`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L147) **return_statement** `return;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L150) **init_declarator** `nCHECKED = 0`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L151) **binary_expression** `nItem<m_List.GetItemCount()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L151) **call_expression** `m_List.GetItemCount()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L151) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++ )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L151) **init_declarator** `nItem=0`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L151) **update_expression** `nItem++`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L153) **call_expression** `m_List.GetCheck( nItem )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L153) **init_declarator** `bChecked = m_List.GetCheck( nItem )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L154) **if_statement** `if( bChecked)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L155) **call_expression** `m_List.GetItemData ( nItem )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L155) **cast_expression** `(DWORD) m_List.GetItemData ( nItem )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L155) **init_declarator** `dwID = (DWORD) m_List.GetItemData ( nItem )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L156) **assignment_expression** `m_pData->m_sSKILLQUICK[dwID] = NATIVEID_NULL()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L156) **call_expression** `NATIVEID_NULL()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L157) **update_expression** `nCHECKED ++`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L161) **binary_expression** `nCHECKED == 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L161) **if_statement** `if ( nCHECKED == 0 )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L162) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L162) **call_expression** `GetSafeHwnd()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L165) **call_expression** `DataShow()`

### CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonClear — [L168–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L168-L177)

`void CCharEditPageSlotSkill::OnBnClickedChareditSkillslotButtonClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L170) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L170) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L170) **call_expression** `GetSafeHwnd()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L170) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L171) **binary_expression** `i<EMSKILLQUICK_SIZE`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L171) **for_statement** `for( int i=0; i<EMSKILLQUICK_SIZE; ++i )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L171) **init_declarator** `i=0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L171) **update_expression** `++i`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L172) **assignment_expression** `m_pData->m_sSKILLQUICK[i] = NATIVEID_NULL()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L172) **call_expression** `NATIVEID_NULL()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L175) **call_expression** `DataShow()`

### CCharEditPageSlotSkill::OnNMDblclkChareditSkillslotList — [L179–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L179-L186)

`void CCharEditPageSlotSkill::OnNMDblclkChareditSkillslotList(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L181) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L181) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L183) **assignment_expression** `*pResult = 0`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L185) **call_expression** `DataEdit()`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CCharEditPageSlotSkill, CPropertyPage)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L43) **call_expression** `BEGIN_MESSAGE_MAP(CCharEditPageSlotSkill, CPropertyPage)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_SKILLSLOT_BUTTON_EDIT, OnBnClickedChareditSkillslotButtonEdit)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_SKILLSLOT_BUTTON_DELETE, OnBnClickedChareditSkillslotButtonDelete)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_CHAREDIT_SKILLSLOT_BUTTON_CLEAR, OnBnClickedChareditSkillslotButtonClear)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L47) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_CHAREDIT_SKILLSLOT_LIST, OnNMDblclkChareditSkillslotList)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L48) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L43)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L55)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L26)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L39)
- [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L141), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L185)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L65), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L125), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L165), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L175)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L72)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L38)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L114)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L48)
- [`EnsureVisible`](../../symbols/94.md#sym-949588cf2052fe7ad510b7ed0051e3a2e6970527): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L130)
- [`GetCheck`](../../symbols/75.md#sym-757158b114efe6c4045d9301989f063f1153579e): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L153)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L60)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L85), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L117)
- [`GetDlgCtrlID`](../../symbols/90.md#sym-90560121e7ea663c3c1acd7f94ff0031e314d00b): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L132)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L132)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L59)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L85), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L117)
- [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L127), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L151)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L107), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L128), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L155)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L87)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L105)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L120), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L162), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L170)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92)
- [`GotoDlgCtrl`](../../symbols/b9.md#sym-b94aa393dcacdb444cdda64893c52becaef05bb0): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L132)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L17)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L63)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L90)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L120), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L162)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L170)
- [`NATIVEID_NULL`](../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L156), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L172)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L46)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L47)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L54)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L33)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L59)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L93)
- [`SetItemState`](../../symbols/8e.md#sym-8e520b99341a3d3d343acbd73ca16945501e1c91): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L131)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L78), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L96)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L92)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L181)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L19) `CCharEditPageSlotSkill::CCharEditPageSlotSkill(LOGFONT logfont, SCHARDATA2* pData)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L36) `void CCharEditPageSlotSkill::DoDataExchange(CDataExchange* pDX)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/CharEditPageSlotSkill.cpp#L179) `void CCharEditPageSlotSkill::OnNMDblclkChareditSkillslotList(NMHDR *pNMHDR, LRESULT *pResult)`
