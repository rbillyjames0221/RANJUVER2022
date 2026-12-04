# RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp — part 4

[Back to file index](DXUTgui.cpp.md)

- [L2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2935) **call_expression** `m_ScrollBar.HandleMouse( uMsg, pt, wParam, lParam )`
- [L2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2935) **if_statement** `if( m_ScrollBar.HandleMouse( uMsg, pt, wParam, lParam ) )`
- [L2936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2936) **return_statement** `return true;`
- [L2938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2938) **switch_statement** `switch( uMsg )`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2940) **case_statement** `case WM_MOUSEMOVE`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2942) **binary_expression** `m_bOpened && PtInRect( &m_rcDropdown, pt )`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2942) **call_expression** `PtInRect( &m_rcDropdown, pt )`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2942) **if_statement** `if( m_bOpened && PtInRect( &m_rcDropdown, pt ) )`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2945) **binary_expression** `i < m_Items.GetSize()`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2945) **call_expression** `m_Items.GetSize()`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2945) **for_statement** `for( int i=0; i < m_Items.GetSize(); i++ )`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2945) **init_declarator** `i=0`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2945) **update_expression** `i++`
- [L2947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2947) **call_expression** `m_Items.GetAt( i )`
- [L2947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2947) **init_declarator** `* pItem = m_Items.GetAt( i )`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2948) **if_statement** `if( pItem -> bVisible && PtInRect( &pItem->rcActive, pt ) )`
- [L2948–2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2948-L2949) **binary_expression** `pItem -> bVisible && PtInRect( &pItem->rcActive, pt )`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2949) **call_expression** `PtInRect( &pItem->rcActive, pt )`
- [L2951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2951) **assignment_expression** `m_iFocused = i`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2954) **return_statement** `return true;`
- [L2956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2956) **break_statement** `break;`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2959) **case_statement** `case WM_LBUTTONDOWN`
- [L2960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2960) **case_statement** `case WM_LBUTTONDBLCLK`
- [L2962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2962) **call_expression** `ContainsPoint( pt )`
- [L2962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2962) **if_statement** `if( ContainsPoint( pt ) )`
- [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2965) **assignment_expression** `m_bPressed = true`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2966) **call_expression** `DXUTGetHWND()`
- [L2966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2966) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2968) **if_statement** `if( !m_bHasFocus )`
- [L2968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2968) **unary_expression** `!m_bHasFocus`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2969) **call_expression** `m_pDialog->RequestFocus( this )`
- [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2972) **if_statement** `if( m_bHasFocus )`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2974) **assignment_expression** `m_bOpened = !m_bOpened`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2974) **unary_expression** `!m_bOpened`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2976) **if_statement** `if( !m_bOpened )`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2976) **unary_expression** `!m_bOpened`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2978) **if_statement** `if( !m_pDialog->m_bKeyboardInput )`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2978) **unary_expression** `!m_pDialog->m_bKeyboardInput`
- [L2979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2979) **call_expression** `m_pDialog->ClearFocus()`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2983) **return_statement** `return true;`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2987) **binary_expression** `m_bOpened && PtInRect( &m_rcDropdown, pt )`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2987) **call_expression** `PtInRect( &m_rcDropdown, pt )`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2987) **if_statement** `if( m_bOpened && PtInRect( &m_rcDropdown, pt ) )`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2990) **binary_expression** `i < m_Items.GetSize()`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2990) **call_expression** `m_Items.GetSize()`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2990) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2990) **for_statement** `for( int i=m_ScrollBar.GetTrackPos(); i < m_Items.GetSize(); i++ )`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2990) **init_declarator** `i=m_ScrollBar.GetTrackPos()`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2990) **update_expression** `i++`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2992) **call_expression** `m_Items.GetAt( i )`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2992) **init_declarator** `* pItem = m_Items.GetAt( i )`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2993) **if_statement** `if( pItem -> bVisible && PtInRect( &pItem->rcActive, pt ) )`
- [L2993–2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2993-L2994) **binary_expression** `pItem -> bVisible && PtInRect( &pItem->rcActive, pt )`
- [L2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2994) **call_expression** `PtInRect( &pItem->rcActive, pt )`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2996) **assignment_expression** `m_iFocused = m_iSelected = i`
- [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2996) **assignment_expression** `m_iSelected = i`
- [L2997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2997) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2998) **assignment_expression** `m_bOpened = false`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3000) **if_statement** `if( !m_pDialog->m_bKeyboardInput )`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3000) **unary_expression** `!m_pDialog->m_bKeyboardInput`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3001) **call_expression** `m_pDialog->ClearFocus()`
- [L3003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3003) **break_statement** `break;`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3007) **return_statement** `return true;`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3011) **if_statement** `if( m_bOpened )`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3013) **assignment_expression** `m_iFocused = m_iSelected`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3015) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3016) **assignment_expression** `m_bOpened = false`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3020) **assignment_expression** `m_bPressed = false`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3023) **if_statement** `if( !m_pDialog->m_bKeyboardInput )`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3023) **unary_expression** `!m_pDialog->m_bKeyboardInput`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3025) **call_expression** `m_pDialog->ClearFocus()`
- [L3028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3028) **break_statement** `break;`
- [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3031) **case_statement** `case WM_LBUTTONUP`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3033) **binary_expression** `m_bPressed && ContainsPoint( pt )`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3033) **call_expression** `ContainsPoint( pt )`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3033) **if_statement** `if( m_bPressed && ContainsPoint( pt ) )`
- [L3036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3036) **assignment_expression** `m_bPressed = false`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3037) **call_expression** `ReleaseCapture()`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3038) **return_statement** `return true;`
- [L3041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3041) **break_statement** `break;`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3044) **case_statement** `case WM_MOUSEWHEEL`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3046) **binary_expression** `(short) HIWORD(wParam) / WHEEL_DELTA`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3046) **call_expression** `HIWORD(wParam)`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3046) **cast_expression** `(short) HIWORD(wParam)`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3046) **init_declarator** `zDelta = (short) HIWORD(wParam) / WHEEL_DELTA`
- [L3047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3047) **if_statement** `if( m_bOpened )`
- [L3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3050) **call_expression** `SystemParametersInfo( SPI_GETWHEELSCROLLLINES, 0, &uLines, 0 )`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3051) **binary_expression** `-zDelta * uLines`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3051) **call_expression** `m_ScrollBar.Scroll( -zDelta * uLines )`
- [L3051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3051) **unary_expression** `-zDelta`
- [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3054) **binary_expression** `zDelta > 0`
- [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3054) **if_statement** `if( zDelta > 0 )`
- [L3056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3056) **binary_expression** `m_iFocused > 0`
- [L3056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3056) **if_statement** `if( m_iFocused > 0 )`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3058) **update_expression** `m_iFocused--`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3059) **assignment_expression** `m_iSelected = m_iFocused`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3061) **if_statement** `if( !m_bOpened )`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3061) **unary_expression** `!m_bOpened`
- [L3062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3062) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3067) **binary_expression** `m_iFocused+1`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3067) **binary_expression** `m_iFocused+1 < (int)GetNumItems()`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3067) **call_expression** `GetNumItems()`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3067) **cast_expression** `(int)GetNumItems()`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3067) **if_statement** `if( m_iFocused+1 < (int)GetNumItems() )`
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3069) **update_expression** `m_iFocused++`
- [L3070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3070) **assignment_expression** `m_iSelected = m_iFocused`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3072) **if_statement** `if( !m_bOpened )`
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3072) **unary_expression** `!m_bOpened`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3073) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L3077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3077) **return_statement** `return true;`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3081) **return_statement** `return false;`


### CDXUTComboBox::OnHotkey — [L3086–3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3086-L3103)

`void CDXUTComboBox::OnHotkey()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3088) **if_statement** `if( m_bOpened )`
- [L3089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3089) **return_statement** `return;`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3091) **binary_expression** `m_iSelected == -1`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3091) **if_statement** `if( m_iSelected == -1 )`
- [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3092) **return_statement** `return;`
- [L3094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3094) **call_expression** `m_pDialog->RequestFocus( this )`
- [L3096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3096) **update_expression** `m_iSelected++`
- [L3098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3098) **binary_expression** `m_iSelected >= (int) m_Items.GetSize()`
- [L3098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3098) **call_expression** `m_Items.GetSize()`
- [L3098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3098) **cast_expression** `(int) m_Items.GetSize()`
- [L3098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3098) **if_statement** `if( m_iSelected >= (int) m_Items.GetSize() )`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3099) **assignment_expression** `m_iSelected = 0`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3101) **assignment_expression** `m_iFocused = m_iSelected`
- [L3102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3102) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`


