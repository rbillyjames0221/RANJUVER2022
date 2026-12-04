# RanSource/Lib_Helper/ToolBarEx.cpp

Source: [RanSource/Lib_Helper/ToolBarEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp)

- Encoding: `utf-8-sig`; lines: 161
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L2) `ToolBarEx.h` — relative-exact: [RanSource/Lib_Helper/ToolBarEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L6) `#endif`

## Function list
- [L16–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L16-L35) `BOOL CToolBarWithCombo::CreateComboBox(CComboBox& comboBox, UINT nIndex, UINT nID, int nWidth, int nDropHeight)` → [`CreateComboBox`](../../symbols/e7.md#sym-e7cc18dc386831c4d892a48de9c1cfb75332b4d2)
- [L37–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L37-L58) `BOOL CToolBarWithCombo::OnCommand(WPARAM wParam, LPARAM lParam)` → [`OnCommand`](../../symbols/3e.md#sym-3e49e316cc8e00d38be65add70efc8b9c31a3912)
- [L63–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L63-L69) `CSmartComboBox::CSmartComboBox()` → [`CSmartComboBox`](../../symbols/a0.md#sym-a06a62899b75be9f19cca1c98f26e51d3ff9eb75)
- [L75–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L75-L87) `int CSmartComboBox::OnCreate(LPCREATESTRUCT lpCreateStruct)` → [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2)
- [L89–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L89-L115) `BOOL CSmartComboBox::CreateFont(LONG lfHeight, LONG lfWeight, LPCTSTR lpszFaceName)` → [`CreateFont`](../../symbols/7f.md#sym-7f2c5ea0bb0f2d064d63030a2ba68b0868c8f158)
- [L117–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L117-L130) `int CSmartComboBox::AddString(LPCTSTR str)` → [`AddString`](../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23)
- [L132–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L132-L149) `int CSmartComboBox::InsertString(int index, LPCTSTR str)` → [`InsertString`](../../symbols/7a.md#sym-7a83b0c5ec172d6ae0564a98d92838300359872f)
- [L151–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L151-L154) `int CSmartComboBox::SetCurSel(int nSelect)` → [`SetCurSel`](../../symbols/e6.md#sym-e6e0dce8d67e674ebdec92eb17f2c56738706126)
- [L156–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L156-L159) `int CSmartComboBox::GetCurSel() const` → [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3)

### CToolBarWithCombo::CreateComboBox — [L16–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L16-L35)

`BOOL CToolBarWithCombo::CreateComboBox(CComboBox& comboBox, UINT nIndex, UINT nID, int nWidth, int nDropHeight)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L20) **call_expression** `SetButtonInfo(nIndex, nID, TBBS_SEPARATOR, nWidth)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L23) **call_expression** `GetItemRect(nIndex, &rect)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L24) **assignment_expression** `rect.top = 1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L25) **assignment_expression** `rect.bottom = rect.top + nDropHeight`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L25) **binary_expression** `rect.top + nDropHeight`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L26) **if_statement** `if (!comboBox.Create( CBS_DROPDOWNLIST\|WS_VISIBLE\|WS_TABSTOP\|WS_VSCROLL, rect, this, nID))`
- [L26–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L26-L28) **call_expression** `comboBox.Create( CBS_DROPDOWNLIST\|WS_VISIBLE\|WS_TABSTOP\|WS_VSCROLL, rect, this, nID)`
- [L26–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L26-L28) **unary_expression** `!comboBox.Create( CBS_DROPDOWNLIST\|WS_VISIBLE\|WS_TABSTOP\|WS_VSCROLL, rect, this, nID)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L27) **binary_expression** `CBS_DROPDOWNLIST\|WS_VISIBLE`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L27) **binary_expression** `CBS_DROPDOWNLIST\|WS_VISIBLE\|WS_TABSTOP`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L27) **binary_expression** `CBS_DROPDOWNLIST\|WS_VISIBLE\|WS_TABSTOP\|WS_VSCROLL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L30) **call_expression** `TRACE("<string>")`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L31) **return_statement** `return FALSE;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L34) **return_statement** `return TRUE;`

### CToolBarWithCombo::OnCommand — [L37–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L37-L58)

`BOOL CToolBarWithCombo::OnCommand(WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L39) **binary_expression** `lParam == 0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L39) **binary_expression** `wParam == IDOK`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L39) **binary_expression** `wParam == IDOK && lParam == 0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L39) **if_statement** `if( wParam == IDOK && lParam == 0 )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L43) **init_declarator** `* rgComboBox[] = {&m_comboMatrix, &m_comboBox2}`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L44) **binary_expression** `index < sizeof(rgComboBox) / sizeof(rgComboBox[0])`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L44) **binary_expression** `sizeof(rgComboBox) / sizeof(rgComboBox[0])`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L44) **for_statement** `for( int index = 0; index < sizeof(rgComboBox) / sizeof(rgComboBox[0]); ++index )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L44) **init_declarator** `index = 0`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L44) **sizeof_expression** `sizeof(rgComboBox)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L44) **sizeof_expression** `sizeof(rgComboBox[0])`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L44) **update_expression** `++index`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L46) **binary_expression** `rgComboBox[index]->GetEditSel() != 0`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L46) **call_expression** `rgComboBox[index]->GetEditSel()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L46) **if_statement** `if( rgComboBox[index]->GetEditSel() != 0 )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L48) **call_expression** `rgComboBox[index]->GetWindowText(strText)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L49) **binary_expression** `index+1`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L49) **call_expression** `_T("<string>")`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L49) **call_expression** `strCommand.Format(_T("<string>"), index+1, (LPCTSTR)strText)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L49) **cast_expression** `(LPCTSTR)strText`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L50) **call_expression** `AfxMessageBox(strCommand)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L51) **call_expression** `rgComboBox[index]->AddString(strText)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L52) **call_expression** `_T("<string>")`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L52) **call_expression** `rgComboBox[index]->SetWindowText(_T("<string>"))`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L57) **call_expression** `CToolBar::OnCommand(wParam, lParam)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L57) **return_statement** `return CToolBar::OnCommand(wParam, lParam);`

