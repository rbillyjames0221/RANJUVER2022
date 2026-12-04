# RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp — part 8

[Back to file index](DXUTgui.cpp.md)

- [L6896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6896) **if_statement** `if ( !( lAlt & 0x80000000 ) && wParam != VK_MENU && ( GetAsyncKeyState( VK_MENU ) & 0x8000 ) == 0 )`
- [L6896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6896) **unary_expression** `!( lAlt & 0x80000000 )`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6898) **binary_expression** `( lAlt & 0x01ff0000 ) \| 0xC0000001`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6898) **binary_expression** `lAlt & 0x01ff0000`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6898) **call_expression** `GetFocus()`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6898) **call_expression** `PostMessageW( GetFocus(), WM_KEYUP, (WPARAM)VK_MENU, ( lAlt & 0x01ff0000 ) \| 0xC0000001 )`
- [L6898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6898) **cast_expression** `(WPARAM)VK_MENU`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **binary_expression** `!( lCtrl & 0x80000000 ) && wParam != VK_CONTROL`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **binary_expression** `!( lCtrl & 0x80000000 ) && wParam != VK_CONTROL && ( GetAsyncKeyState( VK_CONTROL ) & 0x8000 ) == 0`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **binary_expression** `( GetAsyncKeyState( VK_CONTROL ) & 0x8000 ) == 0`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **binary_expression** `GetAsyncKeyState( VK_CONTROL ) & 0x8000`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **binary_expression** `lCtrl & 0x80000000`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **binary_expression** `wParam != VK_CONTROL`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **call_expression** `GetAsyncKeyState( VK_CONTROL )`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **if_statement** `if ( !( lCtrl & 0x80000000 ) && wParam != VK_CONTROL && ( GetAsyncKeyState( VK_CONTROL ) & 0x8000 ) == 0 )`
- [L6900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6900) **unary_expression** `!( lCtrl & 0x80000000 )`
- [L6902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6902) **binary_expression** `( lCtrl & 0x01ff0000 ) \| 0xC0000001`
- [L6902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6902) **binary_expression** `lCtrl & 0x01ff0000`
- [L6902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6902) **call_expression** `GetFocus()`
- [L6902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6902) **call_expression** `PostMessageW( GetFocus(), WM_KEYUP, (WPARAM)VK_CONTROL, ( lCtrl & 0x01ff0000 ) \| 0xC0000001 )`
- [L6902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6902) **cast_expression** `(WPARAM)VK_CONTROL`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **binary_expression** `!( lShift & 0x80000000 ) && wParam != VK_SHIFT`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **binary_expression** `!( lShift & 0x80000000 ) && wParam != VK_SHIFT && ( GetAsyncKeyState( VK_SHIFT ) & 0x8000 ) == 0`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **binary_expression** `( GetAsyncKeyState( VK_SHIFT ) & 0x8000 ) == 0`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **binary_expression** `GetAsyncKeyState( VK_SHIFT ) & 0x8000`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **binary_expression** `lShift & 0x80000000`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **binary_expression** `wParam != VK_SHIFT`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **call_expression** `GetAsyncKeyState( VK_SHIFT )`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **if_statement** `if ( !( lShift & 0x80000000 ) && wParam != VK_SHIFT && ( GetAsyncKeyState( VK_SHIFT ) & 0x8000 ) == 0 )`
- [L6904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6904) **unary_expression** `!( lShift & 0x80000000 )`
- [L6906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6906) **binary_expression** `( lShift & 0x01ff0000 ) \| 0xC0000001`
- [L6906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6906) **binary_expression** `lShift & 0x01ff0000`
- [L6906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6906) **call_expression** `GetFocus()`
- [L6906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6906) **call_expression** `PostMessageW( GetFocus(), WM_KEYUP, (WPARAM)VK_SHIFT, ( lShift & 0x01ff0000 ) \| 0xC0000001 )`
- [L6906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6906) **cast_expression** `(WPARAM)VK_SHIFT`
- [L6909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6909) **case_statement** `case WM_KEYDOWN`
- [L6910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6910) **case_statement** `case WM_SYSKEYDOWN`
- [L6911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6911) **switch_statement** `switch ( wParam )`
- [L6913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6913) **case_statement** `case VK_MENU`
- [L6914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6914) **assignment_expression** `lAlt = lParam`
- [L6915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6915) **break_statement** `break;`
- [L6916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6916) **case_statement** `case VK_SHIFT`
- [L6917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6917) **assignment_expression** `lShift = lParam`
- [L6918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6918) **break_statement** `break;`
- [L6919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6919) **case_statement** `case VK_CONTROL`
- [L6920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6920) **assignment_expression** `lCtrl = lParam`
- [L6921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6921) **break_statement** `break;`
- [L6927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6927) **case_statement** `default`
- [L6930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6930) **call_expression** `CDXUTEditBox::MsgProc( uMsg, wParam, lParam )`
- [L6930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6930) **return_statement** `return CDXUTEditBox::MsgProc( uMsg, wParam, lParam );`
- [L6934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6934) **return_statement** `return *trapped;`


### CDXUTIMEEditBox::RenderCandidateReadingWindow — [L6939–7117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6939-L7117)