### CDXUTComboBox::Render — [L3107–3250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3107-L3250)

`void CDXUTComboBox::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3109) **init_declarator** `iState = DXUT_STATE_NORMAL`
- [L3111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3111) **if_statement** `if( !m_bOpened )`
- [L3111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3111) **unary_expression** `!m_bOpened`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3112) **assignment_expression** `iState = DXUT_STATE_HIDDEN`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3115) **call_expression** `m_Elements.GetAt( 2 )`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3115) **init_declarator** `* pElement = m_Elements.GetAt( 2 )`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3120) **if_statement** `if( !bSBInit )`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3120) **unary_expression** `!bSBInit`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3123) **call_expression** `m_pDialog->GetManager()`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3123) **call_expression** `m_pDialog->GetManager()->GetFontNode( pElement->iFont )`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3123) **if_statement** `if( m_pDialog->GetManager()->GetFontNode( pElement->iFont )->nHeight )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3124) **binary_expression** `RectHeight( m_rcDropdownText ) / m_pDialog->GetManager()->GetFontNode( pElement->iFont )->nHeight`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3124) **call_expression** `RectHeight( m_rcDropdownText )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3124) **call_expression** `m_ScrollBar.SetPageSize( RectHeight( m_rcDropdownText ) / m_pDialog->GetManager()->GetFontNode( pElement->iFont )->nHeight )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3124) **call_expression** `m_pDialog->GetManager()`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3124) **call_expression** `m_pDialog->GetManager()->GetFontNode( pElement->iFont )`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3126) **call_expression** `RectHeight( m_rcDropdownText )`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3126) **call_expression** `m_ScrollBar.SetPageSize( RectHeight( m_rcDropdownText ) )`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3127) **assignment_expression** `bSBInit = true`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3131) **if_statement** `if( m_bOpened )`
- [L3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3132) **call_expression** `m_ScrollBar.Render( pd3dDevice, fElapsedTime )`
- [L3135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3135) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime )`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3136) **call_expression** `pElement->FontColor.Blend( iState, fElapsedTime )`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3138) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcDropdown )`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3141) **call_expression** `m_Elements.GetAt( 3 )`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3141) **init_declarator** `* pSelectionElement = m_Elements.GetAt( 3 )`
- [L3142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3142) **assignment_expression** `pSelectionElement->TextureColor.Current = pElement->TextureColor.Current`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3143) **assignment_expression** `pSelectionElement->FontColor.Current = pSelectionElement->FontColor.States[ DXUT_STATE_NORMAL ]`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3145) **call_expression** `m_pDialog->GetFont( pElement->iFont )`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3145) **init_declarator** `* pFont = m_pDialog->GetFont( pElement->iFont )`
- [L3146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3146) **if_statement** `if( pFont )`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3148) **init_declarator** `curY = m_rcDropdownText.top`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3149) **call_expression** `RectHeight( m_rcDropdownText )`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3149) **init_declarator** `nRemainingHeight = RectHeight( m_rcDropdownText )`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3152) **binary_expression** `i < m_Items.GetSize()`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3152) **call_expression** `m_Items.GetSize()`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3152) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3152) **for_statement** `for( int i = m_ScrollBar.GetTrackPos(); i < m_Items.GetSize(); i++ )`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3152) **init_declarator** `i = m_ScrollBar.GetTrackPos()`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3152) **update_expression** `i++`
- [L3154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3154) **call_expression** `m_Items.GetAt( i )`
- [L3154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3154) **init_declarator** `* pItem = m_Items.GetAt( i )`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3157) **assignment_expression** `nRemainingHeight -= pFont->nHeight`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3158) **binary_expression** `nRemainingHeight < 0`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3158) **if_statement** `if( nRemainingHeight < 0 )`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3160) **assignment_expression** `pItem->bVisible = false`
- [L3161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3161) **continue_statement** `continue;`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3164) **binary_expression** `curY + pFont->nHeight`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3164) **call_expression** `SetRect( &pItem->rcActive, m_rcDropdownText.left, curY, m_rcDropdownText.right, curY + pFont->nHeight )`
- [L3165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3165) **assignment_expression** `curY += pFont->nHeight`
- [L3171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3171) **assignment_expression** `pItem->bVisible = true`
- [L3173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3173) **if_statement** `if( m_bOpened )`
- [L3175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3175) **binary_expression** `(int)i == m_iFocused`
- [L3175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3175) **cast_expression** `(int)i`
- [L3175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3175) **if_statement** `if( (int)i == m_iFocused )`
- [L3178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3178) **binary_expression** `pItem->rcActive.bottom+2`
- [L3178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3178) **binary_expression** `pItem->rcActive.top-2`
- [L3178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3178) **call_expression** `SetRect( &rc, m_rcDropdown.left, pItem->rcActive.top-2, m_rcDropdown.right, pItem->rcActive.bottom+2 )`
- [L3179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3179) **call_expression** `m_pDialog->DrawSprite( pSelectionElement, &rc )`
- [L3180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3180) **call_expression** `m_pDialog->DrawText( pItem->strText, pSelectionElement, &pItem->rcActive )`
- [L3184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3184) **call_expression** `m_pDialog->DrawText( pItem->strText, pElement, &pItem->rcActive )`
- [L3190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3190) **init_declarator** `nOffsetX = 0`
- [L3191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3191) **init_declarator** `nOffsetY = 0`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3193) **assignment_expression** `iState = DXUT_STATE_NORMAL`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3195) **binary_expression** `m_bVisible == false`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3195) **if_statement** `if( m_bVisible == false )`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3196) **assignment_expression** `iState = DXUT_STATE_HIDDEN`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3197) **binary_expression** `m_bEnabled == false`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3197) **if_statement** `if( m_bEnabled == false )`
- [L3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3198) **assignment_expression** `iState = DXUT_STATE_DISABLED`
- [L3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3199) **if_statement** `if( m_bPressed )`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3201) **assignment_expression** `iState = DXUT_STATE_PRESSED`
- [L3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3203) **assignment_expression** `nOffsetX = 1`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3204) **assignment_expression** `nOffsetY = 2`
- [L3206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3206) **if_statement** `if( m_bMouseOver )`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3208) **assignment_expression** `iState = DXUT_STATE_MOUSEOVER`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3210) **assignment_expression** `nOffsetX = -1`
- [L3211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3211) **assignment_expression** `nOffsetY = -2`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3213) **if_statement** `if( m_bHasFocus )`
- [L3214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3214) **assignment_expression** `iState = DXUT_STATE_FOCUS`
- [L3216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3216) **binary_expression** `iState == DXUT_STATE_PRESSED`
- [L3216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3216) **conditional_expression** `( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L3216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3216) **init_declarator** `fBlendRate = ( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3219) **assignment_expression** `pElement = m_Elements.GetAt( 1 )`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3219) **call_expression** `m_Elements.GetAt( 1 )`
- [L3222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3222) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3224) **init_declarator** `rcWindow = m_rcButton`
- [L3225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3225) **call_expression** `OffsetRect( &rcWindow, nOffsetX, nOffsetY )`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3226) **call_expression** `m_pDialog->DrawSprite( pElement, &rcWindow )`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3228) **if_statement** `if( m_bOpened )`
- [L3229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3229) **assignment_expression** `iState = DXUT_STATE_PRESSED`
- [L3233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3233) **assignment_expression** `pElement = m_Elements.GetAt( 0 )`
- [L3233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3233) **call_expression** `m_Elements.GetAt( 0 )`
- [L3236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3236) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3237) **call_expression** `pElement->FontColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3239) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcText)`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3241) **binary_expression** `m_iSelected < (int) m_Items.GetSize()`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3241) **binary_expression** `m_iSelected >= 0`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3241) **binary_expression** `m_iSelected >= 0 && m_iSelected < (int) m_Items.GetSize()`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3241) **call_expression** `m_Items.GetSize()`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3241) **cast_expression** `(int) m_Items.GetSize()`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3241) **if_statement** `if( m_iSelected >= 0 && m_iSelected < (int) m_Items.GetSize() )`
- [L3243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3243) **call_expression** `m_Items.GetAt( m_iSelected )`
- [L3243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3243) **init_declarator** `* pItem = m_Items.GetAt( m_iSelected )`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3244) **binary_expression** `pItem != NULL`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3244) **if_statement** `if( pItem != NULL )`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3246) **call_expression** `m_pDialog->DrawText( pItem->strText, pElement, &m_rcText )`


