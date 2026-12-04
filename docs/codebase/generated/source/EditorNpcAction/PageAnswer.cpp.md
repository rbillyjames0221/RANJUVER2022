# RanSource/EditorNpcAction/PageAnswer.cpp

Source: [RanSource/EditorNpcAction/PageAnswer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp)

- Encoding: `utf-8-sig`; lines: 327
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L5) `EditorNpcAction.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L6) `PageAnswer.h` — relative-exact: [RanSource/EditorNpcAction/PageAnswer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorNpcAction/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L10) `NpcTalkControl.h` — basename-candidate: [RanSource/Lib_Client/NpcTalk/NpcTalkControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkControl.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L12) `NpcTalk.h` — basename-candidate: [RanSource/Lib_Client/NpcTalk/NpcTalk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalk.h)

## Function list
- [L18–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L18-L26) `CPageAnswer::CPageAnswer( LOGFONT logfont ) : CPropertyPage(CPageAnswer::IDD) , m_pFont ( NULL ) , m_pOrgDialogueCase(NULL) , m_pNpcDialogueSet(NULL)` → [`CPageAnswer`](../../symbols/29.md#sym-29a8eb666f86c028d40466f1c2001a8c13a28037)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L28-L31) `CPageAnswer::~CPageAnswer()` → [`~CPageAnswer`](../../symbols/33.md#sym-3391c9c3fafdf341cceeecb94764880504947a56)
- [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L33-L37) `void CPageAnswer::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L57–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L57-L88) `BOOL CPageAnswer::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L90–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L90-L107) `void CPageAnswer::SetDialogueCase ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogueCase* pDialogueCase )` → [`SetDialogueCase`](../../symbols/a7.md#sym-a76bc6908a709b82a058f86e6dd5831308c852a2)
- [L109–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L109-L117) `void CPageAnswer::OnBnClickedButtonOk()` → [`OnBnClickedButtonOk`](../../symbols/4f.md#sym-4f134e0f9a755aa3d2608415dbc714e0ff0479a9)
- [L119–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L119-L122) `void CPageAnswer::OnBnClickedButtonCancel()` → [`OnBnClickedButtonCancel`](../../symbols/11.md#sym-111529af2951b1b355646cbddb547c2d9374377d)
- [L124–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L124-L182) `void CPageAnswer::DataShow ()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L184–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L184-L193) `void CPageAnswer::DataSave ()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L195–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L195-L199) `void CPageAnswer::OnBnClickedButtonAnswerAdd()` → [`OnBnClickedButtonAnswerAdd`](../../symbols/86.md#sym-86c0e27befc57480a38a31060437f8e20c9a247c)
- [L201–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L201-L212) `void CPageAnswer::OnBnClickedButtonAnswerEdit()` → [`OnBnClickedButtonAnswerEdit`](../../symbols/d7.md#sym-d769833c264ff59ff20a231e9a1acfad179659c8)
- [L214–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L214-L230) `void CPageAnswer::OnBnClickedButtonAnswerCopy()` → [`OnBnClickedButtonAnswerCopy`](../../symbols/b1.md#sym-b18da5886fce946fa1bfe5e0533a0688cccc03a3)
- [L232–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L232-L249) `void CPageAnswer::OnBnClickedButtonAnswerDelete()` → [`OnBnClickedButtonAnswerDelete`](../../symbols/b8.md#sym-b8752a6a8a5feed0bce611d3fd4871d1902a1262)
- [L251–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L251-L258) `void CPageAnswer::OnBnClickedButtonAnswerDeleteall()` → [`OnBnClickedButtonAnswerDeleteall`](../../symbols/17.md#sym-178712a99f24075f255a3f2f0e16c5aee63160f6)
- [L260–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L260-L275) `void CPageAnswer::OnBnClickedButtonAnswerUp()` → [`OnBnClickedButtonAnswerUp`](../../symbols/63.md#sym-6363b11efaccb8af899a3f7eac409940653841eb)
- [L277–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L277-L292) `void CPageAnswer::OnBnClickedButtonAnswerDown()` → [`OnBnClickedButtonAnswerDown`](../../symbols/92.md#sym-9200c570a41631cda14c0c5b13a088246a75ce4d)
- [L294–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L294-L304) `void CPageAnswer::OnBnClickedButtonConditionEdit()` → [`OnBnClickedButtonConditionEdit`](../../symbols/ce.md#sym-cebae812be7d939ed7975ce24ec13d1318ed1ac6)
- [L306–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L306-L313) `void CPageAnswer::OnBnClickedButtonConditionDelete()` → [`OnBnClickedButtonConditionDelete`](../../symbols/4a.md#sym-4abb8740f9e369e8ecddf30c421d1d3b09db173a)
- [L315–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L315-L327) `void CPageAnswer::OnNMDblclkListAnswers(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListAnswers`](../../symbols/f7.md#sym-f79255bf91514b732efdb80efd6ac866a4716559)

### CPageAnswer::CPageAnswer — [L18–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L18-L26)

`CPageAnswer::CPageAnswer( LOGFONT logfont ) : CPropertyPage(CPageAnswer::IDD) , m_pFont ( NULL ) , m_pOrgDialogueCase(NULL) , m_pNpcDialogueSet(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L24) **assignment_expression** `m_pFont = new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L24) **new_expression** `new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L25) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageAnswer::~CPageAnswer — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L28-L31)