`void CDXUTIMEEditBox::RenderCandidateReadingWindow( IDirect3DDevice9* pd3dDevice, float fElapsedTime, bool bReading )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L6942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6942) **conditional_expression** `bReading ? 4 : MAX_CANDLIST`
- [L6942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6942) **init_declarator** `nNumEntries = bReading ? 4 : MAX_CANDLIST`
- [L6945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6945) **call_expression** `m_Buffer.CPtoX( m_nCaret, FALSE, &nX )`
- [L6946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6946) **call_expression** `m_Buffer.CPtoX( m_nFirstVisible, FALSE, &nXFirst )`
- [L6948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6948) **if_statement** `if( bReading )`
- [L6950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6950) **assignment_expression** `TextColor = m_ReadingColor`
- [L6951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6951) **assignment_expression** `TextBkColor = m_ReadingWinColor`
- [L6952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6952) **assignment_expression** `SelTextColor = m_ReadingSelColor`
- [L6953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6953) **assignment_expression** `SelBkColor = m_ReadingSelBkColor`
- [L6956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6956) **assignment_expression** `TextColor = m_CandidateColor`
- [L6957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6957) **assignment_expression** `TextBkColor = m_CandidateWinColor`
- [L6958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6958) **assignment_expression** `SelTextColor = m_CandidateSelColor`
- [L6959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6959) **assignment_expression** `SelBkColor = m_CandidateSelBkColor`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6965) **binary_expression** `GetLanguage() == LANG_CHT`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6965) **binary_expression** `GetLanguage() == LANG_CHT && !GetImeId()`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6965) **call_expression** `GetImeId()`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6965) **call_expression** `GetLanguage()`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6965) **if_statement** `if ( GetLanguage() == LANG_CHT && !GetImeId() )`
- [L6965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6965) **unary_expression** `!GetImeId()`
- [L6966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6966) **assignment_expression** `nXComp = 0`
- [L6968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6968) **binary_expression** `GetPrimaryLanguage() == LANG_JAPANESE`
- [L6968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6968) **call_expression** `GetPrimaryLanguage()`
- [L6968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6968) **if_statement** `if( GetPrimaryLanguage() == LANG_JAPANESE )`
- [L6969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6969) **call_expression** `s_CompString.CPtoX( s_nFirstTargetConv, FALSE, &nXComp )`
- [L6971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6971) **call_expression** `s_CompString.CPtoX( s_nCompCaret, FALSE, &nXComp )`
- [L6974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6974) **init_declarator** `nWidthRequired = 0`
- [L6975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6975) **init_declarator** `nHeightRequired = 0`
- [L6976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6976) **init_declarator** `nSingleLineHeight = 0`
- [L6978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6978) **binary_expression** `s_bVerticalCand && !bReading`
- [L6978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6978) **if_statement** `if( ( s_bVerticalCand && !bReading ) \|\| ( !s_bHorizontalReading && bReading ) )`
- [L6978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6978) **unary_expression** `!bReading`
- [L6978–6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6978-L6979) **binary_expression** `( s_bVerticalCand && !bReading ) \|\| ( !s_bHorizontalReading && bReading )`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6979) **binary_expression** `!s_bHorizontalReading && bReading`
- [L6979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6979) **unary_expression** `!s_bHorizontalReading`
- [L6982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6982) **binary_expression** `i < nNumEntries`
- [L6982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6982) **for_statement** `for( UINT i = 0; i < nNumEntries; ++i )`
- [L6982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6982) **init_declarator** `i = 0`
- [L6982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6982) **update_expression** `++i`
- [L6984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6984) **binary_expression** `s_CandList.awszCandidate[i][0] == L"<string>"`
- [L6984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6984) **if_statement** `if( s_CandList.awszCandidate[i][0] == L"<string>" )`
- [L6985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6985) **break_statement** `break;`
- [L6986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6986) **call_expression** `SetRect( &rc, 0, 0, 0, 0 )`
- [L6987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6987) **call_expression** `m_Elements.GetAt( 1 )`
- [L6987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6987) **call_expression** `m_pDialog->CalcTextRect( s_CandList.awszCandidate[i], m_Elements.GetAt( 1 ), &rc )`
- [L6988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6988) **assignment_expression** `nWidthRequired = __max( nWidthRequired, rc.right - rc.left )`
- [L6988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6988) **binary_expression** `rc.right - rc.left`
- [L6988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6988) **call_expression** `__max( nWidthRequired, rc.right - rc.left )`
- [L6989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6989) **assignment_expression** `nSingleLineHeight = __max( nSingleLineHeight, rc.bottom - rc.top )`
- [L6989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6989) **binary_expression** `rc.bottom - rc.top`
- [L6989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6989) **call_expression** `__max( nSingleLineHeight, rc.bottom - rc.top )`
- [L6991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6991) **assignment_expression** `nHeightRequired = nSingleLineHeight * nNumEntries`
- [L6991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6991) **binary_expression** `nSingleLineHeight * nNumEntries`
- [L6995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6995) **call_expression** `SetRect( &rc, 0, 0, 0, 0 )`
- [L6996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6996) **if_statement** `if( bReading )`
- [L6997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6997) **call_expression** `m_Elements.GetAt( 1 )`
- [L6997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6997) **call_expression** `m_pDialog->CalcTextRect( s_wszReadingString, m_Elements.GetAt( 1 ), &rc )`
- [L6999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6999) **call_expression** `m_Elements.GetAt( 1 )`
- [L6999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6999) **call_expression** `m_pDialog->CalcTextRect( s_CandList.HoriCand.GetBuffer(), m_Elements.GetAt( 1 ), &rc )`
- [L6999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L6999) **call_expression** `s_CandList.HoriCand.GetBuffer()`
- [L7000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7000) **assignment_expression** `nWidthRequired = rc.right - rc.left`
- [L7000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7000) **binary_expression** `rc.right - rc.left`
- [L7001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7001) **assignment_expression** `nHeightRequired = rc.bottom - rc.top`
- [L7001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7001) **assignment_expression** `nSingleLineHeight = nHeightRequired = rc.bottom - rc.top`
- [L7001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7001) **binary_expression** `rc.bottom - rc.top`
- [L7008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7008) **init_declarator** `bHasPosition = false`
- [L7011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7011) **binary_expression** `s_ptCompString.x + nXComp`
- [L7011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7011) **binary_expression** `s_ptCompString.y + m_rcText.bottom`
- [L7011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7011) **binary_expression** `s_ptCompString.y + m_rcText.bottom - m_rcText.top`
- [L7011–7012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7011-L7012) **call_expression** `SetRect( &rc, s_ptCompString.x + nXComp, s_ptCompString.y + m_rcText.bottom - m_rcText.top, s_ptCompString.x + nXComp + nWidthRequired, s_ptCompString.y + m_rcText.bottom - m_rcText.top + nHeightRequired )`
- [L7012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7012) **binary_expression** `s_ptCompString.x + nXComp`
- [L7012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7012) **binary_expression** `s_ptCompString.x + nXComp + nWidthRequired`
- [L7012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7012) **binary_expression** `s_ptCompString.y + m_rcText.bottom`
- [L7012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7012) **binary_expression** `s_ptCompString.y + m_rcText.bottom - m_rcText.top`
- [L7012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7012) **binary_expression** `s_ptCompString.y + m_rcText.bottom - m_rcText.top + nHeightRequired`
- [L7014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7014) **binary_expression** `rc.right > m_pDialog->GetWidth()`
- [L7014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7014) **call_expression** `m_pDialog->GetWidth()`
- [L7014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7014) **if_statement** `if( rc.right > m_pDialog->GetWidth() )`
- [L7016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7016) **assignment_expression** `rc.left -= rc.right - m_pDialog->GetWidth()`
- [L7016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7016) **binary_expression** `rc.right - m_pDialog->GetWidth()`
- [L7016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7016) **call_expression** `m_pDialog->GetWidth()`
- [L7017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7017) **assignment_expression** `rc.right = m_pDialog->GetWidth()`
- [L7017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7017) **call_expression** `m_pDialog->GetWidth()`
- [L7019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7019) **binary_expression** `rc.bottom <= m_pDialog->GetHeight()`
- [L7019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7019) **call_expression** `m_pDialog->GetHeight()`
- [L7019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7019) **if_statement** `if( rc.bottom <= m_pDialog->GetHeight() )`
- [L7020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7020) **assignment_expression** `bHasPosition = true`
- [L7023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7023) **if_statement** `if( !bHasPosition )`
- [L7023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7023) **unary_expression** `!bHasPosition`
- [L7025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7025) **binary_expression** `s_ptCompString.x + nXComp`
- [L7025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7025) **binary_expression** `s_ptCompString.y - nHeightRequired`
- [L7025–7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7025-L7026) **call_expression** `SetRect( &rc, s_ptCompString.x + nXComp, s_ptCompString.y - nHeightRequired, s_ptCompString.x + nXComp + nWidthRequired, s_ptCompString.y )`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7026) **binary_expression** `s_ptCompString.x + nXComp`
- [L7026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7026) **binary_expression** `s_ptCompString.x + nXComp + nWidthRequired`
- [L7028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7028) **binary_expression** `rc.right > m_pDialog->GetWidth()`
- [L7028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7028) **call_expression** `m_pDialog->GetWidth()`
- [L7028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7028) **if_statement** `if( rc.right > m_pDialog->GetWidth() )`
- [L7030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7030) **assignment_expression** `rc.left -= rc.right - m_pDialog->GetWidth()`
- [L7030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7030) **binary_expression** `rc.right - m_pDialog->GetWidth()`
- [L7030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7030) **call_expression** `m_pDialog->GetWidth()`
- [L7031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7031) **assignment_expression** `rc.right = m_pDialog->GetWidth()`
- [L7031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7031) **call_expression** `m_pDialog->GetWidth()`
- [L7033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7033) **binary_expression** `rc.top >= 0`
- [L7033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7033) **if_statement** `if( rc.top >= 0 )`
- [L7034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7034) **assignment_expression** `bHasPosition = true`
- [L7038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7038) **if_statement** `if( !bHasPosition )`
- [L7038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7038) **unary_expression** `!bHasPosition`
- [L7041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7041) **call_expression** `s_CompString.CPtoX( s_nCompCaret, TRUE, &nXCompTrail )`
- [L7042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7042) **binary_expression** `s_ptCompString.x + nXCompTrail`
- [L7042–7043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7042-L7043) **call_expression** `SetRect( &rc, s_ptCompString.x + nXCompTrail, 0, s_ptCompString.x + nXCompTrail + nWidthRequired, nHeightRequired )`
- [L7043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7043) **binary_expression** `s_ptCompString.x + nXCompTrail`
- [L7043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7043) **binary_expression** `s_ptCompString.x + nXCompTrail + nWidthRequired`
- [L7044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7044) **binary_expression** `rc.right <= m_pDialog->GetWidth()`
- [L7044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7044) **call_expression** `m_pDialog->GetWidth()`
- [L7044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7044) **if_statement** `if( rc.right <= m_pDialog->GetWidth() )`
- [L7045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7045) **assignment_expression** `bHasPosition = true`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7049) **if_statement** `if( !bHasPosition )`
- [L7049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7049) **unary_expression** `!bHasPosition`
- [L7051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7051) **binary_expression** `s_ptCompString.x + nXComp`
- [L7051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7051) **binary_expression** `s_ptCompString.x + nXComp - nWidthRequired`
- [L7051–7052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7051-L7052) **call_expression** `SetRect( &rc, s_ptCompString.x + nXComp - nWidthRequired, 0, s_ptCompString.x + nXComp, nHeightRequired )`
- [L7052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7052) **binary_expression** `s_ptCompString.x + nXComp`
- [L7053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7053) **binary_expression** `rc.right >= 0`
- [L7053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7053) **if_statement** `if( rc.right >= 0 )`
- [L7054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7054) **assignment_expression** `bHasPosition = true`
- [L7057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7057) **if_statement** `if( !bHasPosition )`
- [L7057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7057) **unary_expression** `!bHasPosition`
- [L7062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7062) **assignment_expression** `rc.left = 0`
- [L7063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7063) **assignment_expression** `rc.right = nWidthRequired`
- [L7068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7068) **if_statement** `if( !bReading )`
- [L7068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7068) **unary_expression** `!bReading`
- [L7069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7069) **assignment_expression** `s_CandList.rcCandidate = rc`
- [L7072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7072) **call_expression** `m_pDialog->DrawRect( &rc, TextBkColor )`
- [L7073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7073) **binary_expression** `s_bVerticalCand && !bReading`
- [L7073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7073) **if_statement** `if( ( s_bVerticalCand && !bReading ) \|\| ( !s_bHorizontalReading && bReading ) )`
- [L7073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7073) **unary_expression** `!bReading`
- [L7073–7074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7073-L7074) **binary_expression** `( s_bVerticalCand && !bReading ) \|\| ( !s_bHorizontalReading && bReading )`
- [L7074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7074) **binary_expression** `!s_bHorizontalReading && bReading`
- [L7074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7074) **unary_expression** `!s_bHorizontalReading`
- [L7077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7077) **binary_expression** `i < nNumEntries`
- [L7077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7077) **for_statement** `for( UINT i = 0; i < nNumEntries; ++i )`
- [L7077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7077) **init_declarator** `i = 0`
- [L7077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7077) **update_expression** `++i`
- [L7080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7080) **assignment_expression** `rc.bottom = rc.top + nSingleLineHeight`
- [L7080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7080) **binary_expression** `rc.top + nSingleLineHeight`
- [L7082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7082) **binary_expression** `s_CandList.dwSelection == i`
- [L7082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7082) **if_statement** `if( s_CandList.dwSelection == i )`
- [L7084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7084) **call_expression** `m_pDialog->DrawRect( &rc, SelBkColor )`
- [L7085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7085) **assignment_expression** `m_Elements.GetAt( 1 )->FontColor.Current = SelTextColor`
- [L7085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7085) **call_expression** `m_Elements.GetAt( 1 )`
- [L7087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7087) **assignment_expression** `m_Elements.GetAt( 1 )->FontColor.Current = TextColor`
- [L7087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7087) **call_expression** `m_Elements.GetAt( 1 )`
- [L7089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7089) **call_expression** `m_Elements.GetAt( 1 )`
- [L7089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7089) **call_expression** `m_pDialog->DrawText( s_CandList.awszCandidate[i], m_Elements.GetAt( 1 ), &rc )`
- [L7091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7091) **assignment_expression** `rc.top += nSingleLineHeight`
- [L7096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7096) **assignment_expression** `m_Elements.GetAt( 1 )->FontColor.Current = TextColor`
- [L7096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7096) **call_expression** `m_Elements.GetAt( 1 )`
- [L7097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7097) **if_statement** `if( bReading )`
- [L7098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7098) **call_expression** `m_Elements.GetAt( 1 )`
- [L7098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7098) **call_expression** `m_pDialog->DrawText( s_wszReadingString, m_Elements.GetAt( 1 ), &rc )`
- [L7100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7100) **call_expression** `m_Elements.GetAt( 1 )`
- [L7100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7100) **call_expression** `m_pDialog->DrawText( s_CandList.HoriCand.GetBuffer(), m_Elements.GetAt( 1 ), &rc )`
- [L7100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7100) **call_expression** `s_CandList.HoriCand.GetBuffer()`
- [L7103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7103) **if_statement** `if( !bReading )`
- [L7103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7103) **unary_expression** `!bReading`
- [L7106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7106) **call_expression** `s_CandList.HoriCand.CPtoX( s_CandList.nFirstSelected, FALSE, &nXLeft )`
- [L7107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7107) **binary_expression** `s_CandList.nFirstSelected + s_CandList.nHoriSelectedLen`
- [L7107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7107) **call_expression** `s_CandList.HoriCand.CPtoX( s_CandList.nFirstSelected + s_CandList.nHoriSelectedLen, FALSE, &nXRight )`
- [L7109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7109) **assignment_expression** `rc.right = rc.left + nXRight`
- [L7109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7109) **binary_expression** `rc.left + nXRight`
- [L7110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7110) **assignment_expression** `rc.left += nXLeft`
- [L7111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7111) **call_expression** `m_pDialog->DrawRect( &rc, SelBkColor )`
- [L7112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7112) **assignment_expression** `m_Elements.GetAt( 1 )->FontColor.Current = SelTextColor`
- [L7112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7112) **call_expression** `m_Elements.GetAt( 1 )`
- [L7113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7113) **binary_expression** `s_CandList.HoriCand.GetBuffer() + s_CandList.nFirstSelected`
- [L7113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7113) **call_expression** `s_CandList.HoriCand.GetBuffer()`
- [L7113–7114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7113-L7114) **call_expression** `m_pDialog->DrawText( s_CandList.HoriCand.GetBuffer() + s_CandList.nFirstSelected, m_Elements.GetAt( 1 ), &rc, false, s_CandList.nHoriSelectedLen )`
- [L7114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7114) **call_expression** `m_Elements.GetAt( 1 )`


### CDXUTIMEEditBox::RenderComposition — [L7121–7280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7121-L7280)

`void CDXUTIMEEditBox::RenderComposition( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7123) **init_declarator** `rcCaret = { 0, 0, 0, 0 }`
- [L7125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7125) **call_expression** `m_Buffer.CPtoX( m_nCaret, FALSE, &nX )`
- [L7126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7126) **call_expression** `m_Buffer.CPtoX( m_nFirstVisible, FALSE, &nXFirst )`
- [L7127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7127) **call_expression** `m_Elements.GetAt( 1 )`
- [L7127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7127) **init_declarator** `*pElement = m_Elements.GetAt( 1 )`
- [L7130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7130) **binary_expression** `m_rcText.left + nX`
- [L7130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7130) **binary_expression** `m_rcText.left + nX - nXFirst`
- [L7130–7131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7130-L7131) **init_declarator** `rc = { m_rcText.left + nX - nXFirst, m_rcText.top, m_rcText.left + nX - nXFirst, m_rcText.bottom }`
- [L7131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7131) **binary_expression** `m_rcText.left + nX`
- [L7131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7131) **binary_expression** `m_rcText.left + nX - nXFirst`
- [L7132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7132) **call_expression** `m_pDialog->CalcTextRect( s_CompString.GetBuffer(), pElement, &rc )`
- [L7132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7132) **call_expression** `s_CompString.GetBuffer()`
- [L7137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7137) **binary_expression** `rc.right > m_rcText.right`
- [L7137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7137) **if_statement** `if( rc.right > m_rcText.right )`
- [L7138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7138) **binary_expression** `m_rcText.left - rc.left`
- [L7138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7138) **binary_expression** `rc.bottom - rc.top`
- [L7138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7138) **call_expression** `OffsetRect( &rc, m_rcText.left - rc.left, rc.bottom - rc.top )`
- [L7141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7141) **init_declarator** `rcFirst = rc`
- [L7144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7144) **assignment_expression** `s_ptCompString.x = rc.left`
- [L7144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7144) **assignment_expression** `s_ptCompString.y = rc.top`
- [L7146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7146) **init_declarator** `TextColor = m_CompColor`
- [L7149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7149) **assignment_expression** `pElement->FontColor.Current = TextColor`
- [L7150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7150) **call_expression** `s_CompString.GetBuffer()`
- [L7150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7150) **init_declarator** `*pwszComp = s_CompString.GetBuffer()`
- [L7151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7151) **call_expression** `s_CompString.GetTextSize()`
- [L7151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7151) **init_declarator** `nCharLeft = s_CompString.GetTextSize()`
- [L7152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7152) **for_statement** `for( ; ; )`
- [L7157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7157) **binary_expression** `m_rcText.right - rc.left`
- [L7157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7157) **call_expression** `s_CompString.XtoCP( m_rcText.right - rc.left, &nLastInLine, &bTrail )`
- [L7158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7158) **call_expression** `__min( nCharLeft, nLastInLine )`
- [L7158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7158) **init_declarator** `nNumCharToDraw = __min( nCharLeft, nLastInLine )`
- [L7159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7159) **call_expression** `m_pDialog->CalcTextRect( pwszComp, pElement, &rc, nNumCharToDraw )`
- [L7164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7164) **binary_expression** `GetPrimaryLanguage() == LANG_KOREAN`
- [L7164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7164) **call_expression** `GetPrimaryLanguage()`
- [L7164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7164) **if_statement** `if( GetPrimaryLanguage() == LANG_KOREAN )`
- [L7166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7166) **if_statement** `if( m_bCaretOn )`
- [L7168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7168) **call_expression** `m_pDialog->DrawRect( &rc, m_CompWinColor )`
- [L7175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7175) **assignment_expression** `TextColor = m_Elements.GetAt(0)->FontColor.States[DXUT_STATE_NORMAL]`
- [L7175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7175) **call_expression** `m_Elements.GetAt(0)`
- [L7180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7180) **call_expression** `m_pDialog->DrawRect( &rc, m_CompWinColor )`
- [L7184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7184) **assignment_expression** `pElement->FontColor.Current = TextColor`
- [L7185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7185) **call_expression** `m_pDialog->DrawText( pwszComp, pElement, &rc, false, nNumCharToDraw )`
- [L7188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7188) **assignment_expression** `nCharLeft -= nNumCharToDraw`
- [L7189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7189) **assignment_expression** `pwszComp += nNumCharToDraw`
- [L7190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7190) **binary_expression** `nCharLeft <= 0`
- [L7190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7190) **if_statement** `if( nCharLeft <= 0 )`
- [L7191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7191) **break_statement** `break;`
- [L7194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7194) **binary_expression** `m_rcText.left - rc.left`
- [L7194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7194) **binary_expression** `rc.bottom - rc.top`
- [L7194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7194) **call_expression** `OffsetRect( &rc, m_rcText.left - rc.left, rc.bottom - rc.top )`
- [L7198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7198) **assignment_expression** `rc = rcFirst`
- [L7203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7203) **init_declarator** `nCharFirst = 0`
- [L7204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7204) **assignment_expression** `nXFirst = 0`
- [L7205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7205) **assignment_expression** `s_nFirstTargetConv = -1`
- [L7208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7208) **assignment_expression** `pAttr = s_abCompStringAttr`
- [L7208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7208) **assignment_expression** `pcComp = s_CompString.GetBuffer()`
- [L7208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7208) **call_expression** `s_CompString.GetBuffer()`
- [L7208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7208) **for_statement** `for( pcComp = s_CompString.GetBuffer(), pAttr = s_abCompStringAttr; *pcComp != L"<string>"; ++pcComp, ++pAttr )`
- [L7209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7209) **binary_expression** `*pcComp != L"<string>"`
- [L7209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7209) **update_expression** `++pAttr`
- [L7209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7209) **update_expression** `++pcComp`
- [L7215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7215) **binary_expression** `pcComp - s_CompString.GetBuffer()`
- [L7215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7215) **call_expression** `int(pcComp - s_CompString.GetBuffer())`
- [L7215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7215) **call_expression** `s_CompString.CPtoX( int(pcComp - s_CompString.GetBuffer()), FALSE, &nXLeft )`
- [L7215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7215) **call_expression** `s_CompString.GetBuffer()`
- [L7216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7216) **binary_expression** `pcComp - s_CompString.GetBuffer()`
- [L7216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7216) **call_expression** `int(pcComp - s_CompString.GetBuffer())`
- [L7216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7216) **call_expression** `s_CompString.CPtoX( int(pcComp - s_CompString.GetBuffer()), TRUE, &nXRight )`
- [L7216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7216) **call_expression** `s_CompString.GetBuffer()`
- [L7220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7220) **binary_expression** `m_rcText.right - rc.left`
- [L7220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7220) **binary_expression** `nXRight - nXFirst`
- [L7220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7220) **binary_expression** `nXRight - nXFirst > m_rcText.right - rc.left`
- [L7220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7220) **if_statement** `if( nXRight - nXFirst > m_rcText.right - rc.left )`
- [L7223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7223) **binary_expression** `m_rcText.left - rc.left`
- [L7223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7223) **binary_expression** `rc.bottom - rc.top`
- [L7223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7223) **call_expression** `OffsetRect( &rc, m_rcText.left - rc.left, rc.bottom - rc.top )`
- [L7226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7226) **assignment_expression** `nCharFirst = int(pcComp - s_CompString.GetBuffer())`
- [L7226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7226) **binary_expression** `pcComp - s_CompString.GetBuffer()`
- [L7226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7226) **call_expression** `int(pcComp - s_CompString.GetBuffer())`
- [L7226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7226) **call_expression** `s_CompString.GetBuffer()`
- [L7227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7227) **call_expression** `s_CompString.CPtoX( nCharFirst, FALSE, &nXFirst )`
- [L7232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7232) **binary_expression** `pcComp - s_CompString.GetBuffer()`
- [L7232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7232) **binary_expression** `s_nCompCaret == int(pcComp - s_CompString.GetBuffer())`
- [L7232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7232) **call_expression** `int(pcComp - s_CompString.GetBuffer())`
- [L7232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7232) **call_expression** `s_CompString.GetBuffer()`
- [L7232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7232) **if_statement** `if( s_nCompCaret == int(pcComp - s_CompString.GetBuffer()) )`
- [L7234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7234) **assignment_expression** `rcCaret = rc`
- [L7235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7235) **assignment_expression** `rcCaret.left += nXLeft - nXFirst - 1`
- [L7235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7235) **binary_expression** `nXLeft - nXFirst`
- [L7235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7235) **binary_expression** `nXLeft - nXFirst - 1`
- [L7236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7236) **assignment_expression** `rcCaret.right = rcCaret.left + 2`
- [L7236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7236) **binary_expression** `rcCaret.left + 2`
- [L7240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7240) **binary_expression** `*pAttr == ATTR_TARGET_CONVERTED`
- [L7240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7240) **if_statement** `if( *pAttr == ATTR_TARGET_CONVERTED )`
- [L7242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7242) **assignment_expression** `pElement->FontColor.Current = m_CompTargetColor`
- [L7243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7243) **assignment_expression** `bkColor = m_CompTargetBkColor`
- [L7246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7246) **binary_expression** `*pAttr == ATTR_TARGET_NOTCONVERTED`
- [L7246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7246) **if_statement** `if( *pAttr == ATTR_TARGET_NOTCONVERTED )`
- [L7248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7248) **assignment_expression** `pElement->FontColor.Current = m_CompTargetNonColor`
- [L7249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7249) **assignment_expression** `bkColor = m_CompTargetNonBkColor`
- [L7253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7253) **continue_statement** `continue;`
- [L7256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7256) **binary_expression** `rc.left + nXLeft`
- [L7256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7256) **binary_expression** `rc.left + nXLeft - nXFirst`
- [L7256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7256) **binary_expression** `rc.left + nXRight`
- [L7256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7256) **binary_expression** `rc.left + nXRight - nXFirst`
- [L7256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7256) **init_declarator** `rcTarget = { rc.left + nXLeft - nXFirst, rc.top, rc.left + nXRight - nXFirst, rc.bottom }`
- [L7257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7257) **call_expression** `m_pDialog->DrawRect( &rcTarget, bkColor )`
- [L7258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7258) **call_expression** `m_pDialog->DrawText( pcComp, pElement, &rcTarget, false, 1 )`
- [L7261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7261) **binary_expression** `-1 == s_nFirstTargetConv`
- [L7261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7261) **if_statement** `if( -1 == s_nFirstTargetConv )`
- [L7262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7262) **assignment_expression** `s_nFirstTargetConv = int(pAttr - s_abCompStringAttr)`
- [L7262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7262) **binary_expression** `pAttr - s_abCompStringAttr`
- [L7262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7262) **call_expression** `int(pAttr - s_abCompStringAttr)`
- [L7266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7266) **if_statement** `if( m_bCaretOn )`
- [L7270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7270) **binary_expression** `s_nCompCaret == s_CompString.GetTextSize()`
- [L7270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7270) **call_expression** `s_CompString.GetTextSize()`
- [L7270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7270) **if_statement** `if( s_nCompCaret == s_CompString.GetTextSize() )`
- [L7272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7272) **call_expression** `s_CompString.CPtoX( s_nCompCaret, FALSE, &nX )`
- [L7273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7273) **assignment_expression** `rcCaret = rc`
- [L7274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7274) **assignment_expression** `rcCaret.left += nX - nXFirst - 1`
- [L7274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7274) **binary_expression** `nX - nXFirst`
- [L7274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7274) **binary_expression** `nX - nXFirst - 1`
- [L7275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7275) **assignment_expression** `rcCaret.right = rcCaret.left + 2`
- [L7275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7275) **binary_expression** `rcCaret.left + 2`
- [L7278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7278) **call_expression** `m_pDialog->DrawRect( &rcCaret, m_CompCaretColor )`