### CDXUTComboBox::AddItem — [L3254–3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3254-L3287)

`HRESULT CDXUTComboBox::AddItem( const WCHAR* strText, void* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3257) **binary_expression** `strText== NULL`
- [L3257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3257) **if_statement** `if( strText== NULL )`
- [L3259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3259) **return_statement** `return E_INVALIDARG;`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3263) **init_declarator** `* pItem = new DXUTComboBoxItem`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3263) **new_expression** `new DXUTComboBoxItem`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3264) **binary_expression** `pItem == NULL`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3264) **if_statement** `if( pItem == NULL )`
- [L3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3266) **call_expression** `DXTRACE_ERR_MSGBOX( "<string>", E_OUTOFMEMORY )`
- [L3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3266) **return_statement** `return DXTRACE_ERR_MSGBOX( "<string>", E_OUTOFMEMORY );`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3269) **call_expression** `ZeroMemory( pItem, sizeof(DXUTComboBoxItem) )`
- [L3269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3269) **sizeof_expression** `sizeof(DXUTComboBoxItem)`
- [L3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3270) **call_expression** `StringCchCopyW( pItem->strText, 256, strText )`
- [L3271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3271) **assignment_expression** `pItem->pData = pData`
- [L3273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3273) **call_expression** `m_Items.Add( pItem )`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3276) **call_expression** `m_Items.GetSize()`
- [L3276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3276) **call_expression** `m_ScrollBar.SetTrackRange( 0, m_Items.GetSize() )`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3279) **binary_expression** `GetNumItems() == 1`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3279) **call_expression** `GetNumItems()`
- [L3279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3279) **if_statement** `if( GetNumItems() == 1 )`
- [L3281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3281) **assignment_expression** `m_iSelected = 0`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3282) **assignment_expression** `m_iFocused = 0`
- [L3283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3283) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, false, this )`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3286) **return_statement** `return S_OK;`


### CDXUTComboBox::RemoveItem — [L3291–3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3291-L3299)

`void CDXUTComboBox::RemoveItem( UINT index )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3293) **call_expression** `m_Items.GetAt( index )`
- [L3293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3293) **init_declarator** `* pItem = m_Items.GetAt( index )`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3294) **call_expression** `SAFE_DELETE( pItem )`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3295) **call_expression** `m_Items.Remove( index )`
- [L3296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3296) **call_expression** `m_Items.GetSize()`
- [L3296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3296) **call_expression** `m_ScrollBar.SetTrackRange( 0, m_Items.GetSize() )`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3297) **binary_expression** `m_iSelected >= m_Items.GetSize()`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3297) **call_expression** `m_Items.GetSize()`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3297) **if_statement** `if( m_iSelected >= m_Items.GetSize() )`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3298) **assignment_expression** `m_iSelected = m_Items.GetSize() - 1`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3298) **binary_expression** `m_Items.GetSize() - 1`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3298) **call_expression** `m_Items.GetSize()`


### CDXUTComboBox::RemoveAllItems — [L3303–3314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3303-L3314)

`void CDXUTComboBox::RemoveAllItems()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3305) **binary_expression** `i < m_Items.GetSize()`
- [L3305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3305) **call_expression** `m_Items.GetSize()`
- [L3305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3305) **for_statement** `for( int i=0; i < m_Items.GetSize(); i++ )`
- [L3305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3305) **init_declarator** `i=0`
- [L3305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3305) **update_expression** `i++`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3307) **call_expression** `m_Items.GetAt( i )`
- [L3307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3307) **init_declarator** `* pItem = m_Items.GetAt( i )`
- [L3308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3308) **call_expression** `SAFE_DELETE( pItem )`
- [L3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3311) **call_expression** `m_Items.RemoveAll()`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3312) **call_expression** `m_ScrollBar.SetTrackRange( 0, 1 )`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3313) **assignment_expression** `m_iFocused = m_iSelected = -1`
- [L3313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3313) **assignment_expression** `m_iSelected = -1`


### CDXUTComboBox::ContainsItem — [L3319–3322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3319-L3322)

`bool CDXUTComboBox::ContainsItem( const WCHAR* strText, UINT iStart )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3321) **binary_expression** `-1 != FindItem( strText, iStart )`
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3321) **call_expression** `FindItem( strText, iStart )`
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3321) **return_statement** `return ( -1 != FindItem( strText, iStart ) );`


### CDXUTComboBox::FindItem — [L3326–3342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3326-L3342)

`int CDXUTComboBox::FindItem( const WCHAR* strText, UINT iStart )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3328) **binary_expression** `strText == NULL`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3328) **if_statement** `if( strText == NULL )`
- [L3329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3329) **return_statement** `return -1;`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3331) **binary_expression** `i < m_Items.GetSize()`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3331) **call_expression** `m_Items.GetSize()`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3331) **for_statement** `for( int i = iStart; i < m_Items.GetSize(); i++ )`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3331) **init_declarator** `i = iStart`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3331) **update_expression** `i++`
- [L3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3333) **call_expression** `m_Items.GetAt(i)`
- [L3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3333) **init_declarator** `* pItem = m_Items.GetAt(i)`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3335) **binary_expression** `0 == wcscmp( pItem->strText, strText )`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3335) **call_expression** `wcscmp( pItem->strText, strText )`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3335) **if_statement** `if( 0 == wcscmp( pItem->strText, strText ) )`
- [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3337) **return_statement** `return i;`
- [L3341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3341) **return_statement** `return -1;`


### CDXUTComboBox::GetSelectedData — [L3346–3353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3346-L3353)

`void* CDXUTComboBox::GetSelectedData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3348) **binary_expression** `m_iSelected < 0`
- [L3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3348) **if_statement** `if( m_iSelected < 0 )`
- [L3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3349) **return_statement** `return NULL;`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3351) **call_expression** `m_Items.GetAt( m_iSelected )`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3351) **init_declarator** `* pItem = m_Items.GetAt( m_iSelected )`
- [L3352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3352) **return_statement** `return pItem->pData;`


### CDXUTComboBox::GetSelectedItem — [L3357–3363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3357-L3363)

`DXUTComboBoxItem* CDXUTComboBox::GetSelectedItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3359) **binary_expression** `m_iSelected < 0`
- [L3359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3359) **if_statement** `if( m_iSelected < 0 )`
- [L3360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3360) **return_statement** `return NULL;`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3362) **call_expression** `m_Items.GetAt( m_iSelected )`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3362) **return_statement** `return m_Items.GetAt( m_iSelected );`


### CDXUTComboBox::GetItemData — [L3367–3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3367-L3383)

`void* CDXUTComboBox::GetItemData( const WCHAR* strText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3369) **call_expression** `FindItem( strText )`
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3369) **init_declarator** `index = FindItem( strText )`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3370) **binary_expression** `index == -1`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3370) **if_statement** `if( index == -1 )`
- [L3372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3372) **return_statement** `return NULL;`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3375) **call_expression** `m_Items.GetAt(index)`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3375) **init_declarator** `* pItem = m_Items.GetAt(index)`
- [L3376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3376) **binary_expression** `pItem == NULL`
- [L3376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3376) **if_statement** `if( pItem == NULL )`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3378) **call_expression** `DXTRACE_ERR( "<string>", E_FAIL )`
- [L3379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3379) **return_statement** `return NULL;`
- [L3382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3382) **return_statement** `return pItem->pData;`


### CDXUTComboBox::GetItemData — [L3387–3393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3387-L3393)

`void* CDXUTComboBox::GetItemData( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3389) **binary_expression** `nIndex < 0`
- [L3389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3389) **binary_expression** `nIndex < 0 \|\| nIndex >= m_Items.GetSize()`
- [L3389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3389) **binary_expression** `nIndex >= m_Items.GetSize()`
- [L3389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3389) **call_expression** `m_Items.GetSize()`
- [L3389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3389) **if_statement** `if( nIndex < 0 \|\| nIndex >= m_Items.GetSize() )`
- [L3390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3390) **return_statement** `return NULL;`
- [L3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3392) **call_expression** `m_Items.GetAt( nIndex )`
- [L3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3392) **return_statement** `return m_Items.GetAt( nIndex )->pData;`


### CDXUTComboBox::SetSelectedByIndex — [L3397–3406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3397-L3406)