`CPageAnswer::~CPageAnswer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L30) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageAnswer::DoDataExchange — [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L33-L37)

`void CPageAnswer::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L35) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L36) **call_expression** `DDX_Control(pDX, IDC_LIST_ANSWERS, m_ctrlAnswer)`

### CPageAnswer::OnInitDialog — [L57–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L57-L88)

`BOOL CPageAnswer::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L59) **call_expression** `CPropertyPage::OnInitDialog()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L60) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L61) **assignment_expression** `m_bDlgInit = TRUE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L63) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L64) **binary_expression** `m_ctrlAnswer.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L64) **binary_expression** `m_ctrlAnswer.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L64) **call_expression** `m_ctrlAnswer.GetExtendedStyle()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L64) **call_expression** `m_ctrlAnswer.SetExtendedStyle ( m_ctrlAnswer.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L67) **call_expression** `m_ctrlAnswer.GetClientRect ( &rect )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L68) **binary_expression** `rect.right - rect.left`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L68) **init_declarator** `Width = rect.right - rect.left`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L71) **init_declarator** `ColumnCount = 4`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L72) **init_declarator** `* ColumnName[ColumnCount] = { "<string>", "<string>", "<string>", "<string>" }`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L73) **init_declarator** `ColumnWidthPercent[ColumnCount] = { 5, 45, 15, 35 }`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L75) **binary_expression** `i < ColumnCount`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L75) **for_statement** `for ( int i = 0; i < ColumnCount; i++ )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L75) **init_declarator** `i = 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L75) **update_expression** `i++`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L77) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L77-L78) **assignment_expression** `lvcolumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L77-L78) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L77-L78) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L79) **assignment_expression** `lvcolumn.fmt = LVCFMT_LEFT`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L80) **assignment_expression** `lvcolumn.pszText = ColumnName[i]`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L81) **assignment_expression** `lvcolumn.iSubItem = i`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L82) **assignment_expression** `lvcolumn.cx = ( Width * ColumnWidthPercent[i] ) / 100`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L82) **binary_expression** `( Width * ColumnWidthPercent[i] ) / 100`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L82) **binary_expression** `Width * ColumnWidthPercent[i]`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L83) **call_expression** `m_ctrlAnswer.InsertColumn (i, &lvcolumn)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L87) **return_statement** `return TRUE;`

### CPageAnswer::SetDialogueCase — [L90–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L90-L107)

