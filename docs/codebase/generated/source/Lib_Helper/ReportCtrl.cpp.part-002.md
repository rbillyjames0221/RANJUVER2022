# RanSource/Lib_Helper/ReportCtrl.cpp — part 2

[Back to file index](ReportCtrl.cpp.md)

- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L841) **if_statement** `if (pMsg->message == WM_KEYDOWN)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L843) **call_expression** `_IsEditVisible()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L843) **if_statement** `if (!_IsEditVisible())`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L843) **unary_expression** `!_IsEditVisible()`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L847) **binary_expression** `pMsg->wParam == VK_SPACE`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L847) **if_statement** `if (pMsg->wParam == VK_SPACE)`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L848) **return_statement** `return TRUE;`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L852) **init_declarator** `pt = m_ptEditting`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L853) **switch_statement** `switch (pMsg->wParam)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L855) **case_statement** `case VK_ESCAPE`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L856) **call_expression** `EndEdit(FALSE)`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L857) **return_statement** `return TRUE;`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L859) **case_statement** `case VK_RETURN`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L860) **call_expression** `EndEdit(TRUE)`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L861) **return_statement** `return TRUE;`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L863) **case_statement** `case VK_TAB`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L864) **binary_expression** `GetColumnCount() - 1`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L864) **binary_expression** `pt.y == GetColumnCount() - 1`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L864) **call_expression** `GetColumnCount()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L864) **if_statement** `if (pt.y == GetColumnCount() - 1)`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L865) **assignment_expression** `pt.y = 0`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L867) **update_expression** `pt.y++`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L868) **call_expression** `EndEdit(TRUE)`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L869) **call_expression** `StartEdit(pt.x, pt.y)`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L870) **return_statement** `return TRUE;`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L872) **case_statement** `case VK_UP`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L873) **binary_expression** `pt.x > 0`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L873) **if_statement** `if (pt.x > 0)`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L875) **update_expression** `pt.x--`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L876) **call_expression** `EndEdit(TRUE)`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L877) **call_expression** `StartEdit(pt.x, pt.y)`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L878) **call_expression** `EnsureVisible(pt.x, FALSE)`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L879) **return_statement** `return TRUE;`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L881) **break_statement** `break;`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L883) **case_statement** `case VK_DOWN`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L884) **binary_expression** `CListCtrl::GetItemCount() - 1`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L884) **binary_expression** `pt.x < CListCtrl::GetItemCount() - 1`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L884) **call_expression** `CListCtrl::GetItemCount()`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L884) **if_statement** `if (pt.x < CListCtrl::GetItemCount() - 1)`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L886) **update_expression** `pt.x++`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L887) **call_expression** `EndEdit(TRUE)`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L888) **call_expression** `StartEdit(pt.x, pt.y)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L889) **call_expression** `EnsureVisible(pt.x, FALSE)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L890) **return_statement** `return TRUE;`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L892) **break_statement** `break;`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L894) **case_statement** `default`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L895) **break_statement** `break;`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L900) **call_expression** `CListCtrl::PreTranslateMessage(pMsg)`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L900) **return_statement** `return CListCtrl::PreTranslateMessage(pMsg);`


### CReportCtrl::GetEditControl — [L903–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L903-L906)

`CEdit* CReportCtrl::GetEditControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L905) **return_statement** `return m_pWndEdit;`


### CReportCtrl::Create — [L908–923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L908-L923)

`BOOL CReportCtrl::Create(CWnd* pParentWnd, UINT nID, LPCRECT lpRect, DWORD dwStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L911) **binary_expression** `pParentWnd != NULL`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L911) **call_expression** `ASSERT(pParentWnd != NULL)`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L913) **assignment_expression** `dwStyle &= ~MUST_NOT_STYLE`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L913) **unary_expression** `~MUST_NOT_STYLE`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L914) **assignment_expression** `dwStyle \|= MUST_STYLE`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L917) **binary_expression** `lpRect == NULL`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L917) **if_statement** `if (lpRect == NULL)`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L918) **call_expression** `pParentWnd->GetClientRect(&rect)`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L920) **assignment_expression** `rect = *lpRect`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L922) **call_expression** `CListCtrl::Create(dwStyle, rect, pParentWnd, nID)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L922) **return_statement** `return CListCtrl::Create(dwStyle, rect, pParentWnd, nID);`


### CReportCtrl::PreSubclassWindow — [L925–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L925-L935)

`void CReportCtrl::PreSubclassWindow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L928) **call_expression** `::GetWindowLong(GetSafeHwnd(), GWL_STYLE)`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L928) **call_expression** `GetSafeHwnd()`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L928) **init_declarator** `lStyle = ::GetWindowLong(GetSafeHwnd(), GWL_STYLE)`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L929) **assignment_expression** `lStyle &= ~MUST_NOT_STYLE`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L929) **unary_expression** `~MUST_NOT_STYLE`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L930) **assignment_expression** `lStyle \|= MUST_STYLE`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L931) **call_expression** `::SetWindowLong(GetSafeHwnd(), GWL_STYLE, lStyle)`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L931) **call_expression** `GetSafeHwnd()`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L932) **call_expression** `SetExtendedStyle(0)`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L933) **binary_expression** `GetHeaderCtrl() != NULL`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L933) **call_expression** `ASSERT(GetHeaderCtrl() != NULL)`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L933) **call_expression** `GetHeaderCtrl()`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L934) **call_expression** `CListCtrl::PreSubclassWindow()`


### CReportCtrl::IsSortable — [L937–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L937-L944)

`BOOL CReportCtrl::IsSortable() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L939) **call_expression** `HasColumnHeader()`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L939) **if_statement** `if (!HasColumnHeader())`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L939) **unary_expression** `!HasColumnHeader()`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L940) **return_statement** `return FALSE;`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L942) **call_expression** `::GetWindowLong(GetHeaderCtrl()->GetSafeHwnd(), GWL_STYLE)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L942) **call_expression** `GetHeaderCtrl()`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L942) **call_expression** `GetHeaderCtrl()->GetSafeHwnd()`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L942) **init_declarator** `lStyle = ::GetWindowLong(GetHeaderCtrl()->GetSafeHwnd(), GWL_STYLE)`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L943) **binary_expression** `(lStyle & HDS_BUTTONS) != 0`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L943) **binary_expression** `lStyle & HDS_BUTTONS`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L943) **return_statement** `return (lStyle & HDS_BUTTONS) != 0;`


### CReportCtrl::HasColumnHeader — [L946–949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L946-L949)

`BOOL CReportCtrl::HasColumnHeader() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L948) **binary_expression** `(GetStyle() & LVS_NOCOLUMNHEADER) == 0`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L948) **binary_expression** `GetStyle() & LVS_NOCOLUMNHEADER`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L948) **call_expression** `GetStyle()`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L948) **return_statement** `return (GetStyle() & LVS_NOCOLUMNHEADER) == 0;`


### CReportCtrl::ResizeToFitParent — [L951–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L951-L960)

`void CReportCtrl::ResizeToFitParent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L954) **binary_expression** `GetSafeHwnd() != NULL`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L954) **call_expression** `GetSafeHwnd()`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L954) **if_statement** `if (GetSafeHwnd() != NULL)`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L957) **call_expression** `GetParent()`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L957) **call_expression** `GetParent()->GetClientRect(&rect)`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L958) **call_expression** `MoveWindow(&rect)`


### CReportCtrl::ModifyStyleEx — [L962–969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L962-L969)