### CDXUTIMEEditBox::RenderIndicator — [L7284–7299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7284-L7299)

`void CDXUTIMEEditBox::RenderIndicator( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7286) **call_expression** `m_Elements.GetAt( 9 )`
- [L7286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7286) **init_declarator** `*pElement = m_Elements.GetAt( 9 )`
- [L7287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7287) **call_expression** `pElement->TextureColor.Blend( DXUT_STATE_NORMAL, fElapsedTime )`
- [L7289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7289) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcIndicator )`
- [L7290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7290) **init_declarator** `rc = m_rcIndicator`
- [L7291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7291) **call_expression** `InflateRect( &rc, -m_nSpacing, -m_nSpacing )`
- [L7291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7291) **unary_expression** `-m_nSpacing`
- [L7292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7292) **assignment_expression** `pElement->FontColor.Current = s_ImeState == IMEUI_STATE_ON && s_bEnableImeSystem ? m_IndicatorImeColor : m_IndicatorEngColor`
- [L7292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7292) **binary_expression** `s_ImeState == IMEUI_STATE_ON`
- [L7292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7292) **binary_expression** `s_ImeState == IMEUI_STATE_ON && s_bEnableImeSystem`
- [L7292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7292) **conditional_expression** `s_ImeState == IMEUI_STATE_ON && s_bEnableImeSystem ? m_IndicatorImeColor : m_IndicatorEngColor`
- [L7293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7293) **init_declarator** `rcCalc = { 0, 0, 0, 0 }`
- [L7295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7295) **conditional_expression** `s_bEnableImeSystem ? s_wszCurrIndicator : s_aszIndicator[0]`
- [L7295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7295) **init_declarator** `*pwszIndicator = s_bEnableImeSystem ? s_wszCurrIndicator : s_aszIndicator[0]`
- [L7297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7297) **call_expression** `m_pDialog->CalcTextRect( pwszIndicator, pElement, &rcCalc )`
- [L7298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7298) **call_expression** `m_pDialog->DrawText( pwszIndicator, pElement, &rc )`