`void CPageAnswer::SetDialogueCase ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogueCase* pDialogueCase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L92) **binary_expression** `pDialogueCase && "<string>"`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L92) **call_expression** `assert ( pDialogueCase && "<string>" )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L94) **call_expression** `m_DummyTalkControl.RemoveTalk ()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L95) **call_expression** `m_DummyDialogueCase.Reset ()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L97) **assignment_expression** `m_pNpcDialogueSet = pNpcDialogueSet`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L98) **assignment_expression** `m_pOrgDialogueCase = pDialogueCase`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L99) **assignment_expression** `m_DummyDialogueCase = *pDialogueCase`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L101) **call_expression** `m_DummyDialogueCase.GetTalkControl ()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L101) **if_statement** `if ( m_DummyDialogueCase.GetTalkControl () )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L103) **assignment_expression** `m_DummyTalkControl = *(m_DummyDialogueCase.GetTalkControl ())`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L103) **call_expression** `m_DummyDialogueCase.GetTalkControl ()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L106) **call_expression** `DataShow ()`

### CPageAnswer::OnBnClickedButtonOk — [L109–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L109-L117)

`void CPageAnswer::OnBnClickedButtonOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L111) **call_expression** `DataSave ()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L113) **assignment_expression** `*m_pOrgDialogueCase = m_DummyDialogueCase`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L113) **if_statement** `if ( m_pOrgDialogueCase )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L115) **call_expression** `m_pSheetTab->SetActivePage ( PAGE_ACTION )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L116) **call_expression** `m_pSheetTab->m_PageAction.UpdateList()`

### CPageAnswer::OnBnClickedButtonCancel — [L119–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L119-L122)

`void CPageAnswer::OnBnClickedButtonCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L121) **call_expression** `m_pSheetTab->SetActivePage ( PAGE_ACTION )`

### CPageAnswer::DataShow — [L124–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L124-L182)