`BOOL CReportCtrl::ModifyStyleEx(DWORD dwRemove, DWORD dwAdd, UINT nFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L964) **assignment_expression** `dwRemove &= ~MUST_EX_STYLE`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L964) **unary_expression** `~MUST_EX_STYLE`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L965) **assignment_expression** `dwRemove \|= MUST_NOT_EX_STYLE`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L966) **assignment_expression** `dwAdd &= ~MUST_NOT_EX_STYLE`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L966) **unary_expression** `~MUST_NOT_EX_STYLE`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L967) **assignment_expression** `dwAdd \|= MUST_EX_STYLE`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L968) **call_expression** `CListCtrl::ModifyStyleEx(dwRemove, dwAdd, nFlags)`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L968) **return_statement** `return CListCtrl::ModifyStyleEx(dwRemove, dwAdd, nFlags);`


### CReportCtrl::ModifyStyle — [L971–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L971-L978)

`BOOL CReportCtrl::ModifyStyle(DWORD dwRemove, DWORD dwAdd, UINT nFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L973) **assignment_expression** `dwRemove &= ~MUST_STYLE`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L973) **unary_expression** `~MUST_STYLE`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L974) **assignment_expression** `dwRemove \|= MUST_NOT_STYLE`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L975) **assignment_expression** `dwAdd &= ~MUST_NOT_STYLE`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L975) **unary_expression** `~MUST_NOT_STYLE`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L976) **assignment_expression** `dwAdd \|= MUST_STYLE`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L977) **call_expression** `CListCtrl::ModifyStyle(dwRemove, dwAdd, nFlags)`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L977) **return_statement** `return CListCtrl::ModifyStyle(dwRemove, dwAdd, nFlags);`


### CReportCtrl::_MouseClkMonitor — [L980–1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L980-L1024)

`void CReportCtrl::_MouseClkMonitor(UINT nMsg, UINT nFlags, CPoint point, BOOL bTriggerEdit)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L983) **assignment_expression** `hti.pt = point`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L984) **call_expression** `SubItemHitTest(&hti)`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L984) **init_declarator** `IDX = SubItemHitTest(&hti)`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L985) **binary_expression** `CListCtrl::GetCheck(IDX) > 0`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L985) **call_expression** `CListCtrl::GetCheck(IDX)`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L985) **init_declarator** `BEFORE = CListCtrl::GetCheck(IDX) > 0`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L986) **call_expression** `_IsEditVisible()`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L986) **init_declarator** `WAS_EDIT = _IsEditVisible()`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L987) **call_expression** `EndEdit(TRUE)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L988) **binary_expression** `RC_ITEM_FOCUSED \| RC_ITEM_SELECTED`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L988) **call_expression** `ExamItemStates(IDX, RC_ITEM_FOCUSED \| RC_ITEM_SELECTED)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L988) **conditional_expression** `bTriggerEdit ? ExamItemStates(IDX, RC_ITEM_FOCUSED \| RC_ITEM_SELECTED) : FALSE`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L988) **init_declarator** `WASACTIVE = bTriggerEdit ? ExamItemStates(IDX, RC_ITEM_FOCUSED \| RC_ITEM_SELECTED) : FALSE`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L990) **switch_statement** `switch (nMsg)`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L992) **case_statement** `case WM_LBUTTONDOWN`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L993) **call_expression** `CListCtrl::OnLButtonDown(nFlags, point)`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L994) **break_statement** `break;`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L996) **case_statement** `case WM_LBUTTONDBLCLK`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L997) **call_expression** `CListCtrl::OnLButtonDblClk(nFlags, point)`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L998) **break_statement** `break;`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1000) **case_statement** `case WM_MBUTTONDOWN`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1001) **call_expression** `CListCtrl::OnMButtonDown(nFlags, point)`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1002) **break_statement** `break;`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1004) **case_statement** `case WM_MBUTTONDBLCLK`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1005) **call_expression** `CListCtrl::OnMButtonDblClk(nFlags, point)`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1006) **break_statement** `break;`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1008) **case_statement** `case WM_RBUTTONDOWN`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1009) **call_expression** `CListCtrl::OnRButtonDown(nFlags, point)`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1010) **break_statement** `break;`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1012) **case_statement** `case WM_RBUTTONDBLCLK`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1013) **call_expression** `CListCtrl::OnRButtonDblClk(nFlags, point)`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1014) **break_statement** `break;`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1016) **case_statement** `default`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1017) **break_statement** `break;`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1020) **binary_expression** `CListCtrl::GetCheck(IDX) > 0`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1020) **call_expression** `CListCtrl::GetCheck(IDX)`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1020) **call_expression** `_ItemCheckMonitor(IDX, BEFORE, CListCtrl::GetCheck(IDX) > 0, nMsg)`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1020) **init_declarator** `STATSCHANGED = _ItemCheckMonitor(IDX, BEFORE, CListCtrl::GetCheck(IDX) > 0, nMsg)`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1022) **binary_expression** `bTriggerEdit && m_bAllowEdit`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1022) **binary_expression** `bTriggerEdit && m_bAllowEdit && !STATSCHANGED`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1022) **binary_expression** `bTriggerEdit && m_bAllowEdit && !STATSCHANGED && !WAS_EDIT`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1022) **binary_expression** `bTriggerEdit && m_bAllowEdit && !STATSCHANGED && !WAS_EDIT && WASACTIVE`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1022) **if_statement** `if (bTriggerEdit && m_bAllowEdit && !STATSCHANGED && !WAS_EDIT && WASACTIVE)`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1022) **unary_expression** `!STATSCHANGED`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1022) **unary_expression** `!WAS_EDIT`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1023) **call_expression** `StartEdit(IDX, hti.iSubItem)`


### CReportCtrl::SetItemImage — [L1026–1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1026-L1029)

`BOOL CReportCtrl::SetItemImage(int nItem, int nSubItem, int nImageIndex)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1028) **call_expression** `CListCtrl::SetItem(nItem, nSubItem, LVIF_IMAGE, NULL, nImageIndex, 0, 0, 0)`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1028) **return_statement** `return CListCtrl::SetItem(nItem, nSubItem, LVIF_IMAGE, NULL, nImageIndex, 0, 0, 0);`


### CReportCtrl::GetItemImage — [L1031–1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1031-L1038)

`int CReportCtrl::GetItemImage(int nItem, int nSubItem) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1034) **assignment_expression** `lvi.iItem = nItem`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1035) **assignment_expression** `lvi.iSubItem = nSubItem`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1036) **assignment_expression** `lvi.mask = LVIF_IMAGE`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1037) **call_expression** `CListCtrl::GetItem(&lvi)`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1037) **conditional_expression** `CListCtrl::GetItem(&lvi) ? lvi.iImage : -1`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1037) **return_statement** `return CListCtrl::GetItem(&lvi) ? lvi.iImage : -1;`


### CReportCtrl::SetImageList — [L1040–1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1040-L1043)

`CImageList* CReportCtrl::SetImageList(CImageList *pImageList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1042) **call_expression** `CListCtrl::SetImageList(pImageList, LVSIL_SMALL)`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1042) **return_statement** `return CListCtrl::SetImageList(pImageList, LVSIL_SMALL);`


### CReportCtrl::GetImageList — [L1045–1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1045-L1048)

`CImageList* CReportCtrl::GetImageList() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1047) **call_expression** `CListCtrl::GetImageList(LVSIL_SMALL)`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1047) **return_statement** `return CListCtrl::GetImageList(LVSIL_SMALL);`


### CReportCtrl::SetImageList — [L1050–1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1050-L1055)

`CImageList* CReportCtrl::SetImageList(UINT nBitmapID, COLORREF crMask)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1052) **call_expression** `m_imgList.DeleteImageList()`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1053) **call_expression** `m_imgList.Create(nBitmapID, 16, 4, crMask)`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1054) **call_expression** `CListCtrl::SetImageList(&m_imgList, LVSIL_SMALL)`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1054) **return_statement** `return CListCtrl::SetImageList(&m_imgList, LVSIL_SMALL);`


### CReportCtrl::StartEdit — [L1057–1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1057-L1114)