### CDXUTIMEEditBox::Render — [L7303–7356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7303-L7356)

`void CDXUTIMEEditBox::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7305) **binary_expression** `m_bVisible == false`
- [L7305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7305) **if_statement** `if( m_bVisible == false )`
- [L7306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7306) **return_statement** `return;`
- [L7310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7310) **if_statement** `if( !m_nIndicatorWidth )`
- [L7310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7310) **unary_expression** `!m_nIndicatorWidth`
- [L7312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7312) **binary_expression** `i < 5`
- [L7312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7312) **for_statement** `for( int i = 0; i < 5; ++i )`
- [L7312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7312) **init_declarator** `i = 0`
- [L7312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7312) **update_expression** `++i`
- [L7314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7314) **init_declarator** `rc = { 0, 0, 0, 0 }`
- [L7315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7315) **call_expression** `m_Elements.GetAt( 9 )`
- [L7315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7315) **call_expression** `m_pDialog->CalcTextRect( s_aszIndicator[i], m_Elements.GetAt( 9 ), &rc )`
- [L7316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7316) **assignment_expression** `m_nIndicatorWidth = __max( m_nIndicatorWidth, rc.right - rc.left )`
- [L7316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7316) **binary_expression** `rc.right - rc.left`
- [L7316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7316) **call_expression** `__max( m_nIndicatorWidth, rc.right - rc.left )`
- [L7319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7319) **call_expression** `UpdateRects()`
- [L7323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7323) **call_expression** `CDXUTEditBox::Render( pd3dDevice, fElapsedTime )`
- [L7325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7325) **call_expression** `GetElement( 1 )`
- [L7325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7325) **init_declarator** `* pElement = GetElement( 1 )`
- [L7326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7326) **if_statement** `if( pElement )`
- [L7328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7328) **call_expression** `m_pDialog->GetFont( pElement->iFont )`
- [L7328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7328) **call_expression** `s_CompString.SetFontNode( m_pDialog->GetFont( pElement->iFont ) )`
- [L7329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7329) **call_expression** `m_pDialog->GetFont( pElement->iFont )`
- [L7329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7329) **call_expression** `s_CandList.HoriCand.SetFontNode( m_pDialog->GetFont( pElement->iFont ) )`
- [L7335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7335) **if_statement** `if( m_bHasFocus )`
- [L7338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7338) **call_expression** `RenderIndicator( pd3dDevice, fElapsedTime )`
- [L7343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7343) **call_expression** `RenderComposition( pd3dDevice, fElapsedTime )`
- [L7348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7348) **if_statement** `if( s_bShowReadingWindow ) // Reading window`
- [L7350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7350) **call_expression** `RenderCandidateReadingWindow( pd3dDevice, fElapsedTime, true )`
- [L7352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7352) **if_statement** `if( s_CandList.bShowWindow ) // Candidate list window`
- [L7354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7354) **call_expression** `RenderCandidateReadingWindow( pd3dDevice, fElapsedTime, false )`


### CUniBuffer::Initialize — [L7360–7393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7360-L7393)

