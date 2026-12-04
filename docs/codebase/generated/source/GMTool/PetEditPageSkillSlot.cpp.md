# RanSource/GMTool/PetEditPageSkillSlot.cpp

Source: [RanSource/GMTool/PetEditPageSkillSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp)

- Encoding: `utf-8-sig`; lines: 128
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L6) `PetEditPageSkillSlot.h` — relative-exact: [RanSource/GMTool/PetEditPageSkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L7) `PetEditTab.h` — relative-exact: [RanSource/GMTool/PetEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L9) `GLPet.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L10) `DlgPetSkillList.h` — relative-exact: [RanSource/GMTool/DlgPetSkillList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetSkillList.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L11) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L12) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L13) `.\peteditpageskillslot.h` — relative-casefold: [RanSource/GMTool/PetEditPageSkillSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.h)

## Function list
- [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L19-L29) `CPetEditPageSkillSlot::CPetEditPageSkillSlot(LOGFONT logfont, GLPET* pData) : CPropertyPage(CPetEditPageSkillSlot::IDD) , m_pFont ( NULL ) , m_pData( NULL )` → [`CPetEditPageSkillSlot`](../../symbols/06.md#sym-06cf4f38006f798a7901fd9a8f06873c74a85bce)
- [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L31-L34) `CPetEditPageSkillSlot::~CPetEditPageSkillSlot()` → [`~CPetEditPageSkillSlot`](../../symbols/08.md#sym-08b0392cdb6a3af0c2a127b53004e2e4f417d40a)
- [L36–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L36-L39) `void CPetEditPageSkillSlot::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L51–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L51-L60) `BOOL CPetEditPageSkillSlot::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L62–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L62-L90) `void CPetEditPageSkillSlot::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L92–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L92-L102) `void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonSet0()` → [`OnBnClickedPeteditskillslotButtonSet0`](../../symbols/d8.md#sym-d8031424d6c2cac50b10f5ef8f1f3b74058ec5b4)
- [L104–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L104-L110) `void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonReset0()` → [`OnBnClickedPeteditskillslotButtonReset0`](../../symbols/2d.md#sym-2d7bb70745a258fa77d00e22b87d2783c67a4180)
- [L112–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L112-L120) `void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonSet1()` → [`OnBnClickedPeteditskillslotButtonSet1`](../../symbols/d2.md#sym-d2dfbf6ea555dad9d5121971150a95558ddde1c4)
- [L122–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L122-L128) `void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonReset1()` → [`OnBnClickedPeteditskillslotButtonReset1`](../../symbols/5c.md#sym-5c6bb5b39a78b81072805af7d2bd807d654df8b5)

### CPetEditPageSkillSlot::CPetEditPageSkillSlot — [L19–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L19-L29)

`CPetEditPageSkillSlot::CPetEditPageSkillSlot(LOGFONT logfont, GLPET* pData) : CPropertyPage(CPetEditPageSkillSlot::IDD) , m_pFont ( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L24) **assignment_expression** `m_bDlgInit = FALSE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L25) **assignment_expression** `m_pFont = new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L25) **new_expression** `new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L26) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L28) **assignment_expression** `m_pData = pData`

### CPetEditPageSkillSlot::~CPetEditPageSkillSlot — [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L31-L34)

`CPetEditPageSkillSlot::~CPetEditPageSkillSlot()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L33) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPetEditPageSkillSlot::DoDataExchange — [L36–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L36-L39)

`void CPetEditPageSkillSlot::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L38) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPetEditPageSkillSlot::OnInitDialog — [L51–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L51-L60)