`HRESULT CDXUTComboBox::SetSelectedByIndex( UINT index )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3399) **binary_expression** `index >= GetNumItems()`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3399) **call_expression** `GetNumItems()`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3399) **if_statement** `if( index >= GetNumItems() )`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3400) **return_statement** `return E_INVALIDARG;`
- [L3402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3402) **assignment_expression** `m_iFocused = m_iSelected = index`
- [L3402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3402) **assignment_expression** `m_iSelected = index`
- [L3403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3403) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, false, this )`
- [L3405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3405) **return_statement** `return S_OK;`


### CDXUTComboBox::SetSelectedByText — [L3411–3424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3411-L3424)

`HRESULT CDXUTComboBox::SetSelectedByText( const WCHAR* strText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3413) **binary_expression** `strText == NULL`
- [L3413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3413) **if_statement** `if( strText == NULL )`
- [L3414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3414) **return_statement** `return E_INVALIDARG;`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3416) **call_expression** `FindItem( strText )`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3416) **init_declarator** `index = FindItem( strText )`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3417) **binary_expression** `index == -1`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3417) **if_statement** `if( index == -1 )`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3418) **return_statement** `return E_FAIL;`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3420) **assignment_expression** `m_iFocused = m_iSelected = index`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3420) **assignment_expression** `m_iSelected = index`
- [L3421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3421) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, false, this )`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3423) **return_statement** `return S_OK;`


### CDXUTComboBox::SetSelectedByData — [L3429–3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3429-L3444)

`HRESULT CDXUTComboBox::SetSelectedByData( void* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3431) **binary_expression** `i < m_Items.GetSize()`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3431) **call_expression** `m_Items.GetSize()`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3431) **for_statement** `for( int i=0; i < m_Items.GetSize(); i++ )`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3431) **init_declarator** `i=0`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3431) **update_expression** `i++`
- [L3433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3433) **call_expression** `m_Items.GetAt(i)`
- [L3433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3433) **init_declarator** `* pItem = m_Items.GetAt(i)`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3435) **binary_expression** `pItem->pData == pData`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3435) **if_statement** `if( pItem->pData == pData )`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3437) **assignment_expression** `m_iFocused = m_iSelected = i`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3437) **assignment_expression** `m_iSelected = i`
- [L3438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3438) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, false, this )`
- [L3439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3439) **return_statement** `return S_OK;`
- [L3443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3443) **return_statement** `return E_FAIL;`


### CDXUTSlider::CDXUTSlider — [L3449–3459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3449-L3459)

`CDXUTSlider::CDXUTSlider( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3451) **assignment_expression** `m_Type = DXUT_CONTROL_SLIDER`
- [L3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3452) **assignment_expression** `m_pDialog = pDialog`
- [L3454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3454) **assignment_expression** `m_nMin = 0`
- [L3455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3455) **assignment_expression** `m_nMax = 100`
- [L3456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3456) **assignment_expression** `m_nValue = 50`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3458) **assignment_expression** `m_bPressed = false`


### CDXUTSlider::ContainsPoint — [L3463–3467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3463-L3467)

`BOOL CDXUTSlider::ContainsPoint( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3465) **call_expression** `PtInRect( &m_rcBoundingBox, pt )`
- [L3465–3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3465-L3466) **binary_expression** `PtInRect( &m_rcBoundingBox, pt ) \|\| PtInRect( &m_rcButton, pt )`
- [L3465–3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3465-L3466) **return_statement** `return ( PtInRect( &m_rcBoundingBox, pt ) \|\| PtInRect( &m_rcButton, pt ) );`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3466) **call_expression** `PtInRect( &m_rcButton, pt )`


### CDXUTSlider::UpdateRects — [L3471–3481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3471-L3481)

`void CDXUTSlider::UpdateRects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3473) **call_expression** `CDXUTControl::UpdateRects()`
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3475) **assignment_expression** `m_rcButton = m_rcBoundingBox`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3476) **assignment_expression** `m_rcButton.right = m_rcButton.left + RectHeight( m_rcButton )`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3476) **binary_expression** `m_rcButton.left + RectHeight( m_rcButton )`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3476) **call_expression** `RectHeight( m_rcButton )`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3477) **binary_expression** `-RectWidth( m_rcButton )/2`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3477) **call_expression** `OffsetRect( &m_rcButton, -RectWidth( m_rcButton )/2, 0 )`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3477) **call_expression** `RectWidth( m_rcButton )`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3477) **unary_expression** `-RectWidth( m_rcButton )`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **assignment_expression** `m_nButtonX = (int) ( (m_nValue - m_nMin) * (float)RectWidth( m_rcBoundingBox ) / (m_nMax - m_nMin) )`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **binary_expression** `(m_nValue - m_nMin) * (float)RectWidth( m_rcBoundingBox )`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **binary_expression** `(m_nValue - m_nMin) * (float)RectWidth( m_rcBoundingBox ) / (m_nMax - m_nMin)`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **binary_expression** `m_nMax - m_nMin`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **binary_expression** `m_nValue - m_nMin`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **call_expression** `RectWidth( m_rcBoundingBox )`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **cast_expression** `(float)RectWidth( m_rcBoundingBox )`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3479) **cast_expression** `(int) ( (m_nValue - m_nMin) * (float)RectWidth( m_rcBoundingBox ) / (m_nMax - m_nMin) )`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3480) **call_expression** `OffsetRect( &m_rcButton, m_nButtonX, 0 )`


### CDXUTSlider::ValueFromPos — [L3483–3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3483-L3487)

`int CDXUTSlider::ValueFromPos( int x )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3485) **binary_expression** `(float)(m_nMax - m_nMin) / RectWidth( m_rcBoundingBox )`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3485) **binary_expression** `m_nMax - m_nMin`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3485) **call_expression** `RectWidth( m_rcBoundingBox )`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3485) **cast_expression** `(float)(m_nMax - m_nMin)`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3485) **init_declarator** `fValuePerPixel = (float)(m_nMax - m_nMin) / RectWidth( m_rcBoundingBox )`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3486) **binary_expression** `0.5f + m_nMin`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3486) **binary_expression** `0.5f + m_nMin + fValuePerPixel * (x - m_rcBoundingBox.left)`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3486) **binary_expression** `fValuePerPixel * (x - m_rcBoundingBox.left)`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3486) **binary_expression** `x - m_rcBoundingBox.left`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3486) **cast_expression** `(int) (0.5f + m_nMin + fValuePerPixel * (x - m_rcBoundingBox.left))`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3486) **return_statement** `return (int) (0.5f + m_nMin + fValuePerPixel * (x - m_rcBoundingBox.left)) ;`


### CDXUTSlider::HandleKeyboard — [L3490–3527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3490-L3527)