`void CUniBuffer::Initialize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7362) **if_statement** `if( s_hDll ) // Only need to do once`
- [L7363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7363) **return_statement** `return;`
- [L7365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7365) **binary_expression** `MAX_PATH+1`
- [L7366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7366) **binary_expression** `MAX_PATH+1`
- [L7366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7366) **call_expression** `::GetSystemDirectoryW( wszPath, MAX_PATH+1 )`
- [L7366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7366) **if_statement** `if( !::GetSystemDirectoryW( wszPath, MAX_PATH+1 ) )`
- [L7366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7366) **unary_expression** `!::GetSystemDirectoryW( wszPath, MAX_PATH+1 )`
- [L7367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7367) **return_statement** `return;`
- [L7370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7370) **call_expression** `lstrlenW(wszPath)`
- [L7370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7370) **init_declarator** `len1 = lstrlenW(wszPath)`
- [L7371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7371) **call_expression** `lstrlenW(UNISCRIBE_DLLNAME)`
- [L7371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7371) **init_declarator** `len2 = lstrlenW(UNISCRIBE_DLLNAME)`
- [L7372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7372) **binary_expression** `len1 + len2`
- [L7372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7372) **binary_expression** `len1 + len2 > MAX_PATH`
- [L7372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7372) **if_statement** `if (len1 + len2 > MAX_PATH)`
- [L7374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7374) **return_statement** `return;`
- [L7379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7379) **call_expression** `StringCchCatW( wszPath, MAX_PATH, UNISCRIBE_DLLNAME )`
- [L7381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7381) **assignment_expression** `s_hDll = LoadLibraryW( wszPath )`
- [L7381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7381) **call_expression** `LoadLibraryW( wszPath )`
- [L7382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7382) **if_statement** `if( s_hDll )`
- [L7385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7385) **call_expression** `GETPROCADDRESS( s_hDll, ScriptApplyDigitSubstitution, Temp )`
- [L7386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7386) **call_expression** `GETPROCADDRESS( s_hDll, ScriptStringAnalyse, Temp )`
- [L7387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7387) **call_expression** `GETPROCADDRESS( s_hDll, ScriptStringCPtoX, Temp )`
- [L7388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7388) **call_expression** `GETPROCADDRESS( s_hDll, ScriptStringXtoCP, Temp )`
- [L7389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7389) **call_expression** `GETPROCADDRESS( s_hDll, ScriptStringFree, Temp )`
- [L7390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7390) **call_expression** `GETPROCADDRESS( s_hDll, ScriptString_pLogAttr, Temp )`
- [L7391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7391) **call_expression** `GETPROCADDRESS( s_hDll, ScriptString_pcOutChars, Temp )`


### CUniBuffer::Uninitialize — [L7397–7412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7397-L7412)

`void CUniBuffer::Uninitialize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7399) **if_statement** `if( s_hDll )`
- [L7401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7401) **call_expression** `PLACEHOLDERPROC( ScriptApplyDigitSubstitution )`
- [L7402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7402) **call_expression** `PLACEHOLDERPROC( ScriptStringAnalyse )`
- [L7403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7403) **call_expression** `PLACEHOLDERPROC( ScriptStringCPtoX )`
- [L7404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7404) **call_expression** `PLACEHOLDERPROC( ScriptStringXtoCP )`
- [L7405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7405) **call_expression** `PLACEHOLDERPROC( ScriptStringFree )`
- [L7406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7406) **call_expression** `PLACEHOLDERPROC( ScriptString_pLogAttr )`
- [L7407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7407) **call_expression** `PLACEHOLDERPROC( ScriptString_pcOutChars )`
- [L7409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7409) **call_expression** `FreeLibrary( s_hDll )`
- [L7410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7410) **assignment_expression** `s_hDll = NULL`


### CUniBuffer::SetBufferSize — [L7416–7445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7416-L7445)

`bool CUniBuffer::SetBufferSize( int nNewSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7420) **binary_expression** `m_nBufferSize == DXUT_MAX_EDITBOXLENGTH`
- [L7420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7420) **if_statement** `if( m_nBufferSize == DXUT_MAX_EDITBOXLENGTH )`
- [L7421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7421) **return_statement** `return false;`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **binary_expression** `m_nBufferSize * 2`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **binary_expression** `nNewSize * 2`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **binary_expression** `nNewSize < m_nBufferSize * 2`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **binary_expression** `nNewSize == -1`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **binary_expression** `nNewSize == -1 \|\| nNewSize < m_nBufferSize * 2`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **conditional_expression** `( nNewSize == -1 \|\| nNewSize < m_nBufferSize * 2 ) ? ( m_nBufferSize ? m_nBufferSize * 2 : 256 ) : nNewSize * 2`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **conditional_expression** `m_nBufferSize ? m_nBufferSize * 2 : 256`
- [L7423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7423) **init_declarator** `nAllocateSize = ( nNewSize == -1 \|\| nNewSize < m_nBufferSize * 2 ) ? ( m_nBufferSize ? m_nBufferSize * 2 : 256 ) : nNewSize * 2`
- [L7426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7426) **binary_expression** `nAllocateSize > DXUT_MAX_EDITBOXLENGTH`
- [L7426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7426) **if_statement** `if( nAllocateSize > DXUT_MAX_EDITBOXLENGTH )`
- [L7427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7427) **assignment_expression** `nAllocateSize = DXUT_MAX_EDITBOXLENGTH`
- [L7429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7429) **init_declarator** `*pTempBuffer = new WCHAR[nAllocateSize]`
- [L7429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7429) **new_expression** `new WCHAR[nAllocateSize]`
- [L7430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7430) **if_statement** `if( !pTempBuffer )`
- [L7430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7430) **unary_expression** `!pTempBuffer`
- [L7431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7431) **return_statement** `return false;`
- [L7432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7432) **if_statement** `if( m_pwszBuffer )`
- [L7434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7434) **binary_expression** `m_nBufferSize * sizeof(WCHAR)`
- [L7434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7434) **call_expression** `CopyMemory( pTempBuffer, m_pwszBuffer, m_nBufferSize * sizeof(WCHAR) )`
- [L7434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7434) **sizeof_expression** `sizeof(WCHAR)`
- [L7435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7435) **delete_expression** `delete[] m_pwszBuffer`
- [L7439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7439) **binary_expression** `sizeof(WCHAR) * nAllocateSize`
- [L7439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7439) **call_expression** `ZeroMemory( pTempBuffer, sizeof(WCHAR) * nAllocateSize )`
- [L7439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7439) **sizeof_expression** `sizeof(WCHAR)`
- [L7442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7442) **assignment_expression** `m_pwszBuffer = pTempBuffer`
- [L7443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7443) **assignment_expression** `m_nBufferSize = nAllocateSize`
- [L7444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7444) **return_statement** `return true;`


### CUniBuffer::Analyse — [L7451–7481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7451-L7481)

`HRESULT CUniBuffer::Analyse()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7453) **if_statement** `if( m_Analysis )`
- [L7454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7454) **call_expression** `_ScriptStringFree( &m_Analysis )`
- [L7458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7458) **call_expression** `ZeroMemory( &ScriptControl, sizeof(ScriptControl) )`
- [L7458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7458) **sizeof_expression** `sizeof(ScriptControl)`
- [L7459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7459) **call_expression** `ZeroMemory( &ScriptState, sizeof(ScriptState) )`
- [L7459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7459) **sizeof_expression** `sizeof(ScriptState)`
- [L7460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7460) **call_expression** `_ScriptApplyDigitSubstitution ( NULL, &ScriptControl, &ScriptState )`
- [L7462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7462) **if_statement** `if( !m_pFontNode )`
- [L7462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7462) **unary_expression** `!m_pFontNode`
- [L7463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7463) **return_statement** `return E_FAIL;`
- [L7465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7465) **call_expression** `m_pFontNode->pFont->GetDC()`
- [L7465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7465) **conditional_expression** `m_pFontNode->pFont ? m_pFontNode->pFont->GetDC() : NULL`
- [L7465–7477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7465-L7477) **call_expression** `_ScriptStringAnalyse( m_pFontNode->pFont ? m_pFontNode->pFont->GetDC() : NULL, m_pwszBuffer, lstrlenW( m_pwszBuffer ) + 1, // NULL is also analyzed. lstrlenW( m_pwszBuffer ) * 3 / 2 + 16, -1, SSA_BREAK \| SSA_GLYPHS \| SSA_FALLBACK \| SSA_LINK, 0, &ScriptControl, &ScriptState, NULL, NULL, NULL, &m_Analysis )`
- [L7465–7477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7465-L7477) **init_declarator** `hr = _ScriptStringAnalyse( m_pFontNode->pFont ? m_pFontNode->pFont->GetDC() : NULL, m_pwszBuffer, lstrlenW( m_pwszBuffer ) + 1, // NULL is also analyzed. lstrlenW( m_pwszBuffer ) * 3 / 2 + 16, -1, SSA_BREAK \| SSA_GLYPHS \| SSA_FALLBACK \| SSA_LINK, 0, &ScriptControl, &ScriptState, NULL, NULL, NULL, &m_Analysis )`
- [L7467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7467) **binary_expression** `lstrlenW( m_pwszBuffer ) + 1`
- [L7467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7467) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7468) **binary_expression** `lstrlenW( m_pwszBuffer ) * 3`
- [L7468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7468) **binary_expression** `lstrlenW( m_pwszBuffer ) * 3 / 2`
- [L7468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7468) **binary_expression** `lstrlenW( m_pwszBuffer ) * 3 / 2 + 16`
- [L7468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7468) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7470) **binary_expression** `SSA_BREAK \| SSA_GLYPHS`
- [L7470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7470) **binary_expression** `SSA_BREAK \| SSA_GLYPHS \| SSA_FALLBACK`
- [L7470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7470) **binary_expression** `SSA_BREAK \| SSA_GLYPHS \| SSA_FALLBACK \| SSA_LINK`
- [L7478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7478) **call_expression** `SUCCEEDED( hr )`
- [L7478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7478) **if_statement** `if( SUCCEEDED( hr ) )`
- [L7479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7479) **assignment_expression** `m_bAnalyseRequired = false`
- [L7480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7480) **return_statement** `return hr;`


