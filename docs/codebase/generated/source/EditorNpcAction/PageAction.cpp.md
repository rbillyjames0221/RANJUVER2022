# RanSource/EditorNpcAction/PageAction.cpp

Source: [RanSource/EditorNpcAction/PageAction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp)

- Encoding: `utf-8-sig`; lines: 276
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L5) `EditorNpcAction.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L6) `PageAction.h` — relative-exact: [RanSource/EditorNpcAction/PageAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorNpcAction/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L10) `NpcTalkControl.h` — basename-candidate: [RanSource/Lib_Client/NpcTalk/NpcTalkControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkControl.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L12) `NpcTalk.h` — basename-candidate: [RanSource/Lib_Client/NpcTalk/NpcTalk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalk.h)

## Function list
- [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L17-L23) `CPageAction::CPageAction( LOGFONT logfont ) : CPropertyPage(CPageAction::IDD) , m_pFont ( NULL )` → [`CPageAction`](../../symbols/d0.md#sym-d060dedfe3e79d6a7bd40dc3bdb9d858f062fd51)
- [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L25-L28) `CPageAction::~CPageAction()` → [`~CPageAction`](../../symbols/3a.md#sym-3a93c84cf945d2c6325ae77339f27a05c75597d8)
- [L30–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L30-L35) `void CPageAction::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L53–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L53-L100) `BOOL CPageAction::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L102–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L102-L134) `void CPageAction::OnBnClickedButtonOk()` → [`OnBnClickedButtonOk`](../../symbols/4f.md#sym-4f134e0f9a755aa3d2608415dbc714e0ff0479a9)
- [L136–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L136-L139) `void CPageAction::OnBnClickedButtonCancel()` → [`OnBnClickedButtonCancel`](../../symbols/11.md#sym-111529af2951b1b355646cbddb547c2d9374377d)
- [L141–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L141-L156) `void CPageAction::SetDialogue ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogue* pDialogue )` → [`SetDialogue`](../../symbols/ef.md#sym-ef1cf3a478d279134b1ccf218b8f62e0496da786)
- [L158–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L158-L165) `void CPageAction::OnLvnItemchangedListStatement(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnLvnItemchangedListStatement`](../../symbols/aa.md#sym-aa8eaf70a37af70113fd64204b235682f7468b4c)
- [L167–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L167-L173) `void CPageAction::OnBnClickedButtonDataNew()` → [`OnBnClickedButtonDataNew`](../../symbols/da.md#sym-da082302e3fbc49b1e90693125f57ca7776498b8)
- [L175–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L175-L188) `void CPageAction::OnBnClickedButtonDataEdit()` → [`OnBnClickedButtonDataEdit`](../../symbols/d0.md#sym-d0d6ecc00b452d929d0f18b34a0137928b7b7028)
- [L190–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L190-L209) `void CPageAction::OnBnClickedButtonDataCopy()` → [`OnBnClickedButtonDataCopy`](../../symbols/c4.md#sym-c45a72d21347982bb8d98642bd05e51b06e8f2fd)
- [L211–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L211-L228) `void CPageAction::OnBnClickedButtonDataDelete()` → [`OnBnClickedButtonDataDelete`](../../symbols/52.md#sym-528ada0be907f89cafe3aa5e2871490e28be5111)
- [L230–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L230-L244) `void CPageAction::OnBnClickedButtonDataUp()` → [`OnBnClickedButtonDataUp`](../../symbols/7b.md#sym-7bfbe4273975dae21b60c11416f1c625d72cbe70)
- [L246–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L246-L260) `void CPageAction::OnBnClickedButtonDataDown()` → [`OnBnClickedButtonDataDown`](../../symbols/80.md#sym-80cc513fd9aa0077eb1c53369994c66894944e1a)
- [L262–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L262-L276) `void CPageAction::OnNMDblclkListStatement(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListStatement`](../../symbols/eb.md#sym-ebedc2574ecfb9fd7ac688eb51054ee5caa8d1cf)

### CPageAction::CPageAction — [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L17-L23)

`CPageAction::CPageAction( LOGFONT logfont ) : CPropertyPage(CPageAction::IDD) , m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L21) **assignment_expression** `m_pFont = new CFont()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L21) **new_expression** `new CFont()`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L22) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageAction::~CPageAction — [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L25-L28)

`CPageAction::~CPageAction()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L27) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageAction::DoDataExchange — [L30–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L30-L35)