### CSmartComboBox::CSmartComboBox — [L63–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L63-L69)

`CSmartComboBox::CSmartComboBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L65) **assignment_expression** `m_lfHeight = -10`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L66) **assignment_expression** `m_lfWeight = FW_NORMAL`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L67) **assignment_expression** `m_strFaceName = _T("<string>")`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L67) **call_expression** `_T("<string>")`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L68) **assignment_expression** `m_nMaxStrings = 10`

### CSmartComboBox::OnCreate — [L75–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L75-L87)

`int CSmartComboBox::OnCreate(LPCREATESTRUCT lpCreateStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L77) **binary_expression** `CComboBox::OnCreate(lpCreateStruct) == -1`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L77) **call_expression** `CComboBox::OnCreate(lpCreateStruct)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L77) **if_statement** `if (CComboBox::OnCreate(lpCreateStruct) == -1)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L78) **return_statement** `return -1;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L80) **call_expression** `CreateFont(m_lfHeight, m_lfWeight, m_strFaceName)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L80) **if_statement** `if( !CreateFont(m_lfHeight, m_lfWeight, m_strFaceName) )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L80) **unary_expression** `!CreateFont(m_lfHeight, m_lfWeight, m_strFaceName)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L82) **call_expression** `TRACE0("<string>")`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L83) **return_statement** `return -1;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L86) **return_statement** `return 0;`

### CSmartComboBox::CreateFont — [L89–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L89-L115)

`BOOL CSmartComboBox::CreateFont(LONG lfHeight, LONG lfWeight, LPCTSTR lpszFaceName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L93) **call_expression** `memset(&logFont, 0, sizeof(logFont))`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L93) **sizeof_expression** `sizeof(logFont)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L95) **call_expression** `::GetSystemMetrics(SM_DBCSENABLED)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L95) **if_statement** `if (!::GetSystemMetrics(SM_DBCSENABLED))`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L95) **unary_expression** `!::GetSystemMetrics(SM_DBCSENABLED)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L98) **assignment_expression** `logFont.lfHeight = lfHeight`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L99) **assignment_expression** `logFont.lfWeight = lfWeight`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L100) **init_declarator** `strDefaultFont = lpszFaceName`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L101) **call_expression** `lstrcpy(logFont.lfFaceName, strDefaultFont)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L102) **call_expression** `m_font.CreateFontIndirect(&logFont)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L102) **if_statement** `if (!m_font.CreateFontIndirect(&logFont))`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L102) **unary_expression** `!m_font.CreateFontIndirect(&logFont)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L104) **call_expression** `TRACE("<string>")`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L105) **return_statement** `return FALSE;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L107) **call_expression** `SetFont(&m_font)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L111) **call_expression** `::GetStockObject(SYSTEM_FONT)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L111) **call_expression** `m_font.Attach(::GetStockObject(SYSTEM_FONT))`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L112) **call_expression** `SetFont(&m_font)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L114) **return_statement** `return TRUE;`

### CSmartComboBox::AddString — [L117–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L117-L130)