`BOOL CReportCtrl::StartEdit(int nItem, int nSubItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **binary_expression** `!m_bAllowEdit \|\| !_IsValidIndex(nItem)`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **binary_expression** `!m_bAllowEdit \|\| !_IsValidIndex(nItem) \|\| nSubItem < 0`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **binary_expression** `!m_bAllowEdit \|\| !_IsValidIndex(nItem) \|\| nSubItem < 0 \|\| nSubItem >= GetColumnCount()`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **binary_expression** `nSubItem < 0`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **binary_expression** `nSubItem >= GetColumnCount()`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **call_expression** `GetColumnCount()`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **call_expression** `_IsValidIndex(nItem)`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **if_statement** `if (!m_bAllowEdit \|\| !_IsValidIndex(nItem) \|\| nSubItem < 0 \|\| nSubItem >= GetColumnCount())`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **unary_expression** `!_IsValidIndex(nItem)`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1060) **unary_expression** `!m_bAllowEdit`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1061) **return_statement** `return FALSE;`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1063) **binary_expression** `m_ptEditting.x == nItem`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1063) **binary_expression** `m_ptEditting.x == nItem && m_ptEditting.y == nSubItem`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1063) **binary_expression** `m_ptEditting.y == nSubItem`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1063) **if_statement** `if (m_ptEditting.x == nItem && m_ptEditting.y == nSubItem)`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1064) **return_statement** `return TRUE;`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1066) **call_expression** `EndEdit(TRUE)`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1067) **assignment_expression** `m_ptEditting.x = nItem`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1068) **assignment_expression** `m_ptEditting.y = nSubItem`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1069) **call_expression** `SetAllItemStates(RC_ITEM_SELECTED, RC_ITEM_UNSELECTED)`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1070) **binary_expression** `RC_ITEM_SELECTED \| RC_ITEM_FOCUSED`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1070) **call_expression** `SetItemStates(m_ptEditting.x, RC_ITEM_SELECTED \| RC_ITEM_FOCUSED)`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1073) **call_expression** `_GetHeaderTextFormat(nSubItem)`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1073) **init_declarator** `FMT = _GetHeaderTextFormat(nSubItem)`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1074) **binary_expression** `FMT != m_dwPrevEditFmt`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1074) **if_statement** `if (FMT != m_dwPrevEditFmt)`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1076) **assignment_expression** `m_dwPrevEditFmt = FMT`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1083) **binary_expression** `m_pWndEdit->GetSafeHwnd() != NULL`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1083) **call_expression** `m_pWndEdit->GetSafeHwnd()`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1083) **if_statement** `if (m_pWndEdit->GetSafeHwnd() != NULL)`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1084) **call_expression** `m_pWndEdit->DestroyWindow()`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **call_expression** `CRect(0, 0, 1, 1)`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **call_expression** `m_pWndEdit->Create(ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT, CRect(0, 0, 1, 1), this, 0)`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **if_statement** `if (!m_pWndEdit->Create(ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT, CRect(0, 0, 1, 1), this, 0))`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1086) **unary_expression** `!m_pWndEdit->Create(ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT, CRect(0, 0, 1, 1), this, 0)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1087) **return_statement** `return FALSE;`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1091) **binary_expression** `m_pWndEdit->GetSafeHwnd() == NULL`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1091) **call_expression** `m_pWndEdit->GetSafeHwnd()`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1091) **if_statement** `if (m_pWndEdit->GetSafeHwnd() == NULL && !m_pWndEdit->Create(ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT, CRect(0, 0, 1, 1), this, 0))`
- [L1091–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1091-L1092) **binary_expression** `m_pWndEdit->GetSafeHwnd() == NULL && !m_pWndEdit->Create(ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT, CRect(0, 0, 1, 1), this, 0)`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1092) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1092) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1092) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1092) **binary_expression** `ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1092) **call_expression** `CRect(0, 0, 1, 1)`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1092) **call_expression** `m_pWndEdit->Create(ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT, CRect(0, 0, 1, 1), this, 0)`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1092) **unary_expression** `!m_pWndEdit->Create(ES_AUTOHSCROLL \| ES_NOHIDESEL \| WS_CHILD \| WS_BORDER \| FMT, CRect(0, 0, 1, 1), this, 0)`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1094) **return_statement** `return FALSE;`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1098) **call_expression** `GetFont()`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1098) **call_expression** `m_pWndEdit->SetFont(GetFont())`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1101) **call_expression** `GetSafeHwnd()`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1101) **call_expression** `ListView_GetSubItemRect(GetSafeHwnd(), m_ptEditting.x, m_ptEditting.y, LVIR_LABEL, &rcEdit)`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **binary_expression** `GetImageList() != NULL`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **binary_expression** `GetItemImage(m_ptEditting.x, m_ptEditting.y) >= 0`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **binary_expression** `m_ptEditting.y > 0`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **binary_expression** `m_ptEditting.y > 0 && GetImageList() != NULL`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **binary_expression** `m_ptEditting.y > 0 && GetImageList() != NULL && GetItemImage(m_ptEditting.x, m_ptEditting.y) >= 0`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **call_expression** `GetImageList()`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **call_expression** `GetItemImage(m_ptEditting.x, m_ptEditting.y)`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1102) **if_statement** `if (m_ptEditting.y > 0 && GetImageList() != NULL && GetItemImage(m_ptEditting.x, m_ptEditting.y) >= 0)`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1103) **call_expression** `rcEdit.DeflateRect(16, 0, 0, 0)`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1108) **call_expression** `m_pWndEdit->MoveWindow(&rcEdit)`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1109) **call_expression** `GetItemText(m_ptEditting.x, m_ptEditting.y)`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1109) **call_expression** `m_pWndEdit->SetWindowText(GetItemText(m_ptEditting.x, m_ptEditting.y))`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1110) **call_expression** `m_pWndEdit->ShowWindow(SW_SHOW)`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1111) **call_expression** `m_pWndEdit->SetSel(0, -1)`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1112) **call_expression** `m_pWndEdit->SetFocus()`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1113) **return_statement** `return TRUE;`


### CReportCtrl::EndEdit — [L1116–1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1116-L1135)

`BOOL CReportCtrl::EndEdit(BOOL bCommit)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1118) **call_expression** `_IsEditVisible()`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1118) **if_statement** `if (!_IsEditVisible())`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1118) **unary_expression** `!_IsEditVisible()`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1119) **return_statement** `return FALSE;`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1122) **call_expression** `m_pWndEdit->GetWindowText(str)`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1123) **binary_expression** `bCommit && str.Compare(GetItemText(m_ptEditting.x, m_ptEditting.y)) != 0`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1123) **binary_expression** `str.Compare(GetItemText(m_ptEditting.x, m_ptEditting.y)) != 0`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1123) **call_expression** `GetItemText(m_ptEditting.x, m_ptEditting.y)`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1123) **call_expression** `str.Compare(GetItemText(m_ptEditting.x, m_ptEditting.y))`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1123) **init_declarator** `bChanged = bCommit && str.Compare(GetItemText(m_ptEditting.x, m_ptEditting.y)) != 0`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1124) **if_statement** `if (bChanged)`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1127) **call_expression** `CListCtrl::SetItemText(m_ptEditting.x, m_ptEditting.y, str)`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1128) **call_expression** `_UnsetSortedColumn()`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1129) **call_expression** `GetParent()`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1129) **call_expression** `GetParent()->SendMessage(WM_EDIT_COMMITTED, (WPARAM)m_ptEditting.x, (LPARAM)m_ptEditting.y)`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1129) **cast_expression** `(LPARAM)m_ptEditting.y`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1129) **cast_expression** `(WPARAM)m_ptEditting.x`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1131) **call_expression** `m_pWndEdit->ShowWindow(SW_HIDE)`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1132) **assignment_expression** `m_ptEditting.x = -1`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1133) **assignment_expression** `m_ptEditting.y = -1`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1134) **return_statement** `return bChanged;`


### CReportCtrl::SetHeaderImage — [L1137–1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1137-L1156)