`void CPageAction::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L32) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L33) **call_expression** `DDX_Control(pDX, IDC_LIST_STATEMENT, m_listctrlCase)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L34) **call_expression** `DDX_Control(pDX, IDC_LIST_ANSWER, m_listctrlAnswer)`

### CPageAction::OnInitDialog — [L53–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L53-L100)

`BOOL CPageAction::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L55) **call_expression** `CPropertyPage::OnInitDialog()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L56) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L57) **assignment_expression** `m_bDlgInit = TRUE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L63) **binary_expression** `m_listctrlCase.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L63) **binary_expression** `m_listctrlCase.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L63) **call_expression** `m_listctrlCase.GetExtendedStyle()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L63) **call_expression** `m_listctrlCase.SetExtendedStyle ( m_listctrlCase.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L64) **call_expression** `m_listctrlCase.GetClientRect ( &rectCtrl )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L65) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L65) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L67) **init_declarator** `nColumnCount = 4`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L68) **init_declarator** `* szColumnName1[nColumnCount] = { "<string>", "<string>", "<string>", "<string>" }`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L69) **init_declarator** `nColumnWidthPercent1[nColumnCount] = { 5, 60, 25, 10 }`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L71) **binary_expression** `i < nColumnCount`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L71) **for_statement** `for ( int i = 0; i < nColumnCount; i++ )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L71) **init_declarator** `i = 0`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L71) **update_expression** `i++`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L73) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L73) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L73) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L73) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L74) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L75) **assignment_expression** `lvColumn.pszText = szColumnName1[i]`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L76) **assignment_expression** `lvColumn.iSubItem = i`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L77) **assignment_expression** `lvColumn.cx = ( lnWidth*nColumnWidthPercent1[i] ) / 100`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L77) **binary_expression** `( lnWidth*nColumnWidthPercent1[i] ) / 100`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L77) **binary_expression** `lnWidth*nColumnWidthPercent1[i]`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L78) **call_expression** `m_listctrlCase.InsertColumn (i, &lvColumn )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L81) **init_declarator** `* szColumnName2[nColumnCount] = { "<string>", "<string>", "<string>", "<string>" }`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L82) **init_declarator** `nColumnWidthPercent2[nColumnCount] = { 5, 45, 15, 35 }`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L84) **binary_expression** `m_listctrlAnswer.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L84) **binary_expression** `m_listctrlAnswer.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L84) **call_expression** `m_listctrlAnswer.GetExtendedStyle()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L84) **call_expression** `m_listctrlAnswer.SetExtendedStyle ( m_listctrlAnswer.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L85) **call_expression** `m_listctrlAnswer.GetClientRect ( &rectCtrl )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L86) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L86) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L88) **binary_expression** `i < nColumnCount`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L88) **for_statement** `for ( int i = 0; i < nColumnCount; i++ )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L88) **init_declarator** `i = 0`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L88) **update_expression** `i++`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L90) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L90) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L90) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L90) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L91) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L92) **assignment_expression** `lvColumn.pszText = szColumnName2[i]`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L93) **assignment_expression** `lvColumn.iSubItem = i`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L94) **assignment_expression** `lvColumn.cx = ( lnWidth*nColumnWidthPercent2[i] ) / 100`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L94) **binary_expression** `( lnWidth*nColumnWidthPercent2[i] ) / 100`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L94) **binary_expression** `lnWidth*nColumnWidthPercent2[i]`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L95) **call_expression** `m_listctrlAnswer.InsertColumn (i, &lvColumn )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L99) **return_statement** `return TRUE;`

### CPageAction::OnBnClickedButtonOk — [L102–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L102-L134)

`void CPageAction::OnBnClickedButtonOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L104) **call_expression** `GetWin_Num_int( this, IDC_EDIT_STATEMENT_ID )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L104) **init_declarator** `NativeID = GetWin_Num_int( this, IDC_EDIT_STATEMENT_ID )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L105) **call_expression** `m_DummyDialogue.SetDlgNID ( NativeID )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L107) **if_statement** `if ( m_pDialogue )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L109) **assignment_expression** `*m_pDialogue = m_DummyDialogue`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L113) **call_expression** `m_DummyDialogue.FindNonCondition()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L113) **init_declarator** `dwIndex = m_DummyDialogue.FindNonCondition()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L114) **assignment_expression** `dwIndex = 0`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L114) **binary_expression** `dwIndex==UINT_MAX`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L114) **if_statement** `if ( dwIndex==UINT_MAX )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L115) **call_expression** `m_DummyDialogue.GetDlgCase(dwIndex)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L115) **if_statement** `if ( !m_DummyDialogue.GetDlgCase(dwIndex) )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L115) **unary_expression** `!m_DummyDialogue.GetDlgCase(dwIndex)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L117) **call_expression** `m_pSheetTab->ActiveActionTable ()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L118) **return_statement** `return;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L121) **init_declarator** `* pNewDialogue = new CNpcDialogue`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L121) **new_expression** `new CNpcDialogue`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L122) **assignment_expression** `*pNewDialogue = m_DummyDialogue`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L124) **call_expression** `m_pSheetTab->GetDialogueSet ()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L124) **init_declarator** `* pDialogueSet = m_pSheetTab->GetDialogueSet ()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L125) **call_expression** `pDialogueSet->AddDialogue ( pNewDialogue )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L125) **if_statement** `if ( !pDialogueSet->AddDialogue ( pNewDialogue ) )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L125) **unary_expression** `!pDialogueSet->AddDialogue ( pNewDialogue )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L127) **call_expression** `MessageBox ( "<string>" )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L128) **call_expression** `SAFE_DELETE ( pNewDialogue )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L129) **return_statement** `return;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L133) **call_expression** `m_pSheetTab->ActiveActionTable ()`