`bool CDXUTSlider::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3492) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3492) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3492) **unary_expression** `!m_bEnabled`
- [L3492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3492) **unary_expression** `!m_bVisible`
- [L3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3493) **return_statement** `return false;`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3495) **switch_statement** `switch( uMsg )`
- [L3497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3497) **case_statement** `case WM_KEYDOWN`
- [L3499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3499) **switch_statement** `switch( wParam )`
- [L3501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3501) **case_statement** `case VK_HOME`
- [L3502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3502) **call_expression** `SetValueInternal( m_nMin, true )`
- [L3503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3503) **return_statement** `return true;`
- [L3505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3505) **case_statement** `case VK_END`
- [L3506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3506) **call_expression** `SetValueInternal( m_nMax, true )`
- [L3507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3507) **return_statement** `return true;`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3509) **case_statement** `case VK_PRIOR`
- [L3510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3510) **case_statement** `case VK_LEFT`
- [L3511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3511) **case_statement** `case VK_DOWN`
- [L3512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3512) **binary_expression** `m_nValue - 1`
- [L3512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3512) **call_expression** `SetValueInternal( m_nValue - 1, true )`
- [L3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3513) **return_statement** `return true;`
- [L3515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3515) **case_statement** `case VK_NEXT`
- [L3516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3516) **case_statement** `case VK_RIGHT`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3517) **case_statement** `case VK_UP`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3518) **binary_expression** `m_nValue + 1`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3518) **call_expression** `SetValueInternal( m_nValue + 1, true )`
- [L3519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3519) **return_statement** `return true;`
- [L3521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3521) **break_statement** `break;`
- [L3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3526) **return_statement** `return false;`


### CDXUTSlider::HandleMouse — [L3531–3611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3531-L3611)

`bool CDXUTSlider::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3533) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3533) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3533) **unary_expression** `!m_bEnabled`
- [L3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3533) **unary_expression** `!m_bVisible`
- [L3534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3534) **return_statement** `return false;`
- [L3536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3536) **switch_statement** `switch( uMsg )`
- [L3538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3538) **case_statement** `case WM_LBUTTONDOWN`
- [L3539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3539) **case_statement** `case WM_LBUTTONDBLCLK`
- [L3541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3541) **call_expression** `PtInRect( &m_rcButton, pt )`
- [L3541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3541) **if_statement** `if( PtInRect( &m_rcButton, pt ) )`
- [L3544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3544) **assignment_expression** `m_bPressed = true`
- [L3545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3545) **call_expression** `DXUTGetHWND()`
- [L3545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3545) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L3547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3547) **assignment_expression** `m_nDragX = pt.x`
- [L3549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3549) **assignment_expression** `m_nDragOffset = m_nButtonX - m_nDragX`
- [L3549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3549) **binary_expression** `m_nButtonX - m_nDragX`
- [L3553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3553) **if_statement** `if( !m_bHasFocus )`
- [L3553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3553) **unary_expression** `!m_bHasFocus`
- [L3554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3554) **call_expression** `m_pDialog->RequestFocus( this )`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3556) **return_statement** `return true;`
- [L3559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3559) **call_expression** `PtInRect( &m_rcBoundingBox, pt )`
- [L3559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3559) **if_statement** `if( PtInRect( &m_rcBoundingBox, pt ) )`
- [L3561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3561) **assignment_expression** `m_nDragX = pt.x`
- [L3562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3562) **assignment_expression** `m_nDragOffset = 0`
- [L3563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3563) **assignment_expression** `m_bPressed = true`
- [L3565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3565) **if_statement** `if( !m_bHasFocus )`
- [L3565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3565) **unary_expression** `!m_bHasFocus`
- [L3566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3566) **call_expression** `m_pDialog->RequestFocus( this )`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3568) **binary_expression** `m_nButtonX + m_x`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3568) **binary_expression** `pt.x > m_nButtonX + m_x`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3568) **if_statement** `if( pt.x > m_nButtonX + m_x )`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3570) **binary_expression** `m_nValue + 1`
- [L3570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3570) **call_expression** `SetValueInternal( m_nValue + 1, true )`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3571) **return_statement** `return true;`
- [L3574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3574) **binary_expression** `m_nButtonX + m_x`
- [L3574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3574) **binary_expression** `pt.x < m_nButtonX + m_x`
- [L3574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3574) **if_statement** `if( pt.x < m_nButtonX + m_x )`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3576) **binary_expression** `m_nValue - 1`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3576) **call_expression** `SetValueInternal( m_nValue - 1, true )`
- [L3577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3577) **return_statement** `return true;`
- [L3581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3581) **break_statement** `break;`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3584) **case_statement** `case WM_LBUTTONUP`
- [L3586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3586) **if_statement** `if( m_bPressed )`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3588) **assignment_expression** `m_bPressed = false`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3589) **call_expression** `ReleaseCapture()`
- [L3590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3590) **call_expression** `m_pDialog->SendEvent( EVENT_SLIDER_VALUE_CHANGED, true, this )`
- [L3592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3592) **return_statement** `return true;`
- [L3595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3595) **break_statement** `break;`
- [L3598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3598) **case_statement** `case WM_MOUSEMOVE`
- [L3600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3600) **if_statement** `if( m_bPressed )`
- [L3602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3602) **binary_expression** `m_x + pt.x`
- [L3602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3602) **binary_expression** `m_x + pt.x + m_nDragOffset`
- [L3602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3602) **call_expression** `SetValueInternal( ValueFromPos( m_x + pt.x + m_nDragOffset ), true )`
- [L3602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3602) **call_expression** `ValueFromPos( m_x + pt.x + m_nDragOffset )`
- [L3603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3603) **return_statement** `return true;`
- [L3606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3606) **break_statement** `break;`
- [L3610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3610) **return_statement** `return false;`


### CDXUTSlider::SetRange — [L3615–3621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3615-L3621)

`void CDXUTSlider::SetRange( int nMin, int nMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3617) **assignment_expression** `m_nMin = nMin`
- [L3618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3618) **assignment_expression** `m_nMax = nMax`
- [L3620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3620) **call_expression** `SetValueInternal( m_nValue, false )`


### CDXUTSlider::SetValueInternal — [L3625–3638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3625-L3638)

`void CDXUTSlider::SetValueInternal( int nValue, bool bFromInput )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3628) **assignment_expression** `nValue = __max( m_nMin, nValue )`
- [L3628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3628) **call_expression** `__max( m_nMin, nValue )`
- [L3629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3629) **assignment_expression** `nValue = __min( m_nMax, nValue )`
- [L3629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3629) **call_expression** `__min( m_nMax, nValue )`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3631) **binary_expression** `nValue == m_nValue`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3631) **if_statement** `if( nValue == m_nValue )`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3632) **return_statement** `return;`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3634) **assignment_expression** `m_nValue = nValue`
- [L3635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3635) **call_expression** `UpdateRects()`
- [L3637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3637) **call_expression** `m_pDialog->SendEvent( EVENT_SLIDER_VALUE_CHANGED, bFromInput, this )`


### CDXUTSlider::Render — [L3642–3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3642-L3690)

`void CDXUTSlider::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3644) **init_declarator** `nOffsetX = 0`
- [L3645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3645) **init_declarator** `nOffsetY = 0`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3647) **init_declarator** `iState = DXUT_STATE_NORMAL`
- [L3649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3649) **binary_expression** `m_bVisible == false`
- [L3649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3649) **if_statement** `if( m_bVisible == false )`
- [L3651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3651) **assignment_expression** `iState = DXUT_STATE_HIDDEN`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3653) **binary_expression** `m_bEnabled == false`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3653) **if_statement** `if( m_bEnabled == false )`
- [L3655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3655) **assignment_expression** `iState = DXUT_STATE_DISABLED`
- [L3657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3657) **if_statement** `if( m_bPressed )`
- [L3659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3659) **assignment_expression** `iState = DXUT_STATE_PRESSED`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3661) **assignment_expression** `nOffsetX = 1`
- [L3662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3662) **assignment_expression** `nOffsetY = 2`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3664) **if_statement** `if( m_bMouseOver )`
- [L3666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3666) **assignment_expression** `iState = DXUT_STATE_MOUSEOVER`
- [L3668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3668) **assignment_expression** `nOffsetX = -1`
- [L3669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3669) **assignment_expression** `nOffsetY = -2`
- [L3671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3671) **if_statement** `if( m_bHasFocus )`
- [L3673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3673) **assignment_expression** `iState = DXUT_STATE_FOCUS`
- [L3676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3676) **binary_expression** `iState == DXUT_STATE_PRESSED`
- [L3676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3676) **conditional_expression** `( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L3676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3676) **init_declarator** `fBlendRate = ( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L3678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3678) **call_expression** `m_Elements.GetAt( 0 )`
- [L3678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3678) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L3681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3681) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L3682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3682) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcBoundingBox )`
- [L3685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3685) **assignment_expression** `pElement = m_Elements.GetAt( 1 )`
- [L3685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3685) **call_expression** `m_Elements.GetAt( 1 )`
- [L3688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3688) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L3689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3689) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcButton )`


### CDXUTScrollBar::CDXUTScrollBar — [L3698–3715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3698-L3715)

`CDXUTScrollBar::CDXUTScrollBar( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3700) **assignment_expression** `m_Type = DXUT_CONTROL_SCROLLBAR`
- [L3701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3701) **assignment_expression** `m_pDialog = pDialog`
- [L3703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3703) **assignment_expression** `m_bShowThumb = true`
- [L3705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3705) **call_expression** `SetRect( &m_rcUpButton, 0, 0, 0, 0 )`
- [L3706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3706) **call_expression** `SetRect( &m_rcDownButton, 0, 0, 0, 0 )`
- [L3707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3707) **call_expression** `SetRect( &m_rcTrack, 0, 0, 0, 0 )`
- [L3708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3708) **call_expression** `SetRect( &m_rcThumb, 0, 0, 0, 0 )`
- [L3709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3709) **assignment_expression** `m_nPosition = 0`
- [L3710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3710) **assignment_expression** `m_nPageSize = 1`
- [L3711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3711) **assignment_expression** `m_nStart = 0`
- [L3712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3712) **assignment_expression** `m_nEnd = 1`
- [L3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3713) **assignment_expression** `m_Arrow = CLEAR`
- [L3714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3714) **assignment_expression** `m_dArrowTS = 0.0`