`void CPageAnswer::DataShow ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L127) **call_expression** `m_DummyDialogueCase.GetCondition()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L127) **init_declarator** `* pCondition = m_DummyDialogueCase.GetCondition()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L128) **call_expression** `pCondition->GetConditionText( strCondition )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L128) **if_statement** `if ( pCondition )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L130) **call_expression** `SetWin_Text ( this, IDC_EDIT_STATEMENT, m_DummyDialogueCase.GetBasicTalk().c_str() )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L130) **call_expression** `m_DummyDialogueCase.GetBasicTalk()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L130) **call_expression** `m_DummyDialogueCase.GetBasicTalk().c_str()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L131) **call_expression** `SetWin_Text ( this, IDC_EDIT_CONDITION, strCondition.c_str() )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L131) **call_expression** `strCondition.c_str()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L133) **call_expression** `m_ctrlAnswer.DeleteAllItems ()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L134) **call_expression** `m_ctrlAnswer.SetRedraw( FALSE )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L136) **init_declarator** `szTemp[32] = {0}`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L138) **call_expression** `m_DummyTalkControl.GetTalkMap ()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L138) **init_declarator** `* pMap = m_DummyTalkControl.GetTalkMap ()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L140) **call_expression** `pMap->begin()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L140) **init_declarator** `iter = pMap->begin()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L141) **call_expression** `pMap->end()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L141) **init_declarator** `iter_end = pMap->end()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L142) **binary_expression** `iter!=iter_end`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L142) **for_statement** `for ( int nIndex = 0; iter!=iter_end; ++iter, nIndex++ )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L142) **init_declarator** `nIndex = 0`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L142) **update_expression** `++iter`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L142) **update_expression** `nIndex++`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L144) **init_declarator** `* pNpcTalk = (*iter).second`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L145) **call_expression** `_snprintf( szTemp, 32, "<string>", pNpcTalk->m_dwNID )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L147) **call_expression** `m_ctrlAnswer.InsertItem ( nIndex, szTemp )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L147) **init_declarator** `nItem = m_ctrlAnswer.InsertItem ( nIndex, szTemp )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L148) **call_expression** `m_ctrlAnswer.SetItemText ( nIndex, 1, pNpcTalk->GetTalk() )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L148) **call_expression** `pNpcTalk->GetTalk()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L149) **call_expression** `SNpcTalk::strACTIONTYPE[pNpcTalk->m_nACTION].c_str()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L149) **call_expression** `m_ctrlAnswer.SetItemText ( nIndex, 2, SNpcTalk::strACTIONTYPE[pNpcTalk->m_nACTION].c_str() )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L153) **switch_statement** `switch ( pNpcTalk->m_nACTION )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L155) **case_statement** `case SNpcTalk::EM_PAGE_MOVE`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L156) **call_expression** `m_pNpcDialogueSet->GetDlgText( pNpcTalk->m_dwACTION_NO, strACT_NO )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L157) **break_statement** `break;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L159) **case_statement** `case SNpcTalk::EM_BASIC`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L160) **assignment_expression** `strACT_NO = SNpcTalk::szBASICDESC[pNpcTalk->m_dwACTION_NO].c_str()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L160) **call_expression** `SNpcTalk::szBASICDESC[pNpcTalk->m_dwACTION_NO].c_str()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L161) **break_statement** `break;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L163) **case_statement** `case SNpcTalk::EM_QUEST_START`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L164) **call_expression** `m_pNpcDialogueSet->GetDlgText( pNpcTalk->m_dwACTION_NO, strACT_NO )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L165) **break_statement** `break;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L167) **case_statement** `case SNpcTalk::EM_QUEST_STEP`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L168) **call_expression** `m_pNpcDialogueSet->GetDlgText( pNpcTalk->m_dwACTION_NO, strACT_NO )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L169) **break_statement** `break;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L171) **case_statement** `default`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L172) **call_expression** `_snprintf( szTemp, 32, "<string>", pNpcTalk->m_dwACTION_NO )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L173) **assignment_expression** `strACT_NO = szTemp`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L174) **break_statement** `break;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L177) **call_expression** `m_ctrlAnswer.SetItemText ( nIndex, 3, strACT_NO.c_str() )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L177) **call_expression** `strACT_NO.c_str()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L178) **call_expression** `m_ctrlAnswer.SetItemData ( nItem, (DWORD_PTR)pNpcTalk->m_dwNID )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L178) **cast_expression** `(DWORD_PTR)pNpcTalk->m_dwNID`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L181) **call_expression** `m_ctrlAnswer.SetRedraw( TRUE )`

### CPageAnswer::DataSave — [L184–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L184-L193)

`void CPageAnswer::DataSave ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L186) **call_expression** `GetWin_Text ( this, IDC_EDIT_STATEMENT )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L186) **init_declarator** `strTalk = GetWin_Text ( this, IDC_EDIT_STATEMENT )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L188) **call_expression** `m_DummyDialogueCase.SetBasicTalk ( strTalk.GetString() )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L188) **call_expression** `strTalk.GetString()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L189) **call_expression** `m_DummyDialogueCase.ResetTalkControl ()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L191) **call_expression** `m_DummyTalkControl.GetTalkMap()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L191) **call_expression** `m_DummyTalkControl.GetTalkMap()->size ()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L191) **if_statement** `if ( m_DummyTalkControl.GetTalkMap()->size () )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L192) **call_expression** `m_DummyDialogueCase.SetTalkControl ( m_DummyTalkControl )`

### CPageAnswer::OnBnClickedButtonAnswerAdd — [L195–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L195-L199)