`BOOL CReportCtrl::SetHeaderImage(int nColumn, int nImageIndex, BOOL bLeftSide)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1139) **binary_expression** `GetHeaderCtrl()->GetImageList() == NULL`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1139) **call_expression** `GetHeaderCtrl()`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1139) **call_expression** `GetHeaderCtrl()->GetImageList()`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1139) **if_statement** `if (GetHeaderCtrl()->GetImageList() == NULL)`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1140) **call_expression** `CListCtrl::GetHeaderCtrl()`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1140) **call_expression** `CListCtrl::GetHeaderCtrl()->SetImageList(GetImageList())`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1140) **call_expression** `GetImageList()`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1143) **call_expression** `::memset(&hi, 0, sizeof(HDITEM))`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1143) **sizeof_expression** `sizeof(HDITEM)`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1144) **assignment_expression** `hi.mask = HDI_FORMAT`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1145) **call_expression** `GetHeaderCtrl()`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1145) **call_expression** `GetHeaderCtrl()->GetItem(nColumn, &hi)`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1145) **if_statement** `if (!GetHeaderCtrl()->GetItem(nColumn, &hi))`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1145) **unary_expression** `!GetHeaderCtrl()->GetItem(nColumn, &hi)`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1146) **return_statement** `return FALSE;`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1148) **assignment_expression** `hi.mask \|= HDI_IMAGE`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1149) **assignment_expression** `hi.fmt \|= HDF_IMAGE`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1151) **if_statement** `if (!bLeftSide)`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1151) **unary_expression** `!bLeftSide`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1152) **assignment_expression** `hi.fmt \|= HDF_BITMAP_ON_RIGHT`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1154) **assignment_expression** `hi.iImage = nImageIndex`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1155) **call_expression** `CListCtrl::GetHeaderCtrl()`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1155) **call_expression** `CListCtrl::GetHeaderCtrl()->SetItem(nColumn, &hi)`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1155) **return_statement** `return CListCtrl::GetHeaderCtrl()->SetItem(nColumn, &hi);`


### CReportCtrl::GetSortedColumn — [L1158–1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1158-L1161)

`int CReportCtrl::GetSortedColumn() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1160) **return_statement** `return m_nSortCol;`


### CReportCtrl::IsSortAscending — [L1163–1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1163-L1166)

`BOOL CReportCtrl::IsSortAscending() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1165) **return_statement** `return m_bSortAscending;`


### CReportCtrl::_UnsetSortedColumn — [L1168–1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1168-L1172)

`void CReportCtrl::_UnsetSortedColumn()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1170) **assignment_expression** `m_nSortCol = -1`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1171) **assignment_expression** `m_bSortAscending = TRUE`


### CReportCtrl::_GetHeaderTextFormat — [L1174–1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1174-L1196)

`DWORD CReportCtrl::_GetHeaderTextFormat(int nColumn) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1176) **call_expression** `HasColumnHeader()`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1176) **if_statement** `if (!HasColumnHeader())`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1176) **unary_expression** `!HasColumnHeader()`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1177) **return_statement** `return ES_LEFT;`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1180) **assignment_expression** `hd.mask = HDI_FORMAT`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1181) **call_expression** `GetHeaderCtrl()`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1181) **call_expression** `GetHeaderCtrl()->GetItem(nColumn, &hd)`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1181) **if_statement** `if (!GetHeaderCtrl()->GetItem(nColumn, &hd))`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1181) **unary_expression** `!GetHeaderCtrl()->GetItem(nColumn, &hd)`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1182) **return_statement** `return ES_LEFT;`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1184) **binary_expression** `hd.fmt & HDF_CENTER`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1184) **if_statement** `if (hd.fmt & HDF_CENTER)`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1186) **return_statement** `return ES_CENTER;`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1188) **binary_expression** `hd.fmt & HDF_RIGHT`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1188) **if_statement** `if (hd.fmt & HDF_RIGHT)`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1190) **return_statement** `return ES_RIGHT;`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1194) **return_statement** `return ES_LEFT;`


### CReportCtrl::GetHeaderImage — [L1198–1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1198-L1204)

`int CReportCtrl::GetHeaderImage(int nColumn) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1201) **call_expression** `::memset(&hi, 0, sizeof(HDITEM))`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1201) **sizeof_expression** `sizeof(HDITEM)`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1202) **assignment_expression** `hi.mask = HDI_IMAGE`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1203) **call_expression** `GetHeaderCtrl()`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1203) **call_expression** `GetHeaderCtrl()->GetItem(nColumn, &hi)`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1203) **conditional_expression** `!GetHeaderCtrl()->GetItem(nColumn, &hi) ? hi.iImage : -1`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1203) **return_statement** `return !GetHeaderCtrl()->GetItem(nColumn, &hi) ? hi.iImage : -1;`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1203) **unary_expression** `!GetHeaderCtrl()->GetItem(nColumn, &hi)`


### CReportCtrl::SetHeaderImageList — [L1206–1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1206-L1209)

`CImageList* CReportCtrl::SetHeaderImageList(CImageList *pImageList)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1208) **call_expression** `CListCtrl::GetHeaderCtrl()`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1208) **call_expression** `CListCtrl::GetHeaderCtrl()->SetImageList(pImageList)`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1208) **return_statement** `return CListCtrl::GetHeaderCtrl()->SetImageList(pImageList);`


### CReportCtrl::SetHeaderImageList — [L1211–1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1211-L1215)

`CImageList* CReportCtrl::SetHeaderImageList(UINT nBitmapID, COLORREF crMask)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1213) **call_expression** `m_headerImgList.Create(nBitmapID, 16, 4, crMask)`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1214) **call_expression** `SetHeaderImageList(&m_headerImgList)`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1214) **return_statement** `return SetHeaderImageList(&m_headerImgList);`


### CReportCtrl::ExamItemStates — [L1217–1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1217-L1226)

`BOOL CReportCtrl::ExamItemStates(int nItem, DWORD dwStates) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1219) **binary_expression** `dwStates == RC_ITEM_NONE`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1219) **if_statement** `if (dwStates == RC_ITEM_NONE)`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1220) **return_statement** `return FALSE;`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1222) **binary_expression** `dwStates & RC_ITEM_ALL`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1222) **if_statement** `if (dwStates & RC_ITEM_ALL)`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1223) **return_statement** `return TRUE;`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1225) **binary_expression** `(GetItemStates(nItem) & dwStates) == dwStates`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1225) **binary_expression** `GetItemStates(nItem) & dwStates`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1225) **call_expression** `GetItemStates(nItem)`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1225) **return_statement** `return (GetItemStates(nItem) & dwStates) == dwStates;`


### CReportCtrl::GetItemCount — [L1228–1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1228-L1241)

`int CReportCtrl::GetItemCount(DWORD dwStates) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1230) **call_expression** `CListCtrl::GetItemCount()`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1230) **init_declarator** `ITEMS = CListCtrl::GetItemCount()`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1231) **binary_expression** `dwStates == RC_ITEM_ALL`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1231) **if_statement** `if (dwStates == RC_ITEM_ALL)`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1232) **return_statement** `return ITEMS;`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1234) **init_declarator** `nCount = 0`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1235) **binary_expression** `i <ITEMS`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1235) **for_statement** `for (int i = 0; i <ITEMS; i++)`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1235) **init_declarator** `i = 0`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1235) **update_expression** `i++`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1237) **call_expression** `ExamItemStates(i, dwStates)`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1237) **if_statement** `if (ExamItemStates(i, dwStates))`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1238) **update_expression** `nCount++`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1240) **return_statement** `return nCount;`


### CReportCtrl::GetFirstItem — [L1243–1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1243-L1253)

`int CReportCtrl::GetFirstItem(DWORD dwStates, int nStartAfter) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1245) **call_expression** `CListCtrl::GetItemCount()`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1245) **init_declarator** `ITEMS = CListCtrl::GetItemCount()`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1246) **assignment_expression** `nStartAfter = max(-1, nStartAfter)`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1246) **call_expression** `max(-1, nStartAfter)`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1247) **binary_expression** `i <ITEMS`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1247) **binary_expression** `nStartAfter + 1`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1247) **for_statement** `for (int i = nStartAfter + 1; i <ITEMS; i++)`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1247) **init_declarator** `i = nStartAfter + 1`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1247) **update_expression** `i++`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1249) **call_expression** `ExamItemStates(i, dwStates)`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1249) **if_statement** `if (ExamItemStates(i, dwStates))`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1250) **return_statement** `return i;`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1252) **return_statement** `return -1;`


### CReportCtrl::GetLastItem — [L1255–1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1255-L1265)

`int CReportCtrl::GetLastItem(DWORD dwStates, int nStartBefore) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1257) **call_expression** `CListCtrl::GetItemCount()`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1257) **init_declarator** `ITEMS = CListCtrl::GetItemCount()`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1258) **assignment_expression** `nStartBefore = nStartBefore < 0 ? ITEMS - 1 : min(ITEMS, nStartBefore)`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1258) **binary_expression** `ITEMS - 1`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1258) **binary_expression** `nStartBefore < 0`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1258) **call_expression** `min(ITEMS, nStartBefore)`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1258) **conditional_expression** `nStartBefore < 0 ? ITEMS - 1 : min(ITEMS, nStartBefore)`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1259) **binary_expression** `i >= 0`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1259) **binary_expression** `nStartBefore - 1`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1259) **for_statement** `for (int i = nStartBefore - 1; i >= 0; i--)`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1259) **init_declarator** `i = nStartBefore - 1`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1259) **update_expression** `i--`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1261) **call_expression** `ExamItemStates(i, dwStates)`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1261) **if_statement** `if (ExamItemStates(i, dwStates))`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1262) **return_statement** `return i;`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1264) **return_statement** `return -1;`