### CPageAction::OnBnClickedButtonCancel — [L136–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L136-L139)

`void CPageAction::OnBnClickedButtonCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L138) **call_expression** `m_pSheetTab->ActiveActionTable ()`

### CPageAction::SetDialogue — [L141–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L141-L156)

`void CPageAction::SetDialogue ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogue* pDialogue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L143) **call_expression** `m_DummyDialogue.Reset ()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L145) **assignment_expression** `m_pNpcDialogueSet = pNpcDialogueSet`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L146) **assignment_expression** `m_pDialogue = pDialogue`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L147) **if_statement** `if ( m_pDialogue )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L149) **assignment_expression** `m_DummyDialogue = *m_pDialogue`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L153) **call_expression** `m_pSheetTab->GetDialogueSet()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L153) **call_expression** `m_pSheetTab->GetDialogueSet()->MakeDlgNID()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L153) **init_declarator** `NewNativeID = m_pSheetTab->GetDialogueSet()->MakeDlgNID()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L154) **call_expression** `m_DummyDialogue.SetDlgNID ( NewNativeID )`

### CPageAction::OnLvnItemchangedListStatement — [L158–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L158-L165)

`void CPageAction::OnLvnItemchangedListStatement(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L160) **call_expression** `reinterpret_cast<LPNMLISTVIEW>(pNMHDR)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L160) **init_declarator** `pNMLV = reinterpret_cast<LPNMLISTVIEW>(pNMHDR)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L162) **call_expression** `InformationPreview()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L164) **assignment_expression** `*pResult = 0`

### CPageAction::OnBnClickedButtonDataNew — [L167–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L167-L173)

`void CPageAction::OnBnClickedButtonDataNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L170) **call_expression** `m_DummyDialogue.AddCase ( sCase )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L170) **init_declarator** `dwSize = m_DummyDialogue.AddCase ( sCase )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L171) **binary_expression** `dwSize-1`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L171) **call_expression** `m_DummyDialogue.GetDlgCase ( dwSize-1 )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L171) **init_declarator** `* pCase = m_DummyDialogue.GetDlgCase ( dwSize-1 )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L172) **call_expression** `m_pSheetTab->ActiveActionAnswer ( m_pNpcDialogueSet, pCase )`

### CPageAction::OnBnClickedButtonDataEdit — [L175–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L175-L188)

`void CPageAction::OnBnClickedButtonDataEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L177) **call_expression** `m_listctrlCase.GetFirstSelectedItemPosition()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L177) **init_declarator** `pos = m_listctrlCase.GetFirstSelectedItemPosition()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L178) **binary_expression** `pos == NULL`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L178) **if_statement** `if (pos == NULL)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L180) **call_expression** `MessageBox ( "<string>", "<string>", MB_OK )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L181) **return_statement** `return;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L184) **call_expression** `m_listctrlCase.GetNextSelectedItem(pos)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L184) **init_declarator** `nItem = m_listctrlCase.GetNextSelectedItem(pos)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L185) **call_expression** `m_listctrlCase.GetItemData ( nItem )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L185) **cast_expression** `(DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L185) **init_declarator** `dwData = (DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L186) **call_expression** `m_DummyDialogue.GetDlgCase ( dwData )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L186) **init_declarator** `* pCase = m_DummyDialogue.GetDlgCase ( dwData )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L187) **call_expression** `m_pSheetTab->ActiveActionAnswer ( m_pNpcDialogueSet, pCase )`

### CPageAction::OnBnClickedButtonDataCopy — [L190–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L190-L209)

`void CPageAction::OnBnClickedButtonDataCopy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L192) **call_expression** `m_listctrlCase.GetFirstSelectedItemPosition()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L192) **init_declarator** `pos = m_listctrlCase.GetFirstSelectedItemPosition()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L193) **binary_expression** `pos == NULL`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L193) **if_statement** `if (pos == NULL)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L195) **call_expression** `MessageBox ( "<string>", "<string>", MB_OK )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L196) **return_statement** `return;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L199) **call_expression** `m_listctrlCase.GetNextSelectedItem(pos)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L199) **init_declarator** `nItem = m_listctrlCase.GetNextSelectedItem(pos)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L200) **call_expression** `m_listctrlCase.GetItemData ( nItem )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L200) **cast_expression** `(DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L200) **init_declarator** `dwData = (DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L202) **call_expression** `m_DummyDialogue.GetDlgCase ( dwData )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L202) **init_declarator** `* pCase = m_DummyDialogue.GetDlgCase ( dwData )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L205) **assignment_expression** `sCase = *pCase`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L206) **call_expression** `m_DummyDialogue.AddCase ( sCase )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L208) **call_expression** `UpdateList ()`

### CPageAction::OnBnClickedButtonDataDelete — [L211–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L211-L228)

`void CPageAction::OnBnClickedButtonDataDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L213) **call_expression** `m_listctrlCase.GetFirstSelectedItemPosition()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L213) **init_declarator** `pos = m_listctrlCase.GetFirstSelectedItemPosition()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L214) **binary_expression** `pos == NULL`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L214) **if_statement** `if (pos == NULL)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L216) **call_expression** `MessageBox ( "<string>", "<string>", MB_OK )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L217) **return_statement** `return;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L220) **binary_expression** `IDYES==MessageBox("<string>","<string>",MB_YESNO)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L220) **call_expression** `MessageBox("<string>","<string>",MB_YESNO)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L220) **if_statement** `if ( IDYES==MessageBox("<string>","<string>",MB_YESNO) )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L222) **call_expression** `m_listctrlCase.GetNextSelectedItem(pos)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L222) **init_declarator** `nItem = m_listctrlCase.GetNextSelectedItem(pos)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L223) **call_expression** `m_listctrlCase.GetItemData ( nItem )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L223) **cast_expression** `(DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L223) **init_declarator** `dwData = (DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L224) **call_expression** `m_DummyDialogue.DelCase ( dwData )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L226) **call_expression** `UpdateList ()`

### CPageAction::OnBnClickedButtonDataUp — [L230–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L230-L244)

`void CPageAction::OnBnClickedButtonDataUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L232) **call_expression** `m_listctrlCase.GetFirstSelectedItemPosition()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L232) **init_declarator** `pos = m_listctrlCase.GetFirstSelectedItemPosition()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L233) **binary_expression** `pos == NULL`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L233) **if_statement** `if (pos == NULL)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L233) **return_statement** `return;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L235) **call_expression** `m_listctrlCase.GetNextSelectedItem(pos)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L235) **init_declarator** `nItem = m_listctrlCase.GetNextSelectedItem(pos)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L236) **call_expression** `m_listctrlCase.GetItemData ( nItem )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L236) **cast_expression** `(DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L236) **init_declarator** `dwData = (DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L237) **call_expression** `m_DummyDialogue.ToUp ( dwData )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L237) **init_declarator** `dwNEW_ID = m_DummyDialogue.ToUp ( dwData )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L239) **binary_expression** `dwNEW_ID!=dwData`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L239) **if_statement** `if ( dwNEW_ID!=dwData )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L241) **call_expression** `UpdateList ()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L242) **binary_expression** `LVIS_SELECTED \| LVIS_FOCUSED`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L242) **call_expression** `m_listctrlCase.SetItemState( --nItem, LVIS_SELECTED \| LVIS_FOCUSED, LVIS_SELECTED \| LVIS_FOCUSED )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L242) **update_expression** `--nItem`

### CPageAction::OnBnClickedButtonDataDown — [L246–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L246-L260)

`void CPageAction::OnBnClickedButtonDataDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L248) **call_expression** `m_listctrlCase.GetFirstSelectedItemPosition()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L248) **init_declarator** `pos = m_listctrlCase.GetFirstSelectedItemPosition()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L249) **binary_expression** `pos == NULL`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L249) **if_statement** `if (pos == NULL)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L249) **return_statement** `return;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L251) **call_expression** `m_listctrlCase.GetNextSelectedItem(pos)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L251) **init_declarator** `nItem = m_listctrlCase.GetNextSelectedItem(pos)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L252) **call_expression** `m_listctrlCase.GetItemData ( nItem )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L252) **cast_expression** `(DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L252) **init_declarator** `dwData = (DWORD) m_listctrlCase.GetItemData ( nItem )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L253) **call_expression** `m_DummyDialogue.ToDown ( dwData )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L253) **init_declarator** `dwNEW_ID = m_DummyDialogue.ToDown ( dwData )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L255) **binary_expression** `dwNEW_ID!=dwData`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L255) **if_statement** `if ( dwNEW_ID!=dwData )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L257) **call_expression** `UpdateList ()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L258) **binary_expression** `LVIS_SELECTED \| LVIS_FOCUSED`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L258) **call_expression** `m_listctrlCase.SetItemState( ++nItem, LVIS_SELECTED \| LVIS_FOCUSED, LVIS_SELECTED \| LVIS_FOCUSED )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L258) **update_expression** `++nItem`

### CPageAction::OnNMDblclkListStatement — [L262–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L262-L276)

`void CPageAction::OnNMDblclkListStatement(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L264) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L264) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L266) **assignment_expression** `*pResult = 0`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L268) **cast_expression** `(NMITEMACTIVATE*) pNMHDR`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L268) **init_declarator** `* pNMIA = (NMITEMACTIVATE*) pNMHDR`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L270) **binary_expression** `pNMIA->iItem == -1`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L270) **if_statement** `if ( pNMIA->iItem == -1 )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L271) **return_statement** `return ;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L273) **call_expression** `m_listctrlCase.GetItemData ( pNMIA->iItem )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L273) **cast_expression** `(DWORD) m_listctrlCase.GetItemData ( pNMIA->iItem )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L273) **init_declarator** `dwData = (DWORD) m_listctrlCase.GetItemData ( pNMIA->iItem )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L274) **call_expression** `m_DummyDialogue.GetDlgCase ( dwData )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L274) **init_declarator** `* pCase = m_DummyDialogue.GetDlgCase ( dwData )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L275) **call_expression** `m_pSheetTab->ActiveActionAnswer ( m_pNpcDialogueSet, pCase )`