### CDXUTScrollBar::~CDXUTScrollBar — [L3719–3721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3719-L3721)

`CDXUTScrollBar::~CDXUTScrollBar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CDXUTScrollBar::UpdateRects — [L3725–3741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3725-L3741)

`void CDXUTScrollBar::UpdateRects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3727) **call_expression** `CDXUTControl::UpdateRects()`
- [L3731–3732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3731-L3732) **call_expression** `SetRect( &m_rcUpButton, m_rcBoundingBox.left, m_rcBoundingBox.top, m_rcBoundingBox.right, m_rcBoundingBox.top + RectWidth( m_rcBoundingBox ) )`
- [L3732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3732) **binary_expression** `m_rcBoundingBox.top + RectWidth( m_rcBoundingBox )`
- [L3732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3732) **call_expression** `RectWidth( m_rcBoundingBox )`
- [L3733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3733) **binary_expression** `m_rcBoundingBox.bottom - RectWidth( m_rcBoundingBox )`
- [L3733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3733) **call_expression** `RectWidth( m_rcBoundingBox )`
- [L3733–3734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3733-L3734) **call_expression** `SetRect( &m_rcDownButton, m_rcBoundingBox.left, m_rcBoundingBox.bottom - RectWidth( m_rcBoundingBox ), m_rcBoundingBox.right, m_rcBoundingBox.bottom )`
- [L3735–3736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3735-L3736) **call_expression** `SetRect( &m_rcTrack, m_rcUpButton.left, m_rcUpButton.bottom, m_rcDownButton.right, m_rcDownButton.top )`
- [L3737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3737) **assignment_expression** `m_rcThumb.left = m_rcUpButton.left`
- [L3738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3738) **assignment_expression** `m_rcThumb.right = m_rcUpButton.right`
- [L3740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3740) **call_expression** `UpdateThumbRect()`


### CDXUTScrollBar::UpdateThumbRect — [L3746–3764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3746-L3764)

`void CDXUTScrollBar::UpdateThumbRect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3748) **binary_expression** `m_nEnd - m_nStart`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3748) **binary_expression** `m_nEnd - m_nStart > m_nPageSize`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3748) **if_statement** `if( m_nEnd - m_nStart > m_nPageSize )`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3750) **binary_expression** `RectHeight( m_rcTrack ) * m_nPageSize`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3750) **binary_expression** `RectHeight( m_rcTrack ) * m_nPageSize / ( m_nEnd - m_nStart )`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3750) **binary_expression** `m_nEnd - m_nStart`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3750) **call_expression** `RectHeight( m_rcTrack )`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3750) **call_expression** `__max( RectHeight( m_rcTrack ) * m_nPageSize / ( m_nEnd - m_nStart ), SCROLLBAR_MINTHUMBSIZE )`
- [L3750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3750) **init_declarator** `nThumbHeight = __max( RectHeight( m_rcTrack ) * m_nPageSize / ( m_nEnd - m_nStart ), SCROLLBAR_MINTHUMBSIZE )`
- [L3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3751) **binary_expression** `m_nEnd - m_nStart`
- [L3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3751) **binary_expression** `m_nEnd - m_nStart - m_nPageSize`
- [L3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3751) **init_declarator** `nMaxPosition = m_nEnd - m_nStart - m_nPageSize`
- [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3752) **binary_expression** `( m_nPosition - m_nStart ) * ( RectHeight( m_rcTrack ) - nThumbHeight )`
- [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3752) **binary_expression** `RectHeight( m_rcTrack ) - nThumbHeight`
- [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3752) **binary_expression** `m_nPosition - m_nStart`
- [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3752) **call_expression** `RectHeight( m_rcTrack )`
- [L3752–3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3752-L3753) **assignment_expression** `m_rcThumb.top = m_rcTrack.top + ( m_nPosition - m_nStart ) * ( RectHeight( m_rcTrack ) - nThumbHeight ) / nMaxPosition`
- [L3752–3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3752-L3753) **binary_expression** `( m_nPosition - m_nStart ) * ( RectHeight( m_rcTrack ) - nThumbHeight ) / nMaxPosition`
- [L3752–3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3752-L3753) **binary_expression** `m_rcTrack.top + ( m_nPosition - m_nStart ) * ( RectHeight( m_rcTrack ) - nThumbHeight ) / nMaxPosition`
- [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3754) **assignment_expression** `m_rcThumb.bottom = m_rcThumb.top + nThumbHeight`
- [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3754) **binary_expression** `m_rcThumb.top + nThumbHeight`
- [L3755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3755) **assignment_expression** `m_bShowThumb = true`
- [L3761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3761) **assignment_expression** `m_rcThumb.bottom = m_rcThumb.top`
- [L3762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3762) **assignment_expression** `m_bShowThumb = false`


### CDXUTScrollBar::Scroll — [L3770–3780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3770-L3780)

`void CDXUTScrollBar::Scroll( int nDelta )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3773) **assignment_expression** `m_nPosition += nDelta`
- [L3776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3776) **call_expression** `Cap()`
- [L3779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3779) **call_expression** `UpdateThumbRect()`


### CDXUTScrollBar::ShowItem — [L3784–3803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3784-L3803)

`void CDXUTScrollBar::ShowItem( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3788) **binary_expression** `nIndex < 0`
- [L3788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3788) **if_statement** `if( nIndex < 0 )`
- [L3789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3789) **assignment_expression** `nIndex = 0`
- [L3791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3791) **binary_expression** `nIndex >= m_nEnd`
- [L3791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3791) **if_statement** `if( nIndex >= m_nEnd )`
- [L3792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3792) **assignment_expression** `nIndex = m_nEnd - 1`
- [L3792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3792) **binary_expression** `m_nEnd - 1`
- [L3796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3796) **binary_expression** `m_nPosition > nIndex`
- [L3796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3796) **if_statement** `if( m_nPosition > nIndex )`
- [L3797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3797) **assignment_expression** `m_nPosition = nIndex`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3799) **binary_expression** `m_nPosition + m_nPageSize`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3799) **binary_expression** `m_nPosition + m_nPageSize <= nIndex`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3799) **if_statement** `if( m_nPosition + m_nPageSize <= nIndex )`
- [L3800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3800) **assignment_expression** `m_nPosition = nIndex - m_nPageSize + 1`
- [L3800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3800) **binary_expression** `nIndex - m_nPageSize`
- [L3800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3800) **binary_expression** `nIndex - m_nPageSize + 1`
- [L3802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3802) **call_expression** `UpdateThumbRect()`


### CDXUTScrollBar::HandleKeyboard — [L3807–3810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3807-L3810)

`bool CDXUTScrollBar::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3809) **return_statement** `return false;`


### CDXUTScrollBar::HandleMouse — [L3814–3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3814-L3923)