`int CSmartComboBox::AddString(LPCTSTR str)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L119) **binary_expression** `_tcslen(str) == 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L119) **call_expression** `_tcslen(str)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L119) **if_statement** `if( _tcslen(str) == 0 )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L120) **return_statement** `return -1;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L122) **call_expression** `FindStringExact(-1, str)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L122) **init_declarator** `oldIndex = FindStringExact(-1, str)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L123) **binary_expression** `oldIndex >= 0`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L123) **if_statement** `if( oldIndex >= 0 )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L124) **call_expression** `DeleteString(oldIndex)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L126) **binary_expression** `GetCount() == m_nMaxStrings`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L126) **call_expression** `GetCount()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L126) **if_statement** `if( GetCount() == m_nMaxStrings )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L127) **binary_expression** `m_nMaxStrings-1`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L127) **call_expression** `DeleteString(m_nMaxStrings-1)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L129) **call_expression** `CComboBox::InsertString(0, str)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L129) **return_statement** `return CComboBox::InsertString(0, str);`

### CSmartComboBox::InsertString — [L132–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L132-L149)

`int CSmartComboBox::InsertString(int index, LPCTSTR str)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L134) **binary_expression** `_tcslen(str) == 0`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L134) **call_expression** `_tcslen(str)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L134) **if_statement** `if( _tcslen(str) == 0 )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L135) **return_statement** `return -1;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L137) **call_expression** `FindStringExact(-1, str)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L137) **init_declarator** `oldIndex = FindStringExact(-1, str)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L138) **binary_expression** `oldIndex >= 0`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L138) **if_statement** `if( oldIndex >= 0 )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L140) **call_expression** `DeleteString(oldIndex)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L141) **binary_expression** `index >= oldIndex`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L141) **if_statement** `if( index >= oldIndex )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L142) **update_expression** `--index`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L145) **binary_expression** `GetCount() == m_nMaxStrings`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L145) **call_expression** `GetCount()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L145) **if_statement** `if( GetCount() == m_nMaxStrings )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L146) **binary_expression** `m_nMaxStrings-1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L146) **call_expression** `DeleteString(m_nMaxStrings-1)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L148) **call_expression** `CComboBox::InsertString(index, str)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L148) **return_statement** `return CComboBox::InsertString(index, str);`

### CSmartComboBox::SetCurSel — [L151–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L151-L154)

`int CSmartComboBox::SetCurSel(int nSelect)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L153) **call_expression** `CComboBox::SetCurSel(nSelect)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L153) **return_statement** `return CComboBox::SetCurSel(nSelect);`

### CSmartComboBox::GetCurSel — [L156–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L156-L159)

`int CSmartComboBox::GetCurSel() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L158) **call_expression** `CComboBox::GetCurSel()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L158) **return_statement** `return CComboBox::GetCurSel();`

## Global, member initializer and inline expression evidence
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L11) **call_expression** `BEGIN_MESSAGE_MAP(CToolBarWithCombo, CToolBar)`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L14) **call_expression** `END_MESSAGE_MAP()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L71) **call_expression** `BEGIN_MESSAGE_MAP(CSmartComboBox, CComboBox)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L72) **call_expression** `ON_WM_CREATE()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L73) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddString`](../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L51)
- [`AfxMessageBox`](../../symbols/d9.md#sym-d972b91c14e79e141ce8490c09cf38511864650b): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L50)
- [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L111)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L11), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L71)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L26)
- [`CreateFont`](../../symbols/7f.md#sym-7f2c5ea0bb0f2d064d63030a2ba68b0868c8f158): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L80)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L102)
- [`DeleteString`](../../symbols/67.md#sym-6708dace3e0bf8b60c0bcdb41bb499d1091b75a9): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L124), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L127), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L140), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L146)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L14), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L73)
- [`FindStringExact`](../../symbols/46.md#sym-469bbf585ca306282424af542e0a991a749154c1): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L122), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L137)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L49)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L126), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L145)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L158)
- [`GetEditSel`](../../symbols/97.md#sym-97a5686ffc4aa2b31240a1c0502cd2fbc646deaa): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L46)
- [`GetItemRect`](../../symbols/5c.md#sym-5c24de3c31b9d3d05b30084a3bfd03d9cef2bee6): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L23)
- [`GetStockObject`](../../symbols/82.md#sym-826793c766ee63651ba82b94b8692a3766901c2a): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L111)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L95)
- [`GetWindowText`](../../symbols/24.md#sym-24872ad7e1ab9db50d99287bd54f74da9ea3ec1b): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L48)
- [`InsertString`](../../symbols/7a.md#sym-7a83b0c5ec172d6ae0564a98d92838300359872f): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L129), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L148)
- [`ON_WM_CREATE`](../../symbols/13.md#sym-138a1299ee1f03dbc4cb0698068525df6e78f548): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L72)
- [`OnCommand`](../../symbols/3e.md#sym-3e49e316cc8e00d38be65add70efc8b9c31a3912): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L57)
- [`OnCreate`](../../symbols/ad.md#sym-ade6c2484f5a2eeeaea5406fc65de147dc40ebb2): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L77)
- [`SetButtonInfo`](../../symbols/8b.md#sym-8b2a15bb2ff6b6f2029298ddb387bd6469f3674f): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L20)
- [`SetCurSel`](../../symbols/e6.md#sym-e6e0dce8d67e674ebdec92eb17f2c56738706126): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L153)
- [`SetFont`](../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L107), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L112)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L52)
- [`TRACE`](../../symbols/dd.md#sym-ddf8a55c683ee58c6268b4264acb1d703195d588): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L30), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L104)
- [`TRACE0`](../../symbols/19.md#sym-19a5ae30757f96c766865b8c6576c69d1832412d): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L82)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L49), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L52), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L67)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L119), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L134)
- [`lstrcpy`](../../symbols/b8.md#sym-b8afaa105ed95b44ed379dccfdf5f0a886f76749): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L101)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L93)

## Lexical fallback (review macro or parser coverage)
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ToolBarEx.cpp#L109) `else`