### CReportCtrl::InvertItems — [L1267–1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1267-L1280)

`void CReportCtrl::InvertItems(int nType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1269) **call_expression** `CListCtrl::GetItemCount()`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1269) **init_declarator** `ITEMS = CListCtrl::GetItemCount()`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1270) **binary_expression** `nType == RC_INVERT_SELECTION`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1270) **if_statement** `if (nType == RC_INVERT_SELECTION)`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1272) **binary_expression** `i < ITEMS`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1272) **for_statement** `for (int i = 0; i < ITEMS; i++)`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1272) **init_declarator** `i = 0`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1272) **update_expression** `i++`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1273) **call_expression** `ExamItemStates(i, RC_ITEM_SELECTED)`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1273) **call_expression** `SetItemStates(i, ExamItemStates(i, RC_ITEM_SELECTED) ? RC_ITEM_UNSELECTED : RC_ITEM_SELECTED)`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1273) **conditional_expression** `ExamItemStates(i, RC_ITEM_SELECTED) ? RC_ITEM_UNSELECTED : RC_ITEM_SELECTED`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1275) **binary_expression** `nType == RC_INVERT_CHECKMARK`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1275) **if_statement** `if (nType == RC_INVERT_CHECKMARK)`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1277) **binary_expression** `i < ITEMS`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1277) **for_statement** `for (int i = 0; i < ITEMS; i++)`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1277) **init_declarator** `i = 0`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1277) **update_expression** `i++`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1278) **call_expression** `ExamItemStates(i, RC_ITEM_CHECKED)`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1278) **call_expression** `SetItemStates(i, ExamItemStates(i, RC_ITEM_CHECKED) ? RC_ITEM_UNCHECKED : RC_ITEM_CHECKED)`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1278) **conditional_expression** `ExamItemStates(i, RC_ITEM_CHECKED) ? RC_ITEM_UNCHECKED : RC_ITEM_CHECKED`


### CReportCtrl::GetItemStates — [L1282–1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1282-L1302)

`DWORD CReportCtrl::GetItemStates(int nItem) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1284) **init_declarator** `dwStates = 0`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1286) **call_expression** `CListCtrl::GetItemState(nItem, LVIS_SELECTED)`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1286) **if_statement** `if (CListCtrl::GetItemState(nItem, LVIS_SELECTED))`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1287) **assignment_expression** `dwStates \|= RC_ITEM_SELECTED`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1289) **assignment_expression** `dwStates \|= RC_ITEM_UNSELECTED`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1291) **binary_expression** `CListCtrl::GetCheck(nItem) > 0`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1291) **call_expression** `CListCtrl::GetCheck(nItem)`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1291) **if_statement** `if (CListCtrl::GetCheck(nItem) > 0)`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1292) **assignment_expression** `dwStates \|= RC_ITEM_CHECKED`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1294) **assignment_expression** `dwStates \|= RC_ITEM_UNCHECKED`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1296) **call_expression** `CListCtrl::GetItemState(nItem, LVIS_FOCUSED)`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1296) **if_statement** `if (CListCtrl::GetItemState(nItem, LVIS_FOCUSED))`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1297) **assignment_expression** `dwStates \|= RC_ITEM_FOCUSED`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1299) **assignment_expression** `dwStates \|= RC_ITEM_UNFOCUSED`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1301) **return_statement** `return dwStates;`


### CReportCtrl::SetItemStates — [L1304–1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1304-L1310)

`BOOL CReportCtrl::SetItemStates(int nItem, DWORD dwNewStates)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1306) **call_expression** `_SetItemStatesNoVerify(nItem, dwNewStates)`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1306) **init_declarator** `bResult = _SetItemStatesNoVerify(nItem, dwNewStates)`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1307) **binary_expression** `dwNewStates & RC_ITEM_CHECKED`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1307) **if_statement** `if (dwNewStates & RC_ITEM_CHECKED)`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1308) **call_expression** `_EnsureSingleCheck(nItem)`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1309) **return_statement** `return bResult;`


### CReportCtrl::SetAllItemStates — [L1312–1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1312-L1332)

`int CReportCtrl::SetAllItemStates(DWORD dwOldStates, DWORD dwNewStates)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1314) **binary_expression** `dwNewStates == RC_ITEM_NONE`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1314) **binary_expression** `dwNewStates == RC_ITEM_NONE \|\| dwOldStates == RC_ITEM_NONE`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1314) **binary_expression** `dwOldStates == RC_ITEM_NONE`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1314) **if_statement** `if (dwNewStates == RC_ITEM_NONE \|\| dwOldStates == RC_ITEM_NONE)`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1315) **return_statement** `return 0;`
- [L1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1317) **init_declarator** `nCount = 0`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1318) **call_expression** `CListCtrl::GetItemCount()`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1318) **init_declarator** `ITEMS = CListCtrl::GetItemCount()`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1319) **binary_expression** `i < ITEMS`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1319) **for_statement** `for (int i = 0; i < ITEMS; i++)`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1319) **init_declarator** `i = 0`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1319) **update_expression** `i++`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1321) **binary_expression** `dwOldStates == RC_ITEM_ALL`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1321) **binary_expression** `dwOldStates == RC_ITEM_ALL \|\| ExamItemStates(i, dwOldStates)`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1321) **call_expression** `ExamItemStates(i, dwOldStates)`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1321) **if_statement** `if (dwOldStates == RC_ITEM_ALL \|\| ExamItemStates(i, dwOldStates))`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1323) **call_expression** `SetItemStates(i, dwNewStates)`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1324) **update_expression** `nCount++`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1328) **binary_expression** `dwNewStates & RC_ITEM_CHECKED`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1328) **if_statement** `if (dwNewStates & RC_ITEM_CHECKED)`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1329) **call_expression** `_EnsureSingleCheck(-1)`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1331) **return_statement** `return nCount;`


### CReportCtrl::_EnsureSingleCheck — [L1334–1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1334-L1349)