### CUniBuffer::CUniBuffer — [L7485–7497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7485-L7497)

`CUniBuffer::CUniBuffer( int nInitialSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7487) **call_expression** `CUniBuffer::Initialize()`
- [L7489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7489) **assignment_expression** `m_nBufferSize = 0`
- [L7490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7490) **assignment_expression** `m_pwszBuffer = NULL`
- [L7491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7491) **assignment_expression** `m_bAnalyseRequired = true`
- [L7492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7492) **assignment_expression** `m_Analysis = NULL`
- [L7493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7493) **assignment_expression** `m_pFontNode = NULL`
- [L7495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7495) **binary_expression** `nInitialSize > 0`
- [L7495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7495) **if_statement** `if( nInitialSize > 0 )`
- [L7496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7496) **call_expression** `SetBufferSize( nInitialSize )`


### CUniBuffer::~CUniBuffer — [L7501–7506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7501-L7506)

`CUniBuffer::~CUniBuffer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7503) **delete_expression** `delete[] m_pwszBuffer`
- [L7504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7504) **if_statement** `if( m_Analysis )`
- [L7505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7505) **call_expression** `_ScriptStringFree( &m_Analysis )`


### CUniBuffer::operator[] — [L7510–7517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7510-L7517)

`WCHAR& CUniBuffer::operator[]( int n ) // No param checking`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7515) **assignment_expression** `m_bAnalyseRequired = true`
- [L7516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7516) **return_statement** `return m_pwszBuffer[n];`


### CUniBuffer::Clear — [L7521–7525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7521-L7525)

`void CUniBuffer::Clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7523) **assignment_expression** `*m_pwszBuffer = L"<string>"`
- [L7524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7524) **assignment_expression** `m_bAnalyseRequired = true`


### CUniBuffer::InsertChar — [L7532–7566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7532-L7566)

`bool CUniBuffer::InsertChar( int nIndex, WCHAR wChar )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7534) **binary_expression** `nIndex >= 0`
- [L7534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7534) **call_expression** `assert( nIndex >= 0 )`
- [L7536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7536) **binary_expression** `nIndex < 0`
- [L7536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7536) **binary_expression** `nIndex < 0 \|\| nIndex > lstrlenW( m_pwszBuffer )`
- [L7536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7536) **binary_expression** `nIndex > lstrlenW( m_pwszBuffer )`
- [L7536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7536) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7536) **if_statement** `if( nIndex < 0 \|\| nIndex > lstrlenW( m_pwszBuffer ) )`
- [L7537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7537) **return_statement** `return false;`
- [L7540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7540) **binary_expression** `GetTextSize() + 1`
- [L7540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7540) **binary_expression** `GetTextSize() + 1 >= DXUT_MAX_EDITBOXLENGTH`
- [L7540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7540) **call_expression** `GetTextSize()`
- [L7540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7540) **if_statement** `if( GetTextSize() + 1 >= DXUT_MAX_EDITBOXLENGTH )`
- [L7541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7541) **return_statement** `return false;`
- [L7543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7543) **binary_expression** `lstrlenW( m_pwszBuffer ) + 1`
- [L7543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7543) **binary_expression** `lstrlenW( m_pwszBuffer ) + 1 >= m_nBufferSize`
- [L7543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7543) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7543) **if_statement** `if( lstrlenW( m_pwszBuffer ) + 1 >= m_nBufferSize )`
- [L7545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7545) **call_expression** `SetBufferSize( -1 )`
- [L7545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7545) **if_statement** `if( !SetBufferSize( -1 ) )`
- [L7545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7545) **unary_expression** `!SetBufferSize( -1 )`
- [L7546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7546) **return_statement** `return false;`
- [L7549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7549) **binary_expression** `m_nBufferSize >= 2`
- [L7549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7549) **call_expression** `assert( m_nBufferSize >= 2 )`
- [L7552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7552) **binary_expression** `m_pwszBuffer + lstrlenW(m_pwszBuffer)`
- [L7552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7552) **binary_expression** `m_pwszBuffer + lstrlenW(m_pwszBuffer)+1`
- [L7552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7552) **call_expression** `lstrlenW(m_pwszBuffer)`
- [L7552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7552) **init_declarator** `* dest = m_pwszBuffer + lstrlenW(m_pwszBuffer)+1`
- [L7553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7553) **binary_expression** `m_pwszBuffer + nIndex`
- [L7553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7553) **init_declarator** `* stop = m_pwszBuffer + nIndex`
- [L7554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7554) **binary_expression** `dest - 1`
- [L7554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7554) **init_declarator** `* src = dest - 1`
- [L7556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7556) **binary_expression** `dest > stop`
- [L7556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7556) **while_statement** `while( dest > stop )`
- [L7558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7558) **assignment_expression** `*dest-- = *src--`
- [L7558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7558) **update_expression** `dest--`
- [L7558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7558) **update_expression** `src--`
- [L7562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7562) **assignment_expression** `m_pwszBuffer[ nIndex ] = wChar`
- [L7563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7563) **assignment_expression** `m_bAnalyseRequired = true`
- [L7565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7565) **return_statement** `return true;`


### CUniBuffer::RemoveChar — [L7573–7581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7573-L7581)

`bool CUniBuffer::RemoveChar( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7575) **binary_expression** `!lstrlenW( m_pwszBuffer ) \|\| nIndex < 0`
- [L7575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7575) **binary_expression** `!lstrlenW( m_pwszBuffer ) \|\| nIndex < 0 \|\| nIndex >= lstrlenW( m_pwszBuffer )`
- [L7575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7575) **binary_expression** `nIndex < 0`
- [L7575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7575) **binary_expression** `nIndex >= lstrlenW( m_pwszBuffer )`
- [L7575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7575) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7575) **if_statement** `if( !lstrlenW( m_pwszBuffer ) \|\| nIndex < 0 \|\| nIndex >= lstrlenW( m_pwszBuffer ) )`
- [L7575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7575) **unary_expression** `!lstrlenW( m_pwszBuffer )`
- [L7576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7576) **return_statement** `return false;`
- [L7578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7578) **binary_expression** `lstrlenW( m_pwszBuffer ) - nIndex`
- [L7578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7578) **binary_expression** `m_pwszBuffer + nIndex`
- [L7578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7578) **binary_expression** `m_pwszBuffer + nIndex + 1`
- [L7578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7578) **binary_expression** `sizeof(WCHAR) * ( lstrlenW( m_pwszBuffer ) - nIndex )`
- [L7578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7578) **call_expression** `MoveMemory( m_pwszBuffer + nIndex, m_pwszBuffer + nIndex + 1, sizeof(WCHAR) * ( lstrlenW( m_pwszBuffer ) - nIndex ) )`
- [L7578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7578) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7578) **sizeof_expression** `sizeof(WCHAR)`
- [L7579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7579) **assignment_expression** `m_bAnalyseRequired = true`
- [L7580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7580) **return_statement** `return true;`


### CUniBuffer::InsertString — [L7589–7614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7589-L7614)

`bool CUniBuffer::InsertString( int nIndex, const WCHAR *pStr, int nCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7591) **binary_expression** `nIndex >= 0`
- [L7591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7591) **call_expression** `assert( nIndex >= 0 )`
- [L7593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7593) **binary_expression** `nIndex > lstrlenW( m_pwszBuffer )`
- [L7593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7593) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7593) **if_statement** `if( nIndex > lstrlenW( m_pwszBuffer ) )`
- [L7594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7594) **return_statement** `return false;`
- [L7596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7596) **binary_expression** `-1 == nCount`
- [L7596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7596) **if_statement** `if( -1 == nCount )`
- [L7597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7597) **assignment_expression** `nCount = lstrlenW( pStr )`
- [L7597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7597) **call_expression** `lstrlenW( pStr )`
- [L7600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7600) **binary_expression** `GetTextSize() + nCount`
- [L7600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7600) **binary_expression** `GetTextSize() + nCount >= DXUT_MAX_EDITBOXLENGTH`
- [L7600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7600) **call_expression** `GetTextSize()`
- [L7600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7600) **if_statement** `if( GetTextSize() + nCount >= DXUT_MAX_EDITBOXLENGTH )`
- [L7601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7601) **return_statement** `return false;`
- [L7603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7603) **binary_expression** `lstrlenW( m_pwszBuffer ) + nCount`
- [L7603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7603) **binary_expression** `lstrlenW( m_pwszBuffer ) + nCount >= m_nBufferSize`
- [L7603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7603) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7603) **if_statement** `if( lstrlenW( m_pwszBuffer ) + nCount >= m_nBufferSize )`
- [L7605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7605) **binary_expression** `lstrlenW( m_pwszBuffer ) + nCount`
- [L7605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7605) **binary_expression** `lstrlenW( m_pwszBuffer ) + nCount + 1`
- [L7605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7605) **call_expression** `SetBufferSize( lstrlenW( m_pwszBuffer ) + nCount + 1 )`
- [L7605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7605) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7605) **if_statement** `if( !SetBufferSize( lstrlenW( m_pwszBuffer ) + nCount + 1 ) )`
- [L7605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7605) **unary_expression** `!SetBufferSize( lstrlenW( m_pwszBuffer ) + nCount + 1 )`
- [L7606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7606) **return_statement** `return false;`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **binary_expression** `lstrlenW( m_pwszBuffer ) - nIndex`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **binary_expression** `lstrlenW( m_pwszBuffer ) - nIndex + 1`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **binary_expression** `m_pwszBuffer + nIndex`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **binary_expression** `m_pwszBuffer + nIndex + nCount`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **binary_expression** `sizeof(WCHAR) * ( lstrlenW( m_pwszBuffer ) - nIndex + 1 )`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **call_expression** `MoveMemory( m_pwszBuffer + nIndex + nCount, m_pwszBuffer + nIndex, sizeof(WCHAR) * ( lstrlenW( m_pwszBuffer ) - nIndex + 1 ) )`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7609) **sizeof_expression** `sizeof(WCHAR)`
- [L7610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7610) **binary_expression** `m_pwszBuffer + nIndex`
- [L7610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7610) **binary_expression** `nCount * sizeof(WCHAR)`
- [L7610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7610) **call_expression** `CopyMemory( m_pwszBuffer + nIndex, pStr, nCount * sizeof(WCHAR) )`
- [L7610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7610) **sizeof_expression** `sizeof(WCHAR)`
- [L7611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7611) **assignment_expression** `m_bAnalyseRequired = true`
- [L7613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7613) **return_statement** `return true;`