`bool CDXUTScrollBar::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3819) **assignment_expression** `m_LastMouse = pt`
- [L3820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3820) **switch_statement** `switch( uMsg )`
- [L3822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3822) **case_statement** `case WM_LBUTTONDOWN`
- [L3823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3823) **case_statement** `case WM_LBUTTONDBLCLK`
- [L3827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3827) **call_expression** `PtInRect( &m_rcUpButton, pt )`
- [L3827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3827) **if_statement** `if( PtInRect( &m_rcUpButton, pt ) )`
- [L3829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3829) **call_expression** `DXUTGetHWND()`
- [L3829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3829) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L3830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3830) **binary_expression** `m_nPosition > m_nStart`
- [L3830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3830) **if_statement** `if( m_nPosition > m_nStart )`
- [L3831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3831) **update_expression** `--m_nPosition`
- [L3832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3832) **call_expression** `UpdateThumbRect()`
- [L3833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3833) **assignment_expression** `m_Arrow = CLICKED_UP`
- [L3834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3834) **assignment_expression** `m_dArrowTS = DXUTGetTime()`
- [L3834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3834) **call_expression** `DXUTGetTime()`
- [L3835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3835) **return_statement** `return true;`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3840) **call_expression** `PtInRect( &m_rcDownButton, pt )`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3840) **if_statement** `if( PtInRect( &m_rcDownButton, pt ) )`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3842) **call_expression** `DXUTGetHWND()`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3842) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3843) **binary_expression** `m_nPosition + m_nPageSize`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3843) **binary_expression** `m_nPosition + m_nPageSize < m_nEnd`
- [L3843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3843) **if_statement** `if( m_nPosition + m_nPageSize < m_nEnd )`
- [L3844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3844) **update_expression** `++m_nPosition`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3845) **call_expression** `UpdateThumbRect()`
- [L3846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3846) **assignment_expression** `m_Arrow = CLICKED_DOWN`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3847) **assignment_expression** `m_dArrowTS = DXUTGetTime()`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3847) **call_expression** `DXUTGetTime()`
- [L3848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3848) **return_statement** `return true;`
- [L3853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3853) **call_expression** `PtInRect( &m_rcThumb, pt )`
- [L3853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3853) **if_statement** `if( PtInRect( &m_rcThumb, pt ) )`
- [L3855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3855) **call_expression** `DXUTGetHWND()`
- [L3855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3855) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L3856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3856) **assignment_expression** `bDrag = true`
- [L3857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3857) **assignment_expression** `ThumbOffsetY = pt.y - m_rcThumb.top`
- [L3857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3857) **binary_expression** `pt.y - m_rcThumb.top`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3858) **return_statement** `return true;`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3863) **binary_expression** `m_rcThumb.left <= pt.x`
- [L3863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3863) **if_statement** `if( m_rcThumb.left <= pt.x && m_rcThumb.right > pt.x )`
- [L3863–3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3863-L3864) **binary_expression** `m_rcThumb.left <= pt.x && m_rcThumb.right > pt.x`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3864) **binary_expression** `m_rcThumb.right > pt.x`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3866) **call_expression** `DXUTGetHWND()`
- [L3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3866) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L3867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3867) **binary_expression** `m_rcThumb.top > pt.y`
- [L3867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3867) **if_statement** `if( m_rcThumb.top > pt.y && m_rcTrack.top <= pt.y )`
- [L3867–3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3867-L3868) **binary_expression** `m_rcThumb.top > pt.y && m_rcTrack.top <= pt.y`
- [L3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3868) **binary_expression** `m_rcTrack.top <= pt.y`
- [L3870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3870) **binary_expression** `m_nPageSize - 1`
- [L3870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3870) **call_expression** `Scroll( -( m_nPageSize - 1 ) )`
- [L3870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3870) **unary_expression** `-( m_nPageSize - 1 )`
- [L3871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3871) **return_statement** `return true;`
- [L3873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3873) **binary_expression** `m_rcThumb.bottom <= pt.y`
- [L3873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3873) **if_statement** `if( m_rcThumb.bottom <= pt.y && m_rcTrack.bottom > pt.y )`
- [L3873–3874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3873-L3874) **binary_expression** `m_rcThumb.bottom <= pt.y && m_rcTrack.bottom > pt.y`
- [L3874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3874) **binary_expression** `m_rcTrack.bottom > pt.y`
- [L3876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3876) **binary_expression** `m_nPageSize - 1`
- [L3876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3876) **call_expression** `Scroll( m_nPageSize - 1 )`
- [L3877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3877) **return_statement** `return true;`
- [L3881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3881) **break_statement** `break;`
- [L3884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3884) **case_statement** `case WM_LBUTTONUP`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3886) **assignment_expression** `bDrag = false`
- [L3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3887) **call_expression** `ReleaseCapture()`
- [L3888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3888) **call_expression** `UpdateThumbRect()`
- [L3889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3889) **assignment_expression** `m_Arrow = CLEAR`
- [L3890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3890) **break_statement** `break;`
- [L3893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3893) **case_statement** `case WM_MOUSEMOVE`
- [L3895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3895) **if_statement** `if( bDrag )`
- [L3897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3897) **assignment_expression** `m_rcThumb.bottom += pt.y - ThumbOffsetY - m_rcThumb.top`
- [L3897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3897) **binary_expression** `pt.y - ThumbOffsetY`
- [L3897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3897) **binary_expression** `pt.y - ThumbOffsetY - m_rcThumb.top`
- [L3898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3898) **assignment_expression** `m_rcThumb.top = pt.y - ThumbOffsetY`
- [L3898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3898) **binary_expression** `pt.y - ThumbOffsetY`
- [L3899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3899) **binary_expression** `m_rcThumb.top < m_rcTrack.top`
- [L3899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3899) **if_statement** `if( m_rcThumb.top < m_rcTrack.top )`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3900) **binary_expression** `m_rcTrack.top - m_rcThumb.top`
- [L3900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3900) **call_expression** `OffsetRect( &m_rcThumb, 0, m_rcTrack.top - m_rcThumb.top )`
- [L3902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3902) **binary_expression** `m_rcThumb.bottom > m_rcTrack.bottom`
- [L3902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3902) **if_statement** `if( m_rcThumb.bottom > m_rcTrack.bottom )`
- [L3903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3903) **binary_expression** `m_rcTrack.bottom - m_rcThumb.bottom`
- [L3903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3903) **call_expression** `OffsetRect( &m_rcThumb, 0, m_rcTrack.bottom - m_rcThumb.bottom )`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3907) **binary_expression** `m_nEnd - m_nStart`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3907) **binary_expression** `m_nEnd - m_nStart - m_nPageSize`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3907) **init_declarator** `nMaxFirstItem = m_nEnd - m_nStart - m_nPageSize`
- [L3908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3908) **binary_expression** `RectHeight( m_rcTrack ) - RectHeight( m_rcThumb )`
- [L3908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3908) **call_expression** `RectHeight( m_rcThumb )`
- [L3908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3908) **call_expression** `RectHeight( m_rcTrack )`
- [L3908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3908) **init_declarator** `nMaxThumb = RectHeight( m_rcTrack ) - RectHeight( m_rcThumb )`
- [L3910–3913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3910-L3913) **assignment_expression** `m_nPosition = m_nStart + ( m_rcThumb.top - m_rcTrack.top + nMaxThumb / ( nMaxFirstItem * 2 ) ) * // Shift by half a row to avoid last row covered by only one pixel nMaxFirstItem / nMaxThumb`
- [L3910–3913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3910-L3913) **binary_expression** `m_nStart + ( m_rcThumb.top - m_rcTrack.top + nMaxThumb / ( nMaxFirstItem * 2 ) ) * // Shift by half a row to avoid last row covered by only one pixel nMaxFirstItem / nMaxThumb`
- [L3911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3911) **binary_expression** `m_rcThumb.top - m_rcTrack.top`
- [L3911–3912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3911-L3912) **binary_expression** `m_rcThumb.top - m_rcTrack.top + nMaxThumb / ( nMaxFirstItem * 2 )`
- [L3911–3913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3911-L3913) **binary_expression** `( m_rcThumb.top - m_rcTrack.top + nMaxThumb / ( nMaxFirstItem * 2 ) ) * // Shift by half a row to avoid last row covered by only one pixel nMaxFirstItem`
- [L3911–3913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3911-L3913) **binary_expression** `( m_rcThumb.top - m_rcTrack.top + nMaxThumb / ( nMaxFirstItem * 2 ) ) * // Shift by half a row to avoid last row covered by only one pixel nMaxFirstItem / nMaxThumb`
- [L3912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3912) **binary_expression** `nMaxFirstItem * 2`
- [L3912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3912) **binary_expression** `nMaxThumb / ( nMaxFirstItem * 2 )`
- [L3915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3915) **return_statement** `return true;`
- [L3918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3918) **break_statement** `break;`
- [L3922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3922) **return_statement** `return false;`


### CDXUTScrollBar::Render — [L3927–4021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3927-L4021)