## Global, member initializer and inline expression evidence
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L15) **call_expression** `IMPLEMENT_DYNAMIC(CPageAction, CPropertyPage)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L38) **call_expression** `BEGIN_MESSAGE_MAP(CPageAction, CPropertyPage)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_OK, OnBnClickedButtonOk)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CANCEL, OnBnClickedButtonCancel)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L41) **call_expression** `ON_NOTIFY(LVN_ITEMCHANGED, IDC_LIST_STATEMENT, OnLvnItemchangedListStatement)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DATA_NEW, OnBnClickedButtonDataNew)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DATA_EDIT, OnBnClickedButtonDataEdit)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DATA_COPY, OnBnClickedButtonDataCopy)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DATA_DELETE, OnBnClickedButtonDataDelete)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DATA_UP, OnBnClickedButtonDataUp)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DATA_DOWN, OnBnClickedButtonDataDown)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L48) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST_STATEMENT, OnNMDblclkListStatement)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L49) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActiveActionAnswer`](../../symbols/1b.md#sym-1bcf08ac571677db35762231c180649ff7403e95): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L172), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L187), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L275)
- [`ActiveActionTable`](../../symbols/43.md#sym-43e1da8a17bbbc556c8e90244482d5d6cb04e4f4): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L117), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L133), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L138)
- [`AddCase`](../../symbols/71.md#sym-71686141de183c962859b72b90c11c49abf4748d): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L170), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L206)
- [`AddDialogue`](../../symbols/2f.md#sym-2fac0bbd937e6b86e2ceb9c0e69632df42009fbe): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L125)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L38)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L56)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L22)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L33), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L34)
- [`DelCase`](../../symbols/6d.md#sym-6d05f30085d1bd9787c0955cd94ccc49a4c38522): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L224)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L32)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L49)
- [`FindNonCondition`](../../symbols/99.md#sym-9944db58f9545b4e88dea682fdac78b51f23da3e): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L113)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L64), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L85)
- [`GetDialogueSet`](../../symbols/a7.md#sym-a7806c95d51a33a7d3a353c0cfd7c03d67086edc): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L124), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L153)
- [`GetDlgCase`](../../symbols/bb.md#sym-bb67944ece875a8683c04aecc2801685854e2cdd): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L115), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L171), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L186), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L202), [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L274)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L63), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L84)
- [`GetFirstSelectedItemPosition`](../../symbols/60.md#sym-6048a3e70019ebd063e32148b813151d1eb3a498): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L177), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L192), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L213), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L232), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L248)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L185), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L200), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L223), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L236), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L252), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L273)
- [`GetNextSelectedItem`](../../symbols/5e.md#sym-5e7f8028b0f07ebc6969ae8e5282c6d4fd246574): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L184), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L199), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L222), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L235), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L251)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L104)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L15)
- [`InformationPreview`](../../symbols/28.md#sym-28e384046cf9708a0d5deebe52d04f3f119a47d7): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L162)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L78), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L95)
- [`MakeDlgNID`](../../symbols/d3.md#sym-d389e967593d7a74664a04ecde32999a5e089047): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L153)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L127), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L180), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L195), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L216), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L220)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L40), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L47)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L41), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L48)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L55)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L143)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L27), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L128)
- [`SetDlgNID`](../../symbols/65.md#sym-6580e6a6dc7d4c32c239b26c9866f506cef1fca9): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L105), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L154)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L63), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L84)
- [`SetItemState`](../../symbols/8e.md#sym-8e520b99341a3d3d343acbd73ca16945501e1c91): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L242), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L258)
- [`ToDown`](../../symbols/22.md#sym-22be84797112b28bc83de1e3019b4909d75fb2bf): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L253)
- [`ToUp`](../../symbols/d7.md#sym-d7885bf72657a247a9d7bd6852da20c4a4ab6ec8): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L237)
- [`UpdateList`](../../symbols/06.md#sym-0673a8cdb91e4096768661cfaa22aaadcc7bf84e): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L208), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L226), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L241), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L257)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L160), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L264)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L30) `void CPageAction::DoDataExchange(CDataExchange* pDX)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L111) `else`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L141) `void CPageAction::SetDialogue ( CNpcDialogueSet *pNpcDialogueSet, CNpcDialogue* pDialogue )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L151) `else`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L158) `void CPageAction::OnLvnItemchangedListStatement(NMHDR *pNMHDR, LRESULT *pResult)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/PageAction.cpp#L262) `void CPageAction::OnNMDblclkListStatement(NMHDR *pNMHDR, LRESULT *pResult)`