`void CReportCtrl::_EnsureSingleCheck(int nItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1336) **binary_expression** `m_nChkStyle == RC_CHKBOX_SINGLE`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1336) **if_statement** `if (m_nChkStyle == RC_CHKBOX_SINGLE)`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1338) **binary_expression** `nItem < 0`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1338) **call_expression** `GetFirstItem(RC_ITEM_CHECKED)`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1338) **conditional_expression** `nItem < 0 ? GetFirstItem(RC_ITEM_CHECKED) : nItem`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1338) **init_declarator** `FIRST = nItem < 0 ? GetFirstItem(RC_ITEM_CHECKED) : nItem`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1339) **binary_expression** `FIRST >= 0`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1339) **if_statement** `if (FIRST >= 0)`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1341) **call_expression** `CListCtrl::GetItemCount()`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1341) **init_declarator** `ITEMS = CListCtrl::GetItemCount()`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1342) **binary_expression** `FIRST + 1`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1342) **binary_expression** `i < ITEMS`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1342) **for_statement** `for (int i = FIRST + 1; i < ITEMS; i++)`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1342) **init_declarator** `i = FIRST + 1`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1342) **update_expression** `i++`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1344) **call_expression** `CListCtrl::GetCheck(i)`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1344) **if_statement** `if (CListCtrl::GetCheck(i))`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1345) **call_expression** `CListCtrl::SetCheck(i, FALSE)`


### CReportCtrl::_SetItemStatesNoVerify — [L1351–1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1351-L1377)

`BOOL CReportCtrl::_SetItemStatesNoVerify(int nItem, DWORD dwNewStates)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1353) **binary_expression** `dwNewStates == RC_ITEM_NONE`
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1353) **if_statement** `if (dwNewStates == RC_ITEM_NONE)`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1354) **return_statement** `return FALSE;`
- [L1356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1356) **init_declarator** `bResult = TRUE`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1358) **binary_expression** `dwNewStates & RC_ITEM_SELECTED`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1358) **if_statement** `if (dwNewStates & RC_ITEM_SELECTED)`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1359) **assignment_expression** `bResult &= CListCtrl::SetItemState(nItem, LVIS_SELECTED, LVIS_SELECTED)`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1359) **call_expression** `CListCtrl::SetItemState(nItem, LVIS_SELECTED, LVIS_SELECTED)`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1361) **binary_expression** `dwNewStates & RC_ITEM_UNSELECTED`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1361) **if_statement** `if (dwNewStates & RC_ITEM_UNSELECTED)`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1362) **assignment_expression** `bResult &= CListCtrl::SetItemState(nItem, 0, LVIS_SELECTED)`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1362) **call_expression** `CListCtrl::SetItemState(nItem, 0, LVIS_SELECTED)`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1364) **binary_expression** `dwNewStates & RC_ITEM_CHECKED`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1364) **if_statement** `if (dwNewStates & RC_ITEM_CHECKED)`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1365) **assignment_expression** `bResult &= CListCtrl::SetCheck(nItem, TRUE)`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1365) **call_expression** `CListCtrl::SetCheck(nItem, TRUE)`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1367) **binary_expression** `dwNewStates & RC_ITEM_UNCHECKED`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1367) **if_statement** `if (dwNewStates & RC_ITEM_UNCHECKED)`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1368) **assignment_expression** `bResult &= CListCtrl::SetCheck(nItem, FALSE)`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1368) **call_expression** `CListCtrl::SetCheck(nItem, FALSE)`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1370) **binary_expression** `dwNewStates & RC_ITEM_FOCUSED`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1370) **if_statement** `if (dwNewStates & RC_ITEM_FOCUSED)`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1371) **assignment_expression** `bResult &= CListCtrl::SetItemState(nItem, LVIS_FOCUSED, LVIS_FOCUSED)`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1371) **call_expression** `CListCtrl::SetItemState(nItem, LVIS_FOCUSED, LVIS_FOCUSED)`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1373) **binary_expression** `dwNewStates & RC_ITEM_UNFOCUSED`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1373) **if_statement** `if (dwNewStates & RC_ITEM_UNFOCUSED)`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1374) **assignment_expression** `bResult &= CListCtrl::SetItemState(nItem, 0, LVIS_FOCUSED)`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1374) **call_expression** `CListCtrl::SetItemState(nItem, 0, LVIS_FOCUSED)`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1376) **return_statement** `return bResult;`


### CReportCtrl::SetCheck — [L1379–1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1379-L1385)

`BOOL CReportCtrl::SetCheck(int nItem, BOOL bCheck)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1381) **call_expression** `CListCtrl::SetCheck(nItem, bCheck)`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1381) **init_declarator** `RES = CListCtrl::SetCheck(nItem, bCheck)`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1382) **binary_expression** `RES && bCheck`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1382) **if_statement** `if (RES && bCheck)`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1383) **call_expression** `_EnsureSingleCheck(nItem)`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1384) **return_statement** `return RES;`


### CReportCtrl::GetHeaderText — [L1387–1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1387-L1398)

`CString CReportCtrl::GetHeaderText(int nColumn) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1389) **call_expression** `HasColumnHeader()`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1389) **if_statement** `if (!HasColumnHeader())`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1389) **unary_expression** `!HasColumnHeader()`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1390) **call_expression** `_T("<string>")`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1390) **return_statement** `return _T("<string>");`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1393) **call_expression** `_T("<string>")`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1393) **init_declarator** `szBuffer[256] = _T("<string>")`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1394) **assignment_expression** `hd.mask = HDI_TEXT`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1395) **assignment_expression** `hd.pszText = szBuffer`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1396) **assignment_expression** `hd.cchTextMax = 255`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1397) **call_expression** `GetHeaderCtrl()`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1397) **call_expression** `GetHeaderCtrl()->GetItem(nColumn, &hd)`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1397) **call_expression** `_T("<string>")`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1397) **conditional_expression** `GetHeaderCtrl()->GetItem(nColumn, &hd) ? hd.pszText : _T("<string>")`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1397) **return_statement** `return GetHeaderCtrl()->GetItem(nColumn, &hd) ? hd.pszText : _T("<string>");`


### CReportCtrl::SetHeaderText — [L1400–1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1400-L1422)

`BOOL CReportCtrl::SetHeaderText(int nColumn, LPCTSTR lpText)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1402) **call_expression** `HasColumnHeader()`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1402) **if_statement** `if (!HasColumnHeader())`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1402) **unary_expression** `!HasColumnHeader()`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1403) **return_statement** `return FALSE;`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1405) **init_declarator** `psz = NULL`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1406) **binary_expression** `lpText == NULL`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1406) **if_statement** `if (lpText == NULL)`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1408) **assignment_expression** `psz = new TCHAR[1]`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1408) **new_expression** `new TCHAR[1]`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1409) **assignment_expression** `*psz = _T("<string>")`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1409) **call_expression** `_T("<string>")`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1413) **assignment_expression** `psz = _tcsdup(lpText)`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1413) **call_expression** `_tcsdup(lpText)`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1416) **assignment_expression** `hd.mask = HDI_TEXT`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1417) **assignment_expression** `hd.pszText = psz`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1418) **assignment_expression** `hd.cchTextMax = static_cast<int>(_tcslen(psz))`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1418) **call_expression** `_tcslen(psz)`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1418) **call_expression** `static_cast<int>(_tcslen(psz))`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1419) **call_expression** `CListCtrl::GetHeaderCtrl()`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1419) **call_expression** `CListCtrl::GetHeaderCtrl()->SetItem(nColumn, &hd)`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1419) **init_declarator** `RES = CListCtrl::GetHeaderCtrl()->SetItem(nColumn, &hd)`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1420) **delete_expression** `delete [] psz`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1421) **return_statement** `return RES;`


### CReportCtrl::GetHeaderCtrl — [L1424–1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1424-L1432)

`const CHeaderCtrl* CReportCtrl::GetHeaderCtrl() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1431) **call_expression** `CWnd::FromHandle(ListView_GetHeader(GetSafeHwnd()))`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1431) **call_expression** `GetSafeHwnd()`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1431) **call_expression** `ListView_GetHeader(GetSafeHwnd())`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1431) **cast_expression** `(const CHeaderCtrl*)(CWnd::FromHandle(ListView_GetHeader(GetSafeHwnd())))`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1431) **return_statement** `return (const CHeaderCtrl*)(CWnd::FromHandle(ListView_GetHeader(GetSafeHwnd())));`


### CReportCtrl::_FreeItemMemory — [L1434–1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1434-L1442)

`void CReportCtrl::_FreeItemMemory(int nItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1436) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1436) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1436) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1437) **binary_expression** `p != NULL`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1437) **if_statement** `if (p != NULL)`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1439) **call_expression** `CListCtrl::SetItemData(nItem, 0)`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1440) **delete_expression** `delete p`


### CReportCtrl::_AllocItemMemory — [L1444–1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1444-L1459)

`void CReportCtrl::_AllocItemMemory(int nItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1446) **call_expression** `ASSERT(_IsValidIndex(nItem))`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1446) **call_expression** `_IsValidIndex(nItem)`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1447) **call_expression** `GetColumnCount()`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1447) **init_declarator** `COLS = GetColumnCount()`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1448) **binary_expression** `COLS > 0`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1448) **call_expression** `ASSERT(COLS > 0)`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1449) **init_declarator** `* pData = new CItemData`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1449) **new_expression** `new CItemData`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1450) **assignment_expression** `pData->dwData = static_cast<DWORD>(CListCtrl::GetItemData(nItem))`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1450) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1450) **call_expression** `static_cast<DWORD>(CListCtrl::GetItemData(nItem))`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1451) **call_expression** `pData->aTextColors.SetSize(COLS)`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1452) **call_expression** `pData->aBkColors.SetSize(COLS)`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1453) **binary_expression** `i < COLS`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1453) **for_statement** `for (int i = 0; i < COLS; i++)`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1453) **init_declarator** `i = 0`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1453) **update_expression** `i++`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1455) **assignment_expression** `pData->aTextColors[i] = ::GetSysColor(COLOR_WINDOWTEXT)`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1455) **call_expression** `::GetSysColor(COLOR_WINDOWTEXT)`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1456) **assignment_expression** `pData->aBkColors[i] = ::GetSysColor(COLOR_WINDOW)`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1456) **call_expression** `::GetSysColor(COLOR_WINDOW)`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1458) **call_expression** `CListCtrl::SetItemData(nItem, (DWORD_PTR)pData)`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1458) **cast_expression** `(DWORD_PTR)pData`