`void CDXUTScrollBar::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3932) **binary_expression** `m_Arrow != CLEAR`
- [L3932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3932) **if_statement** `if( m_Arrow != CLEAR )`
- [L3934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3934) **call_expression** `DXUTGetTime()`
- [L3934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3934) **init_declarator** `dCurrTime = DXUTGetTime()`
- [L3935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3935) **call_expression** `PtInRect( &m_rcUpButton, m_LastMouse )`
- [L3935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3935) **if_statement** `if( PtInRect( &m_rcUpButton, m_LastMouse ) )`
- [L3937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3937) **switch_statement** `switch( m_Arrow )`
- [L3939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3939) **case_statement** `case CLICKED_UP`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3940) **binary_expression** `SCROLLBAR_ARROWCLICK_DELAY < dCurrTime - m_dArrowTS`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3940) **binary_expression** `dCurrTime - m_dArrowTS`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3940) **if_statement** `if( SCROLLBAR_ARROWCLICK_DELAY < dCurrTime - m_dArrowTS )`
- [L3942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3942) **call_expression** `Scroll( -1 )`
- [L3943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3943) **assignment_expression** `m_Arrow = HELD_UP`
- [L3944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3944) **assignment_expression** `m_dArrowTS = dCurrTime`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3946) **break_statement** `break;`
- [L3947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3947) **case_statement** `case HELD_UP`
- [L3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3948) **binary_expression** `SCROLLBAR_ARROWCLICK_REPEAT < dCurrTime - m_dArrowTS`
- [L3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3948) **binary_expression** `dCurrTime - m_dArrowTS`
- [L3948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3948) **if_statement** `if( SCROLLBAR_ARROWCLICK_REPEAT < dCurrTime - m_dArrowTS )`
- [L3950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3950) **call_expression** `Scroll( -1 )`
- [L3951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3951) **assignment_expression** `m_dArrowTS = dCurrTime`
- [L3953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3953) **break_statement** `break;`
- [L3956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3956) **call_expression** `PtInRect( &m_rcDownButton, m_LastMouse )`
- [L3956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3956) **if_statement** `if( PtInRect( &m_rcDownButton, m_LastMouse ) )`
- [L3958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3958) **switch_statement** `switch( m_Arrow )`
- [L3960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3960) **case_statement** `case CLICKED_DOWN`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3961) **binary_expression** `SCROLLBAR_ARROWCLICK_DELAY < dCurrTime - m_dArrowTS`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3961) **binary_expression** `dCurrTime - m_dArrowTS`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3961) **if_statement** `if( SCROLLBAR_ARROWCLICK_DELAY < dCurrTime - m_dArrowTS )`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3963) **call_expression** `Scroll( 1 )`
- [L3964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3964) **assignment_expression** `m_Arrow = HELD_DOWN`
- [L3965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3965) **assignment_expression** `m_dArrowTS = dCurrTime`
- [L3967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3967) **break_statement** `break;`
- [L3968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3968) **case_statement** `case HELD_DOWN`
- [L3969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3969) **binary_expression** `SCROLLBAR_ARROWCLICK_REPEAT < dCurrTime - m_dArrowTS`
- [L3969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3969) **binary_expression** `dCurrTime - m_dArrowTS`
- [L3969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3969) **if_statement** `if( SCROLLBAR_ARROWCLICK_REPEAT < dCurrTime - m_dArrowTS )`
- [L3971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3971) **call_expression** `Scroll( 1 )`
- [L3972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3972) **assignment_expression** `m_dArrowTS = dCurrTime`
- [L3974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3974) **break_statement** `break;`
- [L3979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3979) **init_declarator** `iState = DXUT_STATE_NORMAL`
- [L3981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3981) **binary_expression** `m_bVisible == false`
- [L3981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3981) **if_statement** `if( m_bVisible == false )`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3982) **assignment_expression** `iState = DXUT_STATE_HIDDEN`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3983) **binary_expression** `m_bEnabled == false`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3983) **binary_expression** `m_bEnabled == false \|\| m_bShowThumb == false`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3983) **binary_expression** `m_bShowThumb == false`
- [L3983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3983) **if_statement** `if( m_bEnabled == false \|\| m_bShowThumb == false )`
- [L3984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3984) **assignment_expression** `iState = DXUT_STATE_DISABLED`
- [L3985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3985) **if_statement** `if( m_bMouseOver )`
- [L3986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3986) **assignment_expression** `iState = DXUT_STATE_MOUSEOVER`
- [L3987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3987) **if_statement** `if( m_bHasFocus )`
- [L3988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3988) **assignment_expression** `iState = DXUT_STATE_FOCUS`
- [L3991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3991) **binary_expression** `iState == DXUT_STATE_PRESSED`
- [L3991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3991) **conditional_expression** `( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L3991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3991) **init_declarator** `fBlendRate = ( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L3994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3994) **call_expression** `m_Elements.GetAt( 0 )`
- [L3994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3994) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L3997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3997) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L3998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L3998) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcTrack )`
- [L4001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4001) **assignment_expression** `pElement = m_Elements.GetAt( 1 )`
- [L4001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4001) **call_expression** `m_Elements.GetAt( 1 )`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4004) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L4005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4005) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcUpButton )`
- [L4008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4008) **assignment_expression** `pElement = m_Elements.GetAt( 2 )`
- [L4008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4008) **call_expression** `m_Elements.GetAt( 2 )`
- [L4011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4011) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L4012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4012) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcDownButton )`
- [L4015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4015) **assignment_expression** `pElement = m_Elements.GetAt( 3 )`
- [L4015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4015) **call_expression** `m_Elements.GetAt( 3 )`
- [L4018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4018) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L4019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4019) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcThumb )`


### CDXUTScrollBar::SetTrackRange — [L4025–4030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4025-L4030)

`void CDXUTScrollBar::SetTrackRange( int nStart, int nEnd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4027) **assignment_expression** `m_nEnd = nEnd`
- [L4027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4027) **assignment_expression** `m_nStart = nStart`
- [L4028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4028) **call_expression** `Cap()`
- [L4029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4029) **call_expression** `UpdateThumbRect()`


### CDXUTScrollBar::Cap — [L4034–4044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4034-L4044)

`void CDXUTScrollBar::Cap() // Clips position at boundaries. Ensures it stays within legal range.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4036) **binary_expression** `m_nPosition < m_nStart`
- [L4036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4036) **if_statement** `if( m_nPosition < m_nStart \|\| m_nEnd - m_nStart <= m_nPageSize )`
- [L4036–4037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4036-L4037) **binary_expression** `m_nPosition < m_nStart \|\| m_nEnd - m_nStart <= m_nPageSize`
- [L4037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4037) **binary_expression** `m_nEnd - m_nStart`
- [L4037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4037) **binary_expression** `m_nEnd - m_nStart <= m_nPageSize`
- [L4039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4039) **assignment_expression** `m_nPosition = m_nStart`
- [L4042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4042) **binary_expression** `m_nPosition + m_nPageSize`
- [L4042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4042) **binary_expression** `m_nPosition + m_nPageSize > m_nEnd`
- [L4042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4042) **if_statement** `if( m_nPosition + m_nPageSize > m_nEnd )`
- [L4043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4043) **assignment_expression** `m_nPosition = m_nEnd - m_nPageSize`
- [L4043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4043) **binary_expression** `m_nEnd - m_nPageSize`


### CDXUTListBox::CDXUTListBox — [L4051–4065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4051-L4065)

`CDXUTListBox::CDXUTListBox( CDXUTDialog *pDialog ) : m_ScrollBar( pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4054) **assignment_expression** `m_Type = DXUT_CONTROL_LISTBOX`
- [L4055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4055) **assignment_expression** `m_pDialog = pDialog`
- [L4057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4057) **assignment_expression** `m_dwStyle = 0`
- [L4058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4058) **assignment_expression** `m_nSBWidth = 16`
- [L4059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4059) **assignment_expression** `m_nSelected = -1`
- [L4060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4060) **assignment_expression** `m_nSelStart = 0`
- [L4061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4061) **assignment_expression** `m_bDrag = false`
- [L4062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4062) **assignment_expression** `m_nBorder = 6`
- [L4063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4063) **assignment_expression** `m_nMargin = 5`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4064) **assignment_expression** `m_nTextHeight = 0`


### CDXUTListBox::~CDXUTListBox — [L4069–4072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4069-L4072)

`CDXUTListBox::~CDXUTListBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4071) **call_expression** `RemoveAllItems()`


### CDXUTListBox::UpdateRects — [L4076–4098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4076-L4098)

`void CDXUTListBox::UpdateRects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4078) **call_expression** `CDXUTControl::UpdateRects()`
- [L4080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4080) **assignment_expression** `m_rcSelection = m_rcBoundingBox`
- [L4081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4081) **assignment_expression** `m_rcSelection.right -= m_nSBWidth`
- [L4082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4082) **call_expression** `InflateRect( &m_rcSelection, -m_nBorder, -m_nBorder )`
- [L4082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4082) **unary_expression** `-m_nBorder`
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4083) **assignment_expression** `m_rcText = m_rcSelection`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4084) **call_expression** `InflateRect( &m_rcText, -m_nMargin, 0 )`
- [L4084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4084) **unary_expression** `-m_nMargin`
- [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4087) **binary_expression** `m_rcBoundingBox.right - m_nSBWidth`