### CUniBuffer::SetText — [L7618–7640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7618-L7640)

`bool CUniBuffer::SetText( LPCWSTR wszText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7620) **binary_expression** `wszText != NULL`
- [L7620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7620) **call_expression** `assert( wszText != NULL )`
- [L7622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7622) **binary_expression** `wcslen( wszText ) + 1`
- [L7622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7622) **call_expression** `int(wcslen( wszText ) + 1)`
- [L7622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7622) **call_expression** `wcslen( wszText )`
- [L7622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7622) **init_declarator** `nRequired = int(wcslen( wszText ) + 1)`
- [L7625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7625) **binary_expression** `nRequired >= DXUT_MAX_EDITBOXLENGTH`
- [L7625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7625) **if_statement** `if( nRequired >= DXUT_MAX_EDITBOXLENGTH )`
- [L7626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7626) **return_statement** `return false;`
- [L7628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7628) **binary_expression** `GetBufferSize() < nRequired`
- [L7628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7628) **call_expression** `GetBufferSize()`
- [L7628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7628) **while_statement** `while( GetBufferSize() < nRequired )`
- [L7629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7629) **call_expression** `SetBufferSize( -1 )`
- [L7629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7629) **if_statement** `if( !SetBufferSize( -1 ) )`
- [L7629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7629) **unary_expression** `!SetBufferSize( -1 )`
- [L7630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7630) **break_statement** `break;`
- [L7632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7632) **binary_expression** `GetBufferSize() >= nRequired`
- [L7632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7632) **call_expression** `GetBufferSize()`
- [L7632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7632) **if_statement** `if( GetBufferSize() >= nRequired )`
- [L7634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7634) **call_expression** `GetBufferSize()`
- [L7634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7634) **call_expression** `StringCchCopyW( m_pwszBuffer, GetBufferSize(), wszText )`
- [L7635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7635) **assignment_expression** `m_bAnalyseRequired = true`
- [L7636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7636) **return_statement** `return true;`
- [L7639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7639) **return_statement** `return false;`


### CUniBuffer::CPtoX — [L7644–7657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7644-L7657)

`HRESULT CUniBuffer::CPtoX( int nCP, BOOL bTrail, int *pX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7646) **call_expression** `assert( pX )`
- [L7647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7647) **assignment_expression** `*pX = 0`
- [L7649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7649) **init_declarator** `hr = S_OK`
- [L7650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7650) **if_statement** `if( m_bAnalyseRequired )`
- [L7651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7651) **assignment_expression** `hr = Analyse()`
- [L7651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7651) **call_expression** `Analyse()`
- [L7653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7653) **call_expression** `SUCCEEDED( hr )`
- [L7653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7653) **if_statement** `if( SUCCEEDED( hr ) )`
- [L7654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7654) **assignment_expression** `hr = _ScriptStringCPtoX( m_Analysis, nCP, bTrail, pX )`
- [L7654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7654) **call_expression** `_ScriptStringCPtoX( m_Analysis, nCP, bTrail, pX )`
- [L7656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7656) **return_statement** `return hr;`


### CUniBuffer::XtoCP — [L7661–7686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7661-L7686)

`HRESULT CUniBuffer::XtoCP( int nX, int *pCP, int *pnTrail )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7663) **binary_expression** `pCP && pnTrail`
- [L7663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7663) **call_expression** `assert( pCP && pnTrail )`
- [L7664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7664) **assignment_expression** `*pCP = 0`
- [L7664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7664) **assignment_expression** `*pnTrail = FALSE`
- [L7666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7666) **init_declarator** `hr = S_OK`
- [L7667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7667) **if_statement** `if( m_bAnalyseRequired )`
- [L7668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7668) **assignment_expression** `hr = Analyse()`
- [L7668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7668) **call_expression** `Analyse()`
- [L7670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7670) **call_expression** `SUCCEEDED( hr )`
- [L7670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7670) **if_statement** `if( SUCCEEDED( hr ) )`
- [L7671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7671) **assignment_expression** `hr = _ScriptStringXtoCP( m_Analysis, nX, pCP, pnTrail )`
- [L7671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7671) **call_expression** `_ScriptStringXtoCP( m_Analysis, nX, pCP, pnTrail )`
- [L7676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7676) **binary_expression** `*pCP == -1`
- [L7676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7676) **binary_expression** `*pCP == -1 && *pnTrail == TRUE`
- [L7676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7676) **binary_expression** `*pnTrail == TRUE`
- [L7676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7676) **if_statement** `if( *pCP == -1 && *pnTrail == TRUE )`
- [L7678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7678) **assignment_expression** `*pCP = 0`
- [L7678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7678) **assignment_expression** `*pnTrail = FALSE`
- [L7680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7680) **binary_expression** `*pCP > lstrlenW( m_pwszBuffer )`
- [L7680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7680) **binary_expression** `*pCP > lstrlenW( m_pwszBuffer ) && *pnTrail == FALSE`
- [L7680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7680) **binary_expression** `*pnTrail == FALSE`
- [L7680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7680) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7680) **if_statement** `if( *pCP > lstrlenW( m_pwszBuffer ) && *pnTrail == FALSE )`
- [L7682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7682) **assignment_expression** `*pCP = lstrlenW( m_pwszBuffer )`
- [L7682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7682) **assignment_expression** `*pnTrail = TRUE`
- [L7682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7682) **call_expression** `lstrlenW( m_pwszBuffer )`
- [L7685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7685) **return_statement** `return hr;`


### CUniBuffer::GetPriorItemPos — [L7690–7717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7690-L7717)

`void CUniBuffer::GetPriorItemPos( int nCP, int *pPrior )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7692) **assignment_expression** `*pPrior = nCP`
- [L7694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7694) **if_statement** `if( m_bAnalyseRequired )`
- [L7695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7695) **call_expression** `Analyse()`
- [L7695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7695) **call_expression** `FAILED( Analyse() )`
- [L7695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7695) **if_statement** `if( FAILED( Analyse() ) )`
- [L7696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7696) **return_statement** `return;`
- [L7698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7698) **call_expression** `_ScriptString_pLogAttr( m_Analysis )`
- [L7698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7698) **init_declarator** `*pLogAttr = _ScriptString_pLogAttr( m_Analysis )`
- [L7699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7699) **if_statement** `if( !pLogAttr )`
- [L7699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7699) **unary_expression** `!pLogAttr`
- [L7700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7700) **return_statement** `return;`
- [L7702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7702) **call_expression** `_ScriptString_pcOutChars( m_Analysis )`
- [L7702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7702) **if_statement** `if( !_ScriptString_pcOutChars( m_Analysis ) )`
- [L7702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7702) **unary_expression** `!_ScriptString_pcOutChars( m_Analysis )`
- [L7703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7703) **return_statement** `return;`
- [L7704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7704) **call_expression** `_ScriptString_pcOutChars( m_Analysis )`
- [L7704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7704) **init_declarator** `nInitial = *_ScriptString_pcOutChars( m_Analysis )`
- [L7705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7705) **binary_expression** `nCP - 1`
- [L7705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7705) **binary_expression** `nCP - 1 < nInitial`
- [L7705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7705) **if_statement** `if( nCP - 1 < nInitial )`
- [L7706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7706) **assignment_expression** `nInitial = nCP - 1`
- [L7706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7706) **binary_expression** `nCP - 1`
- [L7707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7707) **binary_expression** `i > 0`
- [L7707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7707) **for_statement** `for( int i = nInitial; i > 0; --i )`
- [L7707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7707) **init_declarator** `i = nInitial`
- [L7707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7707) **update_expression** `--i`
- [L7708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7708) **if_statement** `if( pLogAttr[i].fWordStop \|\| // Either the fWordStop flag is set ( !pLogAttr[i].fWhiteSpace && // Or the previous char is whitespace but this isn't. pLogAttr[i-1].fWhiteSpace ) )`
- [L7708–7710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7708-L7710) **binary_expression** `pLogAttr[i].fWordStop \|\| // Either the fWordStop flag is set ( !pLogAttr[i].fWhiteSpace && // Or the previous char is whitespace but this isn't. pLogAttr[i-1].fWhiteSpace )`
- [L7709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7709) **unary_expression** `!pLogAttr[i].fWhiteSpace`
- [L7709–7710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7709-L7710) **binary_expression** `!pLogAttr[i].fWhiteSpace && // Or the previous char is whitespace but this isn't. pLogAttr[i-1].fWhiteSpace`
- [L7710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7710) **binary_expression** `i-1`
- [L7712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7712) **assignment_expression** `*pPrior = i`
- [L7713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7713) **return_statement** `return;`
- [L7716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7716) **assignment_expression** `*pPrior = 0`


### CUniBuffer::GetNextItemPos — [L7721–7757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7721-L7757)