### CReportCtrl::_UpdateColumn — [L1461–1473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1461-L1473)

`void CReportCtrl::_UpdateColumn(int nColumn, BOOL bInsert)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1463) **call_expression** `GetItemCount()`
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1463) **init_declarator** `ITEMS = GetItemCount()`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1464) **binary_expression** `i < ITEMS`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1464) **for_statement** `for (int i = 0; i < ITEMS; i++)`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1464) **init_declarator** `i = 0`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1464) **update_expression** `i++`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1466) **call_expression** `CListCtrl::GetItemData(i)`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1466) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(i))`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1466) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(i))`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1467) **binary_expression** `p != NULL`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1467) **call_expression** `ASSERT(p != NULL)`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1468) **if_statement** `if (bInsert)`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1469) **call_expression** `p->InsertColumn(nColumn)`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1471) **call_expression** `p->DeleteColumn(nColumn)`


### CReportCtrl::SetItemData — [L1475–1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1475-L1482)

`BOOL CReportCtrl::SetItemData(int nItem, DWORD dwData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1477) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1477) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1477) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1478) **binary_expression** `p == NULL`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1478) **if_statement** `if (p == NULL)`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1479) **return_statement** `return FALSE;`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1480) **assignment_expression** `p->dwData = dwData`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1481) **call_expression** `CListCtrl::SetItemData(nItem, (DWORD_PTR)p)`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1481) **cast_expression** `(DWORD_PTR)p`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1481) **return_statement** `return CListCtrl::SetItemData(nItem, (DWORD_PTR)p);`


### CReportCtrl::GetItemData — [L1484–1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1484-L1488)

`DWORD CReportCtrl::GetItemData(int nItem) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1486) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1486) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1486) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1487) **binary_expression** `p == NULL`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1487) **conditional_expression** `p == NULL ? 0 : p->dwData`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1487) **return_statement** `return p == NULL ? 0 : p->dwData;`


### CReportCtrl::GetItem — [L1490–1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1490-L1500)

`BOOL CReportCtrl::GetItem(LVITEM *pItem) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1492) **call_expression** `CListCtrl::GetItem(pItem)`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1492) **init_declarator** `RES = CListCtrl::GetItem(pItem)`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1493) **binary_expression** `(pItem->mask & LVIF_PARAM) != 0`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1493) **binary_expression** `RES && (pItem->mask & LVIF_PARAM) != 0`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1493) **binary_expression** `pItem->mask & LVIF_PARAM`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1493) **if_statement** `if (RES && (pItem->mask & LVIF_PARAM) != 0)`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1495) **cast_expression** `(CItemData*)(pItem->lParam)`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1495) **init_declarator** `* p = (CItemData*)(pItem->lParam)`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1496) **binary_expression** `p != NULL`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1496) **if_statement** `if (p != NULL)`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1497) **assignment_expression** `pItem->lParam = p->dwData`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1499) **return_statement** `return RES;`


### CReportCtrl::SetItem — [L1502–1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1502-L1519)

`BOOL CReportCtrl::SetItem(const LVITEM *pItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1504) **binary_expression** `pItem == NULL`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1504) **if_statement** `if (pItem == NULL)`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1505) **return_statement** `return FALSE;`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1508) **call_expression** `memcpy(&li, pItem, sizeof(LVITEM))`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1508) **sizeof_expression** `sizeof(LVITEM)`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1509) **binary_expression** `(li.mask & LVIF_PARAM) != 0`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1509) **binary_expression** `li.mask & LVIF_PARAM`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1509) **if_statement** `if ((li.mask & LVIF_PARAM) != 0)`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1511) **call_expression** `CListCtrl::GetItemData(li.iItem)`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1511) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(li.iItem))`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1511) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(li.iItem))`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1512) **binary_expression** `p != NULL`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1512) **if_statement** `if (p != NULL)`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1514) **assignment_expression** `p->dwData = static_cast<DWORD>(li.lParam)`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1514) **call_expression** `static_cast<DWORD>(li.lParam)`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1515) **assignment_expression** `li.lParam = (LPARAM)p`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1515) **cast_expression** `(LPARAM)p`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1518) **call_expression** `CListCtrl::SetItem(&li)`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1518) **return_statement** `return CListCtrl::SetItem(&li);`


### CReportCtrl::SetItem — [L1521–1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1521-L1533)

`BOOL CReportCtrl::SetItem(int nItem, int nSubItem, UINT nMask, LPCTSTR lpszItem, int nImage, UINT nState, UINT nStateMask, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1523) **binary_expression** `(nMask & LVIF_PARAM) != 0`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1523) **binary_expression** `nMask & LVIF_PARAM`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1523) **if_statement** `if ((nMask & LVIF_PARAM) != 0)`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1525) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1525) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1525) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1526) **binary_expression** `p != NULL`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1526) **if_statement** `if (p != NULL)`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1528) **assignment_expression** `p->dwData = static_cast<DWORD>(lParam)`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1528) **call_expression** `static_cast<DWORD>(lParam)`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1529) **assignment_expression** `lParam = (LPARAM)p`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1529) **cast_expression** `(LPARAM)p`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1532) **call_expression** `CListCtrl::SetItem(nItem, nSubItem, nMask, lpszItem, nImage, nState, nStateMask, lParam)`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1532) **return_statement** `return CListCtrl::SetItem(nItem, nSubItem, nMask, lpszItem, nImage, nState, nStateMask, lParam);`


### CReportCtrl::SetItemTextColor — [L1535–1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1535-L1583)