`void CPageAnswer::OnBnClickedButtonAnswerAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L197) **call_expression** `DataSave ()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L198) **call_expression** `m_pSheetTab->ActiveActionTalk ( PAGE_ANSWER, m_pSheetTab->GetDialogueSet(), &m_DummyTalkControl, FALSE, NULL )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L198) **call_expression** `m_pSheetTab->GetDialogueSet()`

### CPageAnswer::OnBnClickedButtonAnswerEdit — [L201–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L201-L212)

`void CPageAnswer::OnBnClickedButtonAnswerEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L203) **call_expression** `DataSave ()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L204) **call_expression** `m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L204) **init_declarator** `pos = m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L205) **call_expression** `m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L205) **init_declarator** `nItem = m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L206) **binary_expression** `nItem == -1`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L206) **if_statement** `if ( nItem == -1 )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L207) **return_statement** `return ;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L209) **call_expression** `m_ctrlAnswer.GetItemData ( nItem )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L209) **cast_expression** `(DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L209) **init_declarator** `NativeID = (DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L211) **call_expression** `m_DummyTalkControl.GetTalk(NativeID)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L211) **call_expression** `m_pSheetTab->ActiveActionTalk ( PAGE_ANSWER, m_pSheetTab->GetDialogueSet(), &m_DummyTalkControl, TRUE, m_DummyTalkControl.GetTalk(NativeID) )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L211) **call_expression** `m_pSheetTab->GetDialogueSet()`

### CPageAnswer::OnBnClickedButtonAnswerCopy — [L214–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L214-L230)

`void CPageAnswer::OnBnClickedButtonAnswerCopy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L216) **call_expression** `m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L216) **init_declarator** `pos = m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L217) **call_expression** `m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L217) **init_declarator** `nItem = m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L218) **binary_expression** `nItem == -1`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L218) **if_statement** `if ( nItem == -1 )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L219) **return_statement** `return ;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L221) **call_expression** `m_ctrlAnswer.GetItemData ( nItem )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L221) **cast_expression** `(DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L221) **init_declarator** `NativeID = (DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L223) **call_expression** `m_DummyTalkControl.GetTalk(NativeID)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L223) **init_declarator** `* pTalk = m_DummyTalkControl.GetTalk(NativeID)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L224) **init_declarator** `* pNewTalk = new SNpcTalk`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L224) **new_expression** `new SNpcTalk`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L225) **assignment_expression** `*pNewTalk = *pTalk`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L226) **assignment_expression** `pNewTalk->m_dwNID = m_DummyTalkControl.MakeTalkNID ()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L226) **call_expression** `m_DummyTalkControl.MakeTalkNID ()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L227) **call_expression** `m_DummyTalkControl.AddTalk( pNewTalk )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L229) **call_expression** `DataShow ()`

### CPageAnswer::OnBnClickedButtonAnswerDelete — [L232–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L232-L249)

`void CPageAnswer::OnBnClickedButtonAnswerDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L234) **call_expression** `m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L234) **init_declarator** `pos = m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L235) **call_expression** `m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L235) **init_declarator** `nItem = m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L236) **binary_expression** `nItem == -1`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L236) **if_statement** `if ( nItem == -1 )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L237) **return_statement** `return;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L239) **call_expression** `m_ctrlAnswer.GetItemData ( nItem )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L239) **cast_expression** `(DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L239) **init_declarator** `NativeID = (DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L240) **call_expression** `m_DummyTalkControl.GetTalk ( NativeID )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L240) **call_expression** `m_DummyTalkControl.GetTalk ( NativeID )->GetTalk()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L240) **init_declarator** `BasicTalk = m_DummyTalkControl.GetTalk ( NativeID )->GetTalk()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L242) **call_expression** `strTemp.Format ( "<string>", NativeID, BasicTalk )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L244) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L244) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L244) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L244) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L246) **call_expression** `m_DummyTalkControl.DelTalk ( NativeID )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L247) **call_expression** `DataShow ()`

### CPageAnswer::OnBnClickedButtonAnswerDeleteall — [L251–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L251-L258)

`void CPageAnswer::OnBnClickedButtonAnswerDeleteall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L253) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L253) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L253) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L253) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L255) **call_expression** `m_DummyTalkControl.RemoveTalk ()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L256) **call_expression** `DataShow ()`