`void CUniBuffer::GetNextItemPos( int nCP, int *pPrior )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7723) **assignment_expression** `*pPrior = nCP`
- [L7725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7725) **init_declarator** `hr = S_OK`
- [L7726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7726) **if_statement** `if( m_bAnalyseRequired )`
- [L7727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7727) **assignment_expression** `hr = Analyse()`
- [L7727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7727) **call_expression** `Analyse()`
- [L7728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7728) **call_expression** `FAILED( hr )`
- [L7728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7728) **if_statement** `if( FAILED( hr ) )`
- [L7729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7729) **return_statement** `return;`
- [L7731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7731) **call_expression** `_ScriptString_pLogAttr( m_Analysis )`
- [L7731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7731) **init_declarator** `*pLogAttr = _ScriptString_pLogAttr( m_Analysis )`
- [L7732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7732) **if_statement** `if( !pLogAttr )`
- [L7732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7732) **unary_expression** `!pLogAttr`
- [L7733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7733) **return_statement** `return;`
- [L7735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7735) **call_expression** `_ScriptString_pcOutChars( m_Analysis )`
- [L7735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7735) **if_statement** `if( !_ScriptString_pcOutChars( m_Analysis ) )`
- [L7735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7735) **unary_expression** `!_ScriptString_pcOutChars( m_Analysis )`
- [L7736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7736) **return_statement** `return;`
- [L7737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7737) **call_expression** `_ScriptString_pcOutChars( m_Analysis )`
- [L7737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7737) **init_declarator** `nInitial = *_ScriptString_pcOutChars( m_Analysis )`
- [L7738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7738) **binary_expression** `nCP + 1`
- [L7738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7738) **binary_expression** `nCP + 1 < nInitial`
- [L7738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7738) **if_statement** `if( nCP + 1 < nInitial )`
- [L7739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7739) **assignment_expression** `nInitial = nCP + 1`
- [L7739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7739) **binary_expression** `nCP + 1`
- [L7740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7740) **binary_expression** `*_ScriptString_pcOutChars( m_Analysis ) - 1`
- [L7740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7740) **binary_expression** `i < *_ScriptString_pcOutChars( m_Analysis ) - 1`
- [L7740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7740) **call_expression** `_ScriptString_pcOutChars( m_Analysis )`
- [L7740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7740) **for_statement** `for( int i = nInitial; i < *_ScriptString_pcOutChars( m_Analysis ) - 1; ++i )`
- [L7740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7740) **init_declarator** `i = nInitial`
- [L7740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7740) **update_expression** `++i`
- [L7742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7742) **if_statement** `if( pLogAttr[i].fWordStop ) // Either the fWordStop flag is set`
- [L7744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7744) **assignment_expression** `*pPrior = i`
- [L7745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7745) **return_statement** `return;`
- [L7748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7748) **if_statement** `if( pLogAttr[i].fWhiteSpace && // Or this whitespace but the next char isn't. !pLogAttr[i+1].fWhiteSpace )`
- [L7748–7749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7748-L7749) **binary_expression** `pLogAttr[i].fWhiteSpace && // Or this whitespace but the next char isn't. !pLogAttr[i+1].fWhiteSpace`
- [L7749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7749) **binary_expression** `i+1`
- [L7749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7749) **unary_expression** `!pLogAttr[i+1].fWhiteSpace`
- [L7751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7751) **assignment_expression** `*pPrior = i+1`
- [L7751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7751) **binary_expression** `i+1`
- [L7752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7752) **return_statement** `return;`
- [L7756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7756) **assignment_expression** `*pPrior = *_ScriptString_pcOutChars( m_Analysis ) - 1`
- [L7756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7756) **binary_expression** `*_ScriptString_pcOutChars( m_Analysis ) - 1`
- [L7756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7756) **call_expression** `_ScriptString_pcOutChars( m_Analysis )`


### CDXUTEditBox::ResetCaretBlink — [L7761–7765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7761-L7765)

`void CDXUTEditBox::ResetCaretBlink()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7763) **assignment_expression** `m_bCaretOn = true`
- [L7764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7764) **assignment_expression** `m_dfLastBlink = DXUTGetGlobalTimer()->GetAbsoluteTime()`
- [L7764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7764) **call_expression** `DXUTGetGlobalTimer()`
- [L7764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7764) **call_expression** `DXUTGetGlobalTimer()->GetAbsoluteTime()`


### CDXUTIMEEditBox::Initialize — [L7769–7817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7769-L7817)

`void CDXUTIMEEditBox::Initialize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7771) **if_statement** `if( s_hDllImm32 ) // Only need to do once`
- [L7772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7772) **return_statement** `return;`
- [L7776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7776) **call_expression** `s_CompString.SetBufferSize( MAX_COMPSTRING_SIZE )`
- [L7778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7778) **binary_expression** `MAX_PATH+1`
- [L7779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7779) **binary_expression** `MAX_PATH+1`
- [L7779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7779) **call_expression** `::GetSystemDirectoryW( wszPath, MAX_PATH+1 )`
- [L7779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7779) **if_statement** `if( !::GetSystemDirectoryW( wszPath, MAX_PATH+1 ) )`
- [L7779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7779) **unary_expression** `!::GetSystemDirectoryW( wszPath, MAX_PATH+1 )`
- [L7780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7780) **return_statement** `return;`
- [L7781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7781) **call_expression** `StringCchCatW( wszPath, MAX_PATH, IMM32_DLLNAME )`
- [L7782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7782) **assignment_expression** `s_hDllImm32 = LoadLibraryW( wszPath )`
- [L7782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7782) **call_expression** `LoadLibraryW( wszPath )`
- [L7783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7783) **if_statement** `if( s_hDllImm32 )`
- [L7785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7785) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmLockIMC, Temp )`
- [L7786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7786) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmUnlockIMC, Temp )`
- [L7787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7787) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmLockIMCC, Temp )`
- [L7788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7788) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmUnlockIMCC, Temp )`
- [L7789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7789) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmDisableTextFrameService, Temp )`
- [L7790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7790) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetCompositionStringW, Temp )`
- [L7791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7791) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetCandidateListW, Temp )`
- [L7792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7792) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetContext, Temp )`
- [L7793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7793) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmReleaseContext, Temp )`
- [L7794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7794) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmAssociateContext, Temp )`
- [L7795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7795) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetOpenStatus, Temp )`
- [L7796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7796) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmSetOpenStatus, Temp )`
- [L7797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7797) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetConversionStatus, Temp )`
- [L7798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7798) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetDefaultIMEWnd, Temp )`
- [L7799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7799) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetIMEFileNameA, Temp )`
- [L7800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7800) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmGetVirtualKey, Temp )`
- [L7801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7801) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmNotifyIME, Temp )`
- [L7802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7802) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmSetConversionStatus, Temp )`
- [L7803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7803) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmSimulateHotKey, Temp )`
- [L7804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7804) **call_expression** `GETPROCADDRESS( s_hDllImm32, ImmIsIME, Temp )`
- [L7807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7807) **binary_expression** `MAX_PATH+1`
- [L7807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7807) **call_expression** `::GetSystemDirectoryW( wszPath, MAX_PATH+1 )`
- [L7807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7807) **if_statement** `if( !::GetSystemDirectoryW( wszPath, MAX_PATH+1 ) )`
- [L7807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7807) **unary_expression** `!::GetSystemDirectoryW( wszPath, MAX_PATH+1 )`
- [L7808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7808) **return_statement** `return;`
- [L7809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7809) **call_expression** `StringCchCatW( wszPath, MAX_PATH, VER_DLLNAME )`
- [L7810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7810) **assignment_expression** `s_hDllVer = LoadLibraryW( wszPath )`
- [L7810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7810) **call_expression** `LoadLibraryW( wszPath )`
- [L7811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7811) **if_statement** `if( s_hDllVer )`
- [L7813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7813) **call_expression** `GETPROCADDRESS( s_hDllVer, VerQueryValueA, Temp )`
- [L7814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7814) **call_expression** `GETPROCADDRESS( s_hDllVer, GetFileVersionInfoA, Temp )`
- [L7815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7815) **call_expression** `GETPROCADDRESS( s_hDllVer, GetFileVersionInfoSizeA, Temp )`


### CDXUTIMEEditBox::Uninitialize — [L7821–7866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7821-L7866)

`void CDXUTIMEEditBox::Uninitialize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L7823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7823) **if_statement** `if( s_hDllImm32 )`
- [L7825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7825) **call_expression** `PLACEHOLDERPROC( ImmLockIMC )`
- [L7826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7826) **call_expression** `PLACEHOLDERPROC( ImmUnlockIMC )`
- [L7827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7827) **call_expression** `PLACEHOLDERPROC( ImmLockIMCC )`
- [L7828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7828) **call_expression** `PLACEHOLDERPROC( ImmUnlockIMCC )`
- [L7829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7829) **call_expression** `PLACEHOLDERPROC( ImmDisableTextFrameService )`
- [L7830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7830) **call_expression** `PLACEHOLDERPROC( ImmGetCompositionStringW )`
- [L7831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7831) **call_expression** `PLACEHOLDERPROC( ImmGetCandidateListW )`
- [L7832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7832) **call_expression** `PLACEHOLDERPROC( ImmGetContext )`
- [L7833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7833) **call_expression** `PLACEHOLDERPROC( ImmReleaseContext )`
- [L7834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7834) **call_expression** `PLACEHOLDERPROC( ImmAssociateContext )`
- [L7835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7835) **call_expression** `PLACEHOLDERPROC( ImmGetOpenStatus )`
- [L7836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7836) **call_expression** `PLACEHOLDERPROC( ImmSetOpenStatus )`
- [L7837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L7837) **call_expression** `PLACEHOLDERPROC( ImmGetConversionStatus )`