`void CReportCtrl::SetItemTextColor(int nItem, int nSubItem, COLORREF color, BOOL bRedraw)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1537) **binary_expression** `color == COLOR_INVALID`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1537) **if_statement** `if (color == COLOR_INVALID)`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1538) **assignment_expression** `color = ::GetSysColor(COLOR_WINDOWTEXT)`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1538) **call_expression** `::GetSysColor(COLOR_WINDOWTEXT)`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1539) **call_expression** `GetItemCount()`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1539) **init_declarator** `ROWS = GetItemCount()`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1540) **call_expression** `GetColumnCount()`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1540) **init_declarator** `COLS = GetColumnCount()`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1541) **binary_expression** `nItem < ROWS`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1541) **binary_expression** `nItem >= 0`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1541) **binary_expression** `nItem >= 0 && nItem < ROWS`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1541) **init_declarator** `bRowValid = nItem >= 0 && nItem < ROWS`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1542) **binary_expression** `nSubItem < COLS`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1542) **binary_expression** `nSubItem >= 0`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1542) **binary_expression** `nSubItem >= 0 && nSubItem < COLS`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1542) **init_declarator** `bColValid = nSubItem >= 0 && nSubItem < COLS`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1544) **binary_expression** `bRowValid && bColValid`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1544) **if_statement** `if (bRowValid && bColValid)`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1547) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1547) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1547) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1548) **binary_expression** `p != NULL`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1548) **call_expression** `ASSERT(p != NULL)`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1549) **assignment_expression** `p->aTextColors[nSubItem] = color`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1551) **binary_expression** `bRowValid && !bColValid`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1551) **if_statement** `if (bRowValid && !bColValid)`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1551) **unary_expression** `!bColValid`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1554) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1554) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1554) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1555) **binary_expression** `p != NULL`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1555) **call_expression** `ASSERT(p != NULL)`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1556) **binary_expression** `i < COLS`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1556) **for_statement** `for (int i = 0; i < COLS; i++)`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1556) **init_declarator** `i = 0`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1556) **update_expression** `i++`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1557) **assignment_expression** `p->aTextColors[i] = color`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1559) **binary_expression** `!bRowValid && bColValid`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1559) **if_statement** `if (!bRowValid && bColValid)`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1559) **unary_expression** `!bRowValid`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1562) **binary_expression** `i < ROWS`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1562) **for_statement** `for (int i = 0; i < ROWS; i++)`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1562) **init_declarator** `i = 0`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1562) **update_expression** `i++`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1564) **call_expression** `CListCtrl::GetItemData(i)`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1564) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(i))`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1564) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(i))`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1565) **binary_expression** `p != NULL`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1565) **call_expression** `ASSERT(p != NULL)`
- [L1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1566) **assignment_expression** `p->aTextColors[nSubItem] = color`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1572) **binary_expression** `i < ROWS`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1572) **for_statement** `for (int i = 0; i < ROWS; i++)`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1572) **init_declarator** `i = 0`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1572) **update_expression** `i++`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1574) **call_expression** `CListCtrl::GetItemData(i)`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1574) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(i))`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1574) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(i))`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1575) **binary_expression** `p != NULL`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1575) **call_expression** `ASSERT(p != NULL)`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1576) **binary_expression** `j < COLS`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1576) **for_statement** `for (int j = 0; j < COLS; j++)`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1576) **init_declarator** `j = 0`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1576) **update_expression** `j++`
- [L1577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1577) **assignment_expression** `p->aTextColors[j] = color`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1581) **if_statement** `if (bRedraw)`
- [L1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1582) **call_expression** `RedrawWindow()`


### CReportCtrl::SetItemBkColor — [L1585–1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1585-L1633)

`void CReportCtrl::SetItemBkColor(int nItem, int nSubItem, COLORREF color, BOOL bRedraw)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1587) **binary_expression** `color == COLOR_INVALID`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1587) **if_statement** `if (color == COLOR_INVALID)`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1588) **assignment_expression** `color = ::GetSysColor(COLOR_WINDOW)`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1588) **call_expression** `::GetSysColor(COLOR_WINDOW)`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1589) **call_expression** `GetItemCount()`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1589) **init_declarator** `ROWS = GetItemCount()`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1590) **call_expression** `GetColumnCount()`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1590) **init_declarator** `COLS = GetColumnCount()`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1591) **binary_expression** `nItem < ROWS`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1591) **binary_expression** `nItem >= 0`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1591) **binary_expression** `nItem >= 0 && nItem < ROWS`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1591) **init_declarator** `bRowValid = nItem >= 0 && nItem < ROWS`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1592) **binary_expression** `nSubItem < COLS`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1592) **binary_expression** `nSubItem >= 0`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1592) **binary_expression** `nSubItem >= 0 && nSubItem < COLS`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1592) **init_declarator** `bColValid = nSubItem >= 0 && nSubItem < COLS`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1594) **binary_expression** `bRowValid && bColValid`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1594) **if_statement** `if (bRowValid && bColValid)`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1597) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1597) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1597) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1598) **binary_expression** `p != NULL`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1598) **call_expression** `ASSERT(p != NULL)`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1599) **assignment_expression** `p->aBkColors[nSubItem] = color`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1601) **binary_expression** `bRowValid && !bColValid`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1601) **if_statement** `if (bRowValid && !bColValid)`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1601) **unary_expression** `!bColValid`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1604) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1604) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1604) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1605) **binary_expression** `p != NULL`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1605) **call_expression** `ASSERT(p != NULL)`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1606) **binary_expression** `i < COLS`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1606) **for_statement** `for (int i = 0; i < COLS; i++)`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1606) **init_declarator** `i = 0`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1606) **update_expression** `i++`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1607) **assignment_expression** `p->aBkColors[i] = color`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1609) **binary_expression** `!bRowValid && bColValid`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1609) **if_statement** `if (!bRowValid && bColValid)`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1609) **unary_expression** `!bRowValid`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1612) **binary_expression** `i < ROWS`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1612) **for_statement** `for (int i = 0; i < ROWS; i++)`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1612) **init_declarator** `i = 0`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1612) **update_expression** `i++`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1614) **call_expression** `CListCtrl::GetItemData(i)`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1614) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(i))`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1614) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(i))`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1615) **binary_expression** `p != NULL`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1615) **call_expression** `ASSERT(p != NULL)`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1616) **assignment_expression** `p->aBkColors[nSubItem] = color`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1622) **binary_expression** `i < ROWS`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1622) **for_statement** `for (int i = 0; i < ROWS; i++)`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1622) **init_declarator** `i = 0`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1622) **update_expression** `i++`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1624) **call_expression** `CListCtrl::GetItemData(i)`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1624) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(i))`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1624) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(i))`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1625) **binary_expression** `p != NULL`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1625) **call_expression** `ASSERT(p != NULL)`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1626) **binary_expression** `j < COLS`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1626) **for_statement** `for (int j = 0; j < COLS; j++)`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1626) **init_declarator** `j = 0`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1626) **update_expression** `j++`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1627) **assignment_expression** `p->aBkColors[j] = color`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1631) **if_statement** `if (bRedraw)`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1632) **call_expression** `RedrawWindow()`


### CReportCtrl::GetItemTextColor — [L1635–1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1635-L1642)

`COLORREF CReportCtrl::GetItemTextColor(int nItem, int nSubItem) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **binary_expression** `!_IsValidIndex(nItem) \|\| nSubItem < 0`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **binary_expression** `!_IsValidIndex(nItem) \|\| nSubItem < 0 \|\| nSubItem >= GetColumnCount()`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **binary_expression** `nSubItem < 0`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **binary_expression** `nSubItem >= GetColumnCount()`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **call_expression** `GetColumnCount()`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **call_expression** `_IsValidIndex(nItem)`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **if_statement** `if (!_IsValidIndex(nItem) \|\| nSubItem < 0 \|\| nSubItem >= GetColumnCount())`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1637) **unary_expression** `!_IsValidIndex(nItem)`
- [L1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1638) **return_statement** `return COLOR_INVALID;`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1639) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1639) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1639) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1640) **binary_expression** `p != NULL`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1640) **call_expression** `ASSERT(p != NULL)`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1641) **return_statement** `return p->aTextColors[nSubItem];`


### CReportCtrl::GetItemBkColor — [L1644–1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1644-L1651)

`COLORREF CReportCtrl::GetItemBkColor(int nItem, int nSubItem) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **binary_expression** `!_IsValidIndex(nItem) \|\| nSubItem < 0`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **binary_expression** `!_IsValidIndex(nItem) \|\| nSubItem < 0 \|\| nSubItem >= GetColumnCount()`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **binary_expression** `nSubItem < 0`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **binary_expression** `nSubItem >= GetColumnCount()`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **call_expression** `GetColumnCount()`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **call_expression** `_IsValidIndex(nItem)`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **if_statement** `if (!_IsValidIndex(nItem) \|\| nSubItem < 0 \|\| nSubItem >= GetColumnCount())`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1646) **unary_expression** `!_IsValidIndex(nItem)`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1647) **return_statement** `return COLOR_INVALID;`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1648) **call_expression** `CListCtrl::GetItemData(nItem)`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1648) **cast_expression** `(CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1648) **init_declarator** `* p = (CItemData*)(CListCtrl::GetItemData(nItem))`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1649) **binary_expression** `p != NULL`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1649) **call_expression** `ASSERT(p != NULL)`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1650) **return_statement** `return p->aBkColors[nSubItem];`


### CReportCtrl::_PartialSort — [L1653–1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1653-L1696)

`BOOL CReportCtrl::_PartialSort(int nStart, int nEnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1655) **binary_expression** `nStart >= nEnd`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1655) **binary_expression** `nStart >= nEnd \|\| !_IsValidIndex(nStart)`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1655) **binary_expression** `nStart >= nEnd \|\| !_IsValidIndex(nStart) \|\| !_IsValidIndex(nEnd)`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1655) **call_expression** `_IsValidIndex(nEnd)`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1655) **call_expression** `_IsValidIndex(nStart)`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1655) **if_statement** `if (nStart >= nEnd \|\| !_IsValidIndex(nStart) \|\| !_IsValidIndex(nEnd))`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/ReportCtrl.cpp#L1655) **unary_expression** `!_IsValidIndex(nEnd)`