`BOOL CPetEditPageSkillSlot::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L53) **call_expression** `CPropertyPage::OnInitDialog()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L54) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L55) **assignment_expression** `m_bDlgInit = TRUE`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L57) **call_expression** `DataShow()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L59) **return_statement** `return TRUE;`

### CPetEditPageSkillSlot::DataShow — [L62–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L62-L90)

`void CPetEditPageSkillSlot::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L64) **if_statement** `if( !m_pData )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L64) **return_statement** `return;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L64) **unary_expression** `!m_pData`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L67) **init_declarator** `sID = m_pData->m_sActiveSkillID_A`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L68) **init_declarator** `strSkill = "<string>"`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L69) **call_expression** `GLSkillMan::GetInstance()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L69) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L69) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sID )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L70) **if_statement** `if ( pSKILL )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L71) **assignment_expression** `strSkill = pSKILL->GetName()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L71) **call_expression** `pSKILL->GetName()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L74) **call_expression** `strName.Format( "<string>", sID.wMainID, sID.wSubID, strSkill.c_str() )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L74) **call_expression** `strSkill.c_str()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L75) **call_expression** `SetWin_Text( this, IDC_PETEDITSKILLSLOT_EDIT_SLOT_0, strName.GetString() )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L75) **call_expression** `strName.GetString()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L80) **init_declarator** `sID = m_pData->m_sActiveSkillID_B`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L81) **init_declarator** `strSkill = "<string>"`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L82) **call_expression** `GLSkillMan::GetInstance()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L82) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L82) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sID )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L83) **if_statement** `if ( pSKILL )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L84) **assignment_expression** `strSkill = pSKILL->GetName()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L84) **call_expression** `pSKILL->GetName()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L87) **call_expression** `strName.Format( "<string>", sID.wMainID, sID.wSubID, strSkill.c_str() )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L87) **call_expression** `strSkill.c_str()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L88) **call_expression** `SetWin_Text( this, IDC_PETEDITSKILLSLOT_EDIT_SLOT_1, strName.GetString() )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L88) **call_expression** `strName.GetString()`

### CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonSet0 — [L92–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L92-L102)

`void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonSet0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L94) **if_statement** `if( !m_pData )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L94) **return_statement** `return;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L94) **unary_expression** `!m_pData`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L97) **binary_expression** `dlg.DoModal() == IDOK`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L97) **call_expression** `dlg.DoModal()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L97) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L99) **assignment_expression** `m_pData->m_sActiveSkillID_A = dlg.m_SELECTED`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L100) **call_expression** `DataShow()`

### CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonReset0 — [L104–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L104-L110)

`void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonReset0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L106) **if_statement** `if( !m_pData )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L106) **return_statement** `return;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L106) **unary_expression** `!m_pData`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L108) **assignment_expression** `m_pData->m_sActiveSkillID_A = NATIVEID_NULL()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L108) **call_expression** `NATIVEID_NULL()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L109) **call_expression** `DataShow()`

### CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonSet1 — [L112–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L112-L120)

`void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonSet1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L115) **binary_expression** `dlg.DoModal() == IDOK`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L115) **call_expression** `dlg.DoModal()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L115) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L117) **assignment_expression** `m_pData->m_sActiveSkillID_B = dlg.m_SELECTED`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L118) **call_expression** `DataShow()`

### CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonReset1 — [L122–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L122-L128)

`void CPetEditPageSkillSlot::OnBnClickedPeteditskillslotButtonReset1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L124) **if_statement** `if( !m_pData )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L124) **return_statement** `return;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L124) **unary_expression** `!m_pData`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L126) **assignment_expression** `m_pData->m_sActiveSkillID_B = NATIVEID_NULL()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L126) **call_expression** `NATIVEID_NULL()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L127) **call_expression** `DataShow()`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CPetEditPageSkillSlot, CPropertyPage)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L42) **call_expression** `BEGIN_MESSAGE_MAP(CPetEditPageSkillSlot, CPropertyPage)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_PETEDITSKILLSLOT_BUTTON_SET_0, OnBnClickedPeteditskillslotButtonSet0)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_PETEDITSKILLSLOT_BUTTON_RESET_0, OnBnClickedPeteditskillslotButtonReset0)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_PETEDITSKILLSLOT_BUTTON_SET_1, OnBnClickedPeteditskillslotButtonSet1)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_PETEDITSKILLSLOT_BUTTON_RESET_1, OnBnClickedPeteditskillslotButtonReset1)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L47) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L42)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L54)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L26)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L57), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L100), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L109), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L118), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L127)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L38)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L97), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L115)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L47)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L74), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L87)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L69), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L82)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L69), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L82)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L71), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L84)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L75), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L88)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L17)
- [`NATIVEID_NULL`](../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L108), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L126)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L46)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L53)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L33)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L75), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L88)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L74), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L87)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L19) `CPetEditPageSkillSlot::CPetEditPageSkillSlot(LOGFONT logfont, GLPET* pData)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditPageSkillSlot.cpp#L36) `void CPetEditPageSkillSlot::DoDataExchange(CDataExchange* pDX)`