### CPageAnswer::OnBnClickedButtonAnswerUp — [L260–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L260-L275)

`void CPageAnswer::OnBnClickedButtonAnswerUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L262) **call_expression** `m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L262) **init_declarator** `pos = m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L263) **call_expression** `m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L263) **init_declarator** `nItem = m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L264) **binary_expression** `nItem == -1`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L264) **if_statement** `if ( nItem == -1 )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L265) **return_statement** `return;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L267) **call_expression** `m_ctrlAnswer.GetItemData ( nItem )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L267) **cast_expression** `(DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L267) **init_declarator** `dwNID = (DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L268) **call_expression** `m_DummyTalkControl.ToUp ( dwNID )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L268) **init_declarator** `dwNID_NEW = m_DummyTalkControl.ToUp ( dwNID )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L270) **binary_expression** `UINT_MAX != dwNID_NEW`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L270) **if_statement** `if( UINT_MAX != dwNID_NEW )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L272) **call_expression** `DataShow ()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L273) **binary_expression** `LVIS_SELECTED \| LVIS_FOCUSED`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L273) **call_expression** `m_ctrlAnswer.SetItemState( --nItem, LVIS_SELECTED \| LVIS_FOCUSED, LVIS_SELECTED \| LVIS_FOCUSED )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L273) **update_expression** `--nItem`

### CPageAnswer::OnBnClickedButtonAnswerDown — [L277–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L277-L292)

`void CPageAnswer::OnBnClickedButtonAnswerDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L279) **call_expression** `m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L279) **init_declarator** `pos = m_ctrlAnswer.GetFirstSelectedItemPosition ()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L280) **call_expression** `m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L280) **init_declarator** `nItem = m_ctrlAnswer.GetNextSelectedItem ( pos )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L281) **binary_expression** `nItem == -1`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L281) **if_statement** `if ( nItem == -1 )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L282) **return_statement** `return;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L284) **call_expression** `m_ctrlAnswer.GetItemData ( nItem )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L284) **cast_expression** `(DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L284) **init_declarator** `dwNID = (DWORD) m_ctrlAnswer.GetItemData ( nItem )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L285) **call_expression** `m_DummyTalkControl.ToDown ( dwNID )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L285) **init_declarator** `dwNID_NEW = m_DummyTalkControl.ToDown ( dwNID )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L287) **binary_expression** `UINT_MAX != dwNID_NEW`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L287) **if_statement** `if( UINT_MAX != dwNID_NEW )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L289) **call_expression** `DataShow ()`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L290) **binary_expression** `LVIS_SELECTED \| LVIS_FOCUSED`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L290) **call_expression** `m_ctrlAnswer.SetItemState( ++nItem, LVIS_SELECTED \| LVIS_FOCUSED, LVIS_SELECTED \| LVIS_FOCUSED )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L290) **update_expression** `++nItem`

### CPageAnswer::OnBnClickedButtonConditionEdit — [L294–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L294-L304)

`void CPageAnswer::OnBnClickedButtonConditionEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L296) **call_expression** `DataSave ()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L298) **call_expression** `m_DummyDialogueCase.GetCondition()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L298) **init_declarator** `* pConditon = m_DummyDialogueCase.GetCondition()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L299) **if_statement** `if ( !pConditon )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L299) **unary_expression** `!pConditon`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L300) **call_expression** `SNpcTalkCondition()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L300) **call_expression** `m_DummyDialogueCase.SetCondition ( SNpcTalkCondition() )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L302) **assignment_expression** `pConditon = m_DummyDialogueCase.GetCondition()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L302) **call_expression** `m_DummyDialogueCase.GetCondition()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L303) **call_expression** `m_pSheetTab->ActiveActionCondition ( PAGE_ANSWER, pConditon )`

### CPageAnswer::OnBnClickedButtonConditionDelete — [L306–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L306-L313)

`void CPageAnswer::OnBnClickedButtonConditionDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L308) **binary_expression** `MB_YESNO \| MB_ICONASTERISK`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L308) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L308) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L308) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO \| MB_ICONASTERISK ) == IDYES )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L310) **call_expression** `m_DummyDialogueCase.ResetCondition()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L311) **call_expression** `DataShow ()`

### CPageAnswer::OnNMDblclkListAnswers — [L315–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L315-L327)

`void CPageAnswer::OnNMDblclkListAnswers(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L317) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L317) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L319) **assignment_expression** `*pResult = 0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L321) **binary_expression** `pNMItemActivate->iItem == -1`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L321) **if_statement** `if ( pNMItemActivate->iItem == -1 )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L322) **return_statement** `return ;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L324) **call_expression** `m_ctrlAnswer.GetItemData ( pNMItemActivate->iItem )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L324) **cast_expression** `(DWORD) m_ctrlAnswer.GetItemData ( pNMItemActivate->iItem )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L324) **init_declarator** `NativeID = (DWORD) m_ctrlAnswer.GetItemData ( pNMItemActivate->iItem )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L326) **call_expression** `m_DummyTalkControl.GetTalk(NativeID)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L326) **call_expression** `m_pSheetTab->ActiveActionTalk ( PAGE_ANSWER, m_pSheetTab->GetDialogueSet(), &m_DummyTalkControl, TRUE, m_DummyTalkControl.GetTalk(NativeID) )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L326) **call_expression** `m_pSheetTab->GetDialogueSet()`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L16) **call_expression** `IMPLEMENT_DYNAMIC(CPageAnswer, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L40) **call_expression** `BEGIN_MESSAGE_MAP(CPageAnswer, CPropertyPage)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_OK, OnBnClickedButtonOk)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CANCEL, OnBnClickedButtonCancel)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANSWER_ADD, OnBnClickedButtonAnswerAdd)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANSWER_EDIT, OnBnClickedButtonAnswerEdit)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANSWER_COPY, OnBnClickedButtonAnswerCopy)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANSWER_DELETE, OnBnClickedButtonAnswerDelete)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANSWER_DELETEALL, OnBnClickedButtonAnswerDeleteall)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L48) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANSWER_UP, OnBnClickedButtonAnswerUp)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L49) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANSWER_DOWN, OnBnClickedButtonAnswerDown)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L50) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CONDITION_EDIT, OnBnClickedButtonConditionEdit)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CONDITION_DELETE, OnBnClickedButtonConditionDelete)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L52) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST_ANSWERS, OnNMDblclkListAnswers)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L53) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActiveActionCondition`](../../symbols/8e.md#sym-8e268d9225c4ced858dba7784fc4b30aed9252a6): [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L303)
- [`ActiveActionTalk`](../../symbols/e8.md#sym-e88a7458332c9e1a98cdcc47cdb51c962e5c86c8): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L198), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L211), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L326)
- [`AddTalk`](../../symbols/2f.md#sym-2fc286a92435a7e9d7c209135261fe2a276ec67e): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L227)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L40)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L60), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L63)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L25)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L36)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L111), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L197), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L203), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L296)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L106), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L229), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L247), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L256), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L272), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L289), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L311)
- [`DelTalk`](../../symbols/60.md#sym-60d3c08fda9653f46d8b1b26487ff421ad6aa275): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L246)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L133)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L35)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L53)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L242)
- [`GetBasicTalk`](../../symbols/e8.md#sym-e832f08863855a030c694d78dc1bd8619cb3617a): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L130)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L67)
- [`GetCondition`](../../symbols/32.md#sym-32c5e397867ebbebf188387188c3ce8cbc16390b): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L127), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L298), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L302)
- [`GetConditionText`](../../symbols/77.md#sym-779ddc1ed8130b38b3c3d32bf982f37a14f58445): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L128)
- [`GetDialogueSet`](../../symbols/a7.md#sym-a7806c95d51a33a7d3a353c0cfd7c03d67086edc): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L198), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L211), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L326)
- [`GetDlgText`](../../symbols/89.md#sym-899fc337503eda3c5cd4a91996c638b4c172f289): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L156), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L164), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L168)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L64)
- [`GetFirstSelectedItemPosition`](../../symbols/60.md#sym-6048a3e70019ebd063e32148b813151d1eb3a498): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L204), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L216), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L234), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L262), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L279)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L209), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L221), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L239), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L267), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L284), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L324)
- [`GetNextSelectedItem`](../../symbols/5e.md#sym-5e7f8028b0f07ebc6969ae8e5282c6d4fd246574): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L205), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L217), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L235), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L263), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L280)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L188)
- [`GetTalk`](../../symbols/4c.md#sym-4cbf0b979c671cc2d50a379e3e145a7557d9fc5b): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L148), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L211), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L223), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L240), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L326)
- [`GetTalkControl`](../../symbols/b3.md#sym-b350a7a8419160daba575db1fad8aa0e25ef0d63): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L101), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L103)
- [`GetTalkMap`](../../symbols/cd.md#sym-cd6668fde0062cce68d874f96c1e273054f22f2f): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L138), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L191)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L186)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L16)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L83)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L147)
- [`MakeTalkNID`](../../symbols/f9.md#sym-f9fa389487e079bd4dc7e668b476ef17b532bec4): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L226)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L244), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L253), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L308)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L51)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L52)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L59)
- [`RemoveTalk`](../../symbols/96.md#sym-9667d3167ad91ada287b115c3491dab74f6a1593): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L94), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L255)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L95)
- [`ResetCondition`](../../symbols/7b.md#sym-7b9afcc51991d95383b99207bb8cf15489b09a50): [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L310)
- [`ResetTalkControl`](../../symbols/9d.md#sym-9d67541ffe115a9d931ed21fea0b28134baa8dc4): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L189)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L30)
- [`SNpcTalkCondition`](../../symbols/01.md#sym-01d4f047b4a174637ee3e68a1c417b42e4338430): [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L300)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L115), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L121)
- [`SetBasicTalk`](../../symbols/bb.md#sym-bb55f39961379b9a9ee54848a0b56eb82d1e18c2): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L188)
- [`SetCondition`](../../symbols/3e.md#sym-3e86ea4d8745cf93f14e3807ac0328e4af9b4fdd): [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L300)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L64)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L178)
- [`SetItemState`](../../symbols/8e.md#sym-8e520b99341a3d3d343acbd73ca16945501e1c91): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L273), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L290)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L148), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L149), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L177)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L134), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L181)
- [`SetTalkControl`](../../symbols/6a.md#sym-6a7c41e9d7744bbc7b313ff65081ea48dd98b60c): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L192)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L130), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L131)
- [`ToDown`](../../symbols/22.md#sym-22be84797112b28bc83de1e3019b4909d75fb2bf): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L285)
- [`ToUp`](../../symbols/d7.md#sym-d7885bf72657a247a9d7bd6852da20c4a4ab6ec8): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L268)
- [`UpdateList`](../../symbols/06.md#sym-0673a8cdb91e4096768661cfaa22aaadcc7bf84e): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L116)
- [`_snprintf`](../../symbols/8d.md#sym-8ddb2b1dc01bf944dd74b31d99f38da69c8c1ea5): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L145), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L172)
- [`assert`](../../symbols/64.md#sym-64b5daad5073849378993ba34e058d7008293097): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L92)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L140)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L130), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L131), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L149), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L160), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L177)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L141)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L317)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L191)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L33) `void CPageAnswer::DoDataExchange(CDataExchange* pDX)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L90) `void CPageAnswer::SetDialogueCase ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogueCase* pDialogueCase )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAnswer.cpp#L315) `void CPageAnswer::OnNMDblclkListAnswers(NMHDR *pNMHDR, LRESULT *pResult)`
