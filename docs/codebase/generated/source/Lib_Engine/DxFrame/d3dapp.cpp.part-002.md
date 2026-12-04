# RanSource/Lib_Engine/DxFrame/d3dapp.cpp — part 2

[Back to file index](d3dapp.cpp.md)

- [L979–982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L979-L982) **binary_expression** `rcClientOld.right - rcClientOld.left != m_rcWindowClient.right - m_rcWindowClient.left \|\| rcClientOld.bottom - rcClientOld.top != m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L980) **binary_expression** `m_rcWindowClient.right - m_rcWindowClient.left`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L981) **binary_expression** `rcClientOld.bottom - rcClientOld.top`
- [L981–982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L981-L982) **binary_expression** `rcClientOld.bottom - rcClientOld.top != m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L982) **binary_expression** `m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L986) **assignment_expression** `m_bReady = FALSE`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L988) **assignment_expression** `m_d3dpp.BackBufferWidth = m_rcWindowClient.right - m_rcWindowClient.left`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L988) **binary_expression** `m_rcWindowClient.right - m_rcWindowClient.left`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L989) **assignment_expression** `m_d3dpp.BackBufferHeight = m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L989) **binary_expression** `m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L992) **assignment_expression** `hr = Resize3DEnvironment()`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L992) **call_expression** `FAILED( hr = Resize3DEnvironment() )`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L992) **call_expression** `Resize3DEnvironment()`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L992) **if_statement** `if( FAILED( hr = Resize3DEnvironment() ) )`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L994) **call_expression** `DisplayErrorMsg( D3DAPPERR_RESIZEFAILED, MSGERR_APPMUSTEXIT )`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L995) **return_statement** `return 0;`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L998) **assignment_expression** `m_bReady = TRUE`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1002) **break_statement** `break;`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1004) **case_statement** `case WM_SETCURSOR`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1006) **binary_expression** `m_bActive && m_bReady`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1006) **binary_expression** `m_bActive && m_bReady && !m_bDefWin`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1006) **if_statement** `if( m_bActive && m_bReady && !m_bDefWin )`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1006) **unary_expression** `!m_bDefWin`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1008) **call_expression** `SetCursor( NULL )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1009) **if_statement** `if( m_bShowCursorWhenFullscreen )`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1010) **call_expression** `m_pd3dDevice->ShowCursor( TRUE )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1011) **return_statement** `return TRUE;`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1013) **break_statement** `break;`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1015) **case_statement** `case WM_MOUSEMOVE`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1016) **binary_expression** `m_bActive && m_bReady`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1016) **binary_expression** `m_bActive && m_bReady && m_pd3dDevice != NULL`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1016) **binary_expression** `m_pd3dDevice != NULL`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1016) **if_statement** `if( m_bActive && m_bReady && m_pd3dDevice != NULL )`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1019) **call_expression** `GetCursorPos( &ptCursor )`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1020) **if_statement** `if( !m_bDefWin )`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1020) **unary_expression** `!m_bDefWin`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1021) **call_expression** `ScreenToClient( m_hWndApp, &ptCursor )`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1022) **call_expression** `m_pd3dDevice->SetCursorPosition( ptCursor.x, ptCursor.y, 0L )`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1024) **break_statement** `break;`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1026) **case_statement** `case WM_ENTERMENULOOP`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1028) **call_expression** `Pause(TRUE)`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1029) **break_statement** `break;`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1031) **case_statement** `case WM_EXITMENULOOP`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1032) **call_expression** `Pause(FALSE)`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1033) **break_statement** `break;`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1035) **case_statement** `case WM_CONTEXTMENU`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1037) **binary_expression** `m_bDefWin == FALSE`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1037) **if_statement** `if( m_bDefWin == FALSE )`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1038) **break_statement** `break;`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1039) **break_statement** `break;`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1041) **case_statement** `case WM_NCHITTEST`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1043) **if_statement** `if( !m_bDefWin )`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1043) **unary_expression** `!m_bDefWin`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1044) **return_statement** `return HTCLIENT;`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1046) **break_statement** `break;`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1048) **case_statement** `case WM_POWERBROADCAST`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1049) **switch_statement** `switch( wParam )`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1054) **case_statement** `case PBT_APMQUERYSUSPEND`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1058) **return_statement** `return TRUE;`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1063) **case_statement** `case PBT_APMRESUMESUSPEND`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1067) **return_statement** `return TRUE;`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1069) **break_statement** `break;`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1071) **case_statement** `case WM_SYSCOMMAND`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1073) **switch_statement** `switch( wParam )`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1075) **case_statement** `case SC_MOVE`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1076) **case_statement** `case SC_SIZE`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1077) **case_statement** `case SC_MAXIMIZE`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1078) **case_statement** `case SC_KEYMENU`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1079) **case_statement** `case SC_MONITORPOWER`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1080) **binary_expression** `FALSE == m_bDefWin`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1080) **if_statement** `if( FALSE == m_bDefWin )`
- [L1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1081) **return_statement** `return 1;`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1082) **break_statement** `break;`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1084) **break_statement** `break;`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1086) **case_statement** `case WM_COMMAND`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1087) **break_statement** `break;`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1089) **case_statement** `case WM_KEYUP`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1090) **break_statement** `break;`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1092) **case_statement** `case WM_CLOSE`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1093) **call_expression** `Cleanup3DEnvironment()`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1094) **call_expression** `DestroyMenu( GetMenu(hWnd) )`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1094) **call_expression** `GetMenu(hWnd)`
- [L1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1095) **call_expression** `DestroyWindow( hWnd )`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1096) **call_expression** `PostQuitMessage(0)`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1097) **return_statement** `return 0;`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1100) **call_expression** `DefWindowProc( hWnd, uMsg, wParam, lParam )`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1100) **return_statement** `return DefWindowProc( hWnd, uMsg, wParam, lParam );`


### CD3DApplication::CreateObjects — [L1105–1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1105-L1121)

`HRESULT CD3DApplication::CreateObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1110) **assignment_expression** `hr = InitDeviceObjects()`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1110) **call_expression** `InitDeviceObjects()`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1111) **call_expression** `SUCCEEDED(hr)`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1111) **if_statement** `if( SUCCEEDED(hr) )`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1113) **assignment_expression** `hr = RestoreDeviceObjects()`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1113) **call_expression** `RestoreDeviceObjects()`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1114) **call_expression** `SUCCEEDED(hr)`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1114) **if_statement** `if( SUCCEEDED(hr) )`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1116) **return_statement** `return S_OK;`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1120) **return_statement** `return hr;`


### CD3DApplication::Initialize3DEnvironment — [L1127–1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1127-L1341)

`HRESULT CD3DApplication::Initialize3DEnvironment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1131) **init_declarator** `* pAdapterInfo = &m_Adapters[m_dwAdapter]`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1132) **init_declarator** `* pDeviceInfo = &pAdapterInfo->devices[pAdapterInfo->dwCurrentDevice]`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1133) **init_declarator** `* pModeInfo = &pDeviceInfo->modes[pDeviceInfo->dwCurrentMode]`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1136) **call_expression** `AdjustWindowForChange()`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1139) **call_expression** `SecureZeroMemory( &m_d3dpp, sizeof(m_d3dpp) )`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1139) **sizeof_expression** `sizeof(m_d3dpp)`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1141) **binary_expression** `pDeviceInfo->bWindowed && m_bDefWin`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1141) **if_statement** `if ( pDeviceInfo->bWindowed && m_bDefWin )`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1142) **assignment_expression** `m_d3dpp.Windowed = TRUE`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1144) **assignment_expression** `m_d3dpp.Windowed = FALSE`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1146) **assignment_expression** `m_d3dpp.BackBufferCount = 1`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1147) **if_statement** `if( pDeviceInfo->bWindowed )`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1148) **assignment_expression** `m_d3dpp.MultiSampleType = pDeviceInfo->MultiSampleTypeWindowed`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1150) **assignment_expression** `m_d3dpp.MultiSampleType = pDeviceInfo->MultiSampleTypeFullscreen`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1153) **if_statement** `if( m_bEnableGUI )`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1154) **assignment_expression** `m_d3dpp.SwapEffect = D3DSWAPEFFECT_COPY`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1156) **assignment_expression** `m_d3dpp.SwapEffect = D3DSWAPEFFECT_DISCARD`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1158) **assignment_expression** `m_d3dpp.EnableAutoDepthStencil = m_bUseDepthBuffer`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1159) **assignment_expression** `m_d3dpp.AutoDepthStencilFormat = pModeInfo->DepthStencilFormat`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1160) **assignment_expression** `m_d3dpp.hDeviceWindow = m_hWndApp`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1161) **if_statement** `if( m_bDefWin )`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1163) **assignment_expression** `m_d3dpp.BackBufferWidth = m_rcWindowClient.right - m_rcWindowClient.left`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1163) **binary_expression** `m_rcWindowClient.right - m_rcWindowClient.left`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1164) **assignment_expression** `m_d3dpp.BackBufferHeight = m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1164) **binary_expression** `m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1165) **assignment_expression** `m_d3dpp.BackBufferFormat = pAdapterInfo->d3ddmDesktop.Format`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1166) **assignment_expression** `m_d3dpp.PresentationInterval = D3DPRESENT_INTERVAL_ONE`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1170) **assignment_expression** `m_d3dpp.BackBufferWidth = pModeInfo->Width`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1171) **assignment_expression** `m_d3dpp.BackBufferHeight = pModeInfo->Height`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1172) **assignment_expression** `m_d3dpp.BackBufferFormat = pModeInfo->Format`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1173) **assignment_expression** `m_d3dpp.FullScreen_RefreshRateInHz = pModeInfo->nCurrentHz`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1174) **assignment_expression** `m_d3dpp.PresentationInterval = D3DPRESENT_INTERVAL_IMMEDIATE`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1177) **binary_expression** `pDeviceInfo->d3dCaps.PrimitiveMiscCaps & D3DPMISCCAPS_NULLREFERENCE`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1177) **if_statement** `if( pDeviceInfo->d3dCaps.PrimitiveMiscCaps & D3DPMISCCAPS_NULLREFERENCE )`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1180) **call_expression** `DisplayErrorMsg( D3DAPPERR_NULLREFDEVICE, 0 )`
- [L1184–1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1184-L1186) **assignment_expression** `hr = m_pD3D->CreateDevice( m_dwAdapter, pDeviceInfo->DeviceType, m_hWndFocus, pModeInfo->dwBehavior\|D3DCREATE_MULTITHREADED, &m_d3dpp, &m_pd3dDevice )`
- [L1184–1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1184-L1186) **call_expression** `m_pD3D->CreateDevice( m_dwAdapter, pDeviceInfo->DeviceType, m_hWndFocus, pModeInfo->dwBehavior\|D3DCREATE_MULTITHREADED, &m_d3dpp, &m_pd3dDevice )`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1185) **binary_expression** `pModeInfo->dwBehavior\|D3DCREATE_MULTITHREADED`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1190) **call_expression** `SUCCEEDED(hr)`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1190) **if_statement** `if( SUCCEEDED(hr) )`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1200) **if_statement** `if( m_bDefWin )`
- [L1202–1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1202-L1206) **call_expression** `SetWindowPos( m_hWndApp, HWND_NOTOPMOST, m_rcWindowBounds.left, m_rcWindowBounds.top, ( m_rcWindowBounds.right - m_rcWindowBounds.left ), ( m_rcWindowBounds.bottom - m_rcWindowBounds.top ), SWP_SHOWWINDOW )`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1204) **binary_expression** `m_rcWindowBounds.right - m_rcWindowBounds.left`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1205) **binary_expression** `m_rcWindowBounds.bottom - m_rcWindowBounds.top`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1210) **call_expression** `m_pd3dDevice->GetDeviceCaps( &m_d3dCaps )`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1211) **assignment_expression** `m_dwCreateFlags = pModeInfo->dwBehavior`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1214) **binary_expression** `pDeviceInfo->DeviceType == D3DDEVTYPE_REF`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1214) **if_statement** `if( pDeviceInfo->DeviceType == D3DDEVTYPE_REF )`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1215) **call_expression** `StringCchCopy( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1215) **call_expression** `TEXT("<string>")`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1216) **binary_expression** `pDeviceInfo->DeviceType == D3DDEVTYPE_HAL`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1216) **if_statement** `if( pDeviceInfo->DeviceType == D3DDEVTYPE_HAL )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1217) **call_expression** `StringCchCopy( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1217) **call_expression** `TEXT("<string>")`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1218) **binary_expression** `pDeviceInfo->DeviceType == D3DDEVTYPE_SW`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1218) **if_statement** `if( pDeviceInfo->DeviceType == D3DDEVTYPE_SW )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1219) **call_expression** `StringCchCopy( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1219) **call_expression** `TEXT("<string>")`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1221) **binary_expression** `pModeInfo->dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1221) **if_statement** `if( pModeInfo->dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING && pModeInfo->dwBehavior & D3DCREATE_PUREDEVICE )`
- [L1221–1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1221-L1222) **binary_expression** `pModeInfo->dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING && pModeInfo->dwBehavior & D3DCREATE_PUREDEVICE`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1222) **binary_expression** `pModeInfo->dwBehavior & D3DCREATE_PUREDEVICE`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1224) **binary_expression** `pDeviceInfo->DeviceType == D3DDEVTYPE_HAL`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1224) **if_statement** `if( pDeviceInfo->DeviceType == D3DDEVTYPE_HAL )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1225) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1225) **call_expression** `TEXT("<string>")`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1227) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1227) **call_expression** `TEXT("<string>")`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1229) **binary_expression** `pModeInfo->dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1229) **if_statement** `if( pModeInfo->dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING )`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1231) **binary_expression** `pDeviceInfo->DeviceType == D3DDEVTYPE_HAL`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1231) **if_statement** `if( pDeviceInfo->DeviceType == D3DDEVTYPE_HAL )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1232) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1232) **call_expression** `TEXT("<string>")`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1234) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1234) **call_expression** `TEXT("<string>")`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1236) **binary_expression** `pModeInfo->dwBehavior & D3DCREATE_MIXED_VERTEXPROCESSING`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1236) **if_statement** `if( pModeInfo->dwBehavior & D3DCREATE_MIXED_VERTEXPROCESSING )`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1238) **binary_expression** `pDeviceInfo->DeviceType == D3DDEVTYPE_HAL`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1238) **if_statement** `if( pDeviceInfo->DeviceType == D3DDEVTYPE_HAL )`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1239) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1239) **call_expression** `TEXT("<string>")`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1241) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1241) **call_expression** `TEXT("<string>")`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1243) **binary_expression** `pModeInfo->dwBehavior & D3DCREATE_SOFTWARE_VERTEXPROCESSING`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1243) **if_statement** `if( pModeInfo->dwBehavior & D3DCREATE_SOFTWARE_VERTEXPROCESSING )`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1245) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1245) **call_expression** `TEXT("<string>")`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1248) **binary_expression** `pDeviceInfo->DeviceType == D3DDEVTYPE_HAL`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1248) **if_statement** `if( pDeviceInfo->DeviceType == D3DDEVTYPE_HAL )`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1250) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, TEXT("<string>") )`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1250) **call_expression** `TEXT("<string>")`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1251) **call_expression** `StringCchCat( m_strDeviceStats, STRING_NUM_90, pAdapterInfo->d3dAdapterIdentifier.Description )`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1256) **call_expression** `m_pd3dDevice->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer )`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1257) **call_expression** `pBackBuffer->GetDesc( &m_d3dsdBackBuffer )`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1258) **call_expression** `pBackBuffer->Release()`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1261) **binary_expression** `m_bShowCursorWhenFullscreen && !m_bDefWin`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1261) **if_statement** `if( m_bShowCursorWhenFullscreen && !m_bDefWin )`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1261) **unary_expression** `!m_bDefWin`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1265) **assignment_expression** `hCursor = (HCURSOR)GetClassLongPtr( m_hWndApp, GCLP_HCURSOR )`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1265) **call_expression** `GetClassLongPtr( m_hWndApp, GCLP_HCURSOR )`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1265) **cast_expression** `(HCURSOR)GetClassLongPtr( m_hWndApp, GCLP_HCURSOR )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1267) **assignment_expression** `hCursor = (HCURSOR)GetClassLong( m_hWndApp, GCL_HCURSOR )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1267) **call_expression** `GetClassLong( m_hWndApp, GCL_HCURSOR )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1267) **cast_expression** `(HCURSOR)GetClassLong( m_hWndApp, GCL_HCURSOR )`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1269) **call_expression** `m_pd3dDevice->ShowCursor( TRUE )`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1273) **if_statement** `if( m_bClipCursorWhenFullscreen )`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1275) **if_statement** `if (!m_bDefWin )`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1275) **unary_expression** `!m_bDefWin`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1278) **call_expression** `GetWindowRect( m_hWndApp, &rcWindow )`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1279) **call_expression** `ClipCursor( &rcWindow )`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1283) **call_expression** `ClipCursor( NULL )`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1289) **assignment_expression** `hr = CreateObjects ()`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1289) **call_expression** `CreateObjects ()`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1290) **call_expression** `SUCCEEDED ( hr )`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1290) **if_statement** `if ( SUCCEEDED ( hr ) )`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1292) **assignment_expression** `m_bActive = TRUE`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1293) **return_statement** `return hr;`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1297) **call_expression** `InvalidateDeviceObjects()`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1298) **call_expression** `DeleteDeviceObjects()`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1299) **call_expression** `SAFE_RELEASE( m_pd3dDevice )`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1340) **return_statement** `return hr;`


### CD3DApplication::Resize3DEnvironment — [L1350–1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1350-L1463)

`HRESULT CD3DApplication::Resize3DEnvironment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1355) **assignment_expression** `hr = InvalidateDeviceObjects()`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1355) **call_expression** `FAILED( hr = InvalidateDeviceObjects() )`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1355) **call_expression** `InvalidateDeviceObjects()`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1355) **if_statement** `if( FAILED( hr = InvalidateDeviceObjects() ) )`
- [L1356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1356) **return_statement** `return hr;`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1359) **assignment_expression** `hr = m_pd3dDevice->Reset( &m_d3dpp )`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1359) **call_expression** `FAILED( hr = m_pd3dDevice->Reset( &m_d3dpp ) )`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1359) **call_expression** `m_pd3dDevice->Reset( &m_d3dpp )`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1359) **if_statement** `if( FAILED( hr = m_pd3dDevice->Reset( &m_d3dpp ) ) )`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1361) **binary_expression** `hr==D3DERR_DEVICELOST`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1361) **if_statement** `if( hr==D3DERR_DEVICELOST )`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1363) **init_declarator** `a=0`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1365) **binary_expression** `hr==D3DERR_DRIVERINTERNALERROR`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1365) **if_statement** `if( hr==D3DERR_DRIVERINTERNALERROR )`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1367) **init_declarator** `a=0`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1369) **binary_expression** `hr==D3DERR_INVALIDCALL`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1369) **if_statement** `if( hr==D3DERR_INVALIDCALL )`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1371) **init_declarator** `a=0`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1373) **binary_expression** `hr==D3DERR_OUTOFVIDEOMEMORY`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1373) **if_statement** `if( hr==D3DERR_OUTOFVIDEOMEMORY )`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1375) **init_declarator** `a=0`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1377) **binary_expression** `hr==E_OUTOFMEMORY`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1377) **if_statement** `if( hr==E_OUTOFMEMORY )`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1379) **init_declarator** `a=0`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1383) **assignment_expression** `hr = m_pd3dDevice->TestCooperativeLevel()`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1383) **call_expression** `FAILED( hr = m_pd3dDevice->TestCooperativeLevel() )`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1383) **call_expression** `m_pd3dDevice->TestCooperativeLevel()`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1383) **if_statement** `if( FAILED( hr = m_pd3dDevice->TestCooperativeLevel() ) )`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1385) **binary_expression** `hr==D3DERR_DEVICELOST`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1385) **if_statement** `if( hr==D3DERR_DEVICELOST )`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1387) **init_declarator** `a=0`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1389) **binary_expression** `hr==D3DERR_DEVICENOTRESET`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1389) **if_statement** `if( hr==D3DERR_DEVICENOTRESET )`
- [L1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1391) **init_declarator** `a=0`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1393) **binary_expression** `hr==D3DERR_DRIVERINTERNALERROR`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1393) **if_statement** `if( hr==D3DERR_DRIVERINTERNALERROR )`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1395) **init_declarator** `a=0`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1399) **binary_expression** `D3DERR_DEVICELOST == hr`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1399) **if_statement** `if ( D3DERR_DEVICELOST == hr )`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1402) **return_statement** `return E_FAIL;`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1404) **binary_expression** `D3DERR_DEVICENOTRESET == hr`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1404) **if_statement** `if ( D3DERR_DEVICENOTRESET == hr )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1406) **assignment_expression** `hr = m_pd3dDevice->Reset( &m_d3dpp )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1406) **call_expression** `FAILED( hr = m_pd3dDevice->Reset( &m_d3dpp ) )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1406) **call_expression** `m_pd3dDevice->Reset( &m_d3dpp )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1406) **if_statement** `if( FAILED( hr = m_pd3dDevice->Reset( &m_d3dpp ) ) )`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1409) **return_statement** `return E_FAIL;`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1414) **call_expression** `DXUTSetupCursor()`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1418) **call_expression** `m_pd3dDevice->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer )`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1419) **call_expression** `pBackBuffer->GetDesc( &m_d3dsdBackBuffer )`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1420) **call_expression** `pBackBuffer->Release()`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1423) **binary_expression** `m_bShowCursorWhenFullscreen && !m_bDefWin`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1423) **if_statement** `if( m_bShowCursorWhenFullscreen && !m_bDefWin )`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1423) **unary_expression** `!m_bDefWin`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1427) **assignment_expression** `hCursor = (HCURSOR)GetClassLongPtr( m_hWndApp, GCLP_HCURSOR )`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1427) **call_expression** `GetClassLongPtr( m_hWndApp, GCLP_HCURSOR )`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1427) **cast_expression** `(HCURSOR)GetClassLongPtr( m_hWndApp, GCLP_HCURSOR )`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1429) **assignment_expression** `hCursor = (HCURSOR)GetClassLong( m_hWndApp, GCL_HCURSOR )`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1429) **call_expression** `GetClassLong( m_hWndApp, GCL_HCURSOR )`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1429) **cast_expression** `(HCURSOR)GetClassLong( m_hWndApp, GCL_HCURSOR )`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1431) **call_expression** `m_pd3dDevice->ShowCursor( TRUE )`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1435) **if_statement** `if( m_bClipCursorWhenFullscreen )`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1437) **if_statement** `if (!m_bDefWin )`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1437) **unary_expression** `!m_bDefWin`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1440) **call_expression** `GetWindowRect( m_hWndApp, &rcWindow )`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1441) **call_expression** `ClipCursor( &rcWindow )`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1445) **call_expression** `ClipCursor( NULL )`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1450) **assignment_expression** `hr = RestoreDeviceObjects()`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1450) **call_expression** `RestoreDeviceObjects()`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1451) **call_expression** `FAILED(hr)`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1451) **if_statement** `if( FAILED(hr) )`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1452) **return_statement** `return hr;`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1455) **binary_expression** `FALSE == m_bFrameMoving`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1455) **if_statement** `if( FALSE == m_bFrameMoving )`
- [L1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1457) **assignment_expression** `m_bSingleStep = TRUE`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1458) **call_expression** `DXUtil_Timer( TIMER_START )`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1459) **call_expression** `DXUtil_Timer( TIMER_STOP )`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1462) **return_statement** `return S_OK;`


### CD3DApplication::ToggleFullscreen — [L1472–1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1472-L1555)

`HRESULT CD3DApplication::ToggleFullscreen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1475) **init_declarator** `* pAdapterInfo = &m_Adapters[m_dwAdapter]`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1476) **init_declarator** `* pDeviceInfo = &pAdapterInfo->devices[pAdapterInfo->dwCurrentDevice]`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1477) **init_declarator** `* pModeInfo = &pDeviceInfo->modes[pDeviceInfo->dwCurrentMode]`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1481) **binary_expression** `!m_bDefWin && !pDeviceInfo->bCanDoWindowed`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1481) **if_statement** `if( !m_bDefWin && !pDeviceInfo->bCanDoWindowed )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1481) **unary_expression** `!m_bDefWin`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1481) **unary_expression** `!pDeviceInfo->bCanDoWindowed`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1482) **call_expression** `ForceWindowed()`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1482) **return_statement** `return ForceWindowed();`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1484) **assignment_expression** `m_bReady = FALSE`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1487) **assignment_expression** `m_bDefWin = !m_bDefWin`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1487) **unary_expression** `!m_bDefWin`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1488) **assignment_expression** `pDeviceInfo->bWindowed = m_bDefWin`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1491) **call_expression** `AdjustWindowForChange()`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1494) **assignment_expression** `m_d3dpp.Windowed = pDeviceInfo->bWindowed`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1495) **if_statement** `if( m_bDefWin )`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1496) **assignment_expression** `m_d3dpp.MultiSampleType = pDeviceInfo->MultiSampleTypeWindowed`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1498) **assignment_expression** `m_d3dpp.MultiSampleType = pDeviceInfo->MultiSampleTypeFullscreen`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1500) **assignment_expression** `m_d3dpp.AutoDepthStencilFormat = pModeInfo->DepthStencilFormat`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1501) **assignment_expression** `m_d3dpp.hDeviceWindow = m_hWndApp`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1504) **if_statement** `if( m_bEnableGUI )`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1505) **assignment_expression** `m_d3dpp.SwapEffect = D3DSWAPEFFECT_COPY`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1507) **assignment_expression** `m_d3dpp.SwapEffect = D3DSWAPEFFECT_DISCARD`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1509) **if_statement** `if( m_bDefWin )`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1511) **assignment_expression** `m_d3dpp.BackBufferWidth = m_rcWindowClient.right - m_rcWindowClient.left`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1511) **binary_expression** `m_rcWindowClient.right - m_rcWindowClient.left`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1512) **assignment_expression** `m_d3dpp.BackBufferHeight = m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1512) **binary_expression** `m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1513) **assignment_expression** `m_d3dpp.BackBufferFormat = pAdapterInfo->d3ddmDesktop.Format`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1514) **assignment_expression** `m_d3dpp.FullScreen_RefreshRateInHz = 0`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1515) **assignment_expression** `m_d3dpp.PresentationInterval = D3DPRESENT_INTERVAL_ONE`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1519) **assignment_expression** `m_d3dpp.BackBufferWidth = pModeInfo->Width`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1520) **assignment_expression** `m_d3dpp.BackBufferHeight = pModeInfo->Height`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1521) **assignment_expression** `m_d3dpp.BackBufferFormat = pModeInfo->Format`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1522) **assignment_expression** `m_d3dpp.FullScreen_RefreshRateInHz = pModeInfo->nCurrentHz`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1523) **assignment_expression** `m_d3dpp.PresentationInterval = D3DPRESENT_INTERVAL_IMMEDIATE`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1527) **call_expression** `FAILED( Resize3DEnvironment() )`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1527) **call_expression** `Resize3DEnvironment()`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1527) **if_statement** `if( FAILED( Resize3DEnvironment() ) )`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1529) **if_statement** `if( m_bDefWin )`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1530) **call_expression** `ForceWindowed()`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1530) **return_statement** `return ForceWindowed();`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1532) **return_statement** `return E_FAIL;`
- [L1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1543) **if_statement** `if( m_bDefWin )`
- [L1545–1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1545-L1549) **call_expression** `SetWindowPos( m_hWndApp, HWND_NOTOPMOST, m_rcWindowBounds.left, m_rcWindowBounds.top, ( m_rcWindowBounds.right - m_rcWindowBounds.left ), ( m_rcWindowBounds.bottom - m_rcWindowBounds.top ), SWP_SHOWWINDOW )`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1547) **binary_expression** `m_rcWindowBounds.right - m_rcWindowBounds.left`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1548) **binary_expression** `m_rcWindowBounds.bottom - m_rcWindowBounds.top`
- [L1552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1552) **assignment_expression** `m_bReady = TRUE`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1554) **return_statement** `return S_OK;`


### CD3DApplication::FindDeviceMode — [L1557–1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1557-L1580)

`DWORD CD3DApplication::FindDeviceMode ( DWORD dwWidth, DWORD dwHeight, EMSCREEN_FORMAT emFMT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1560) **init_declarator** `* pAdapterInfo = &m_Adapters[m_dwAdapter]`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1561) **init_declarator** `* pDeviceInfo = &pAdapterInfo->devices[pAdapterInfo->dwCurrentDevice]`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1563) **binary_expression** `i<pDeviceInfo->dwNumModes`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1563) **for_statement** `for ( DWORD i=0; i<pDeviceInfo->dwNumModes; ++i )`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1563) **init_declarator** `i=0`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1563) **update_expression** `++i`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1565) **init_declarator** `&sMode = pDeviceInfo->modes[i]`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1567) **init_declarator** `emDEVFMT = EMSCREEN_F16`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1568) **binary_expression** `sMode.Format==D3DFMT_A8R8G8B8`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1568) **binary_expression** `sMode.Format==D3DFMT_R8G8B8`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1568) **binary_expression** `sMode.Format==D3DFMT_X8R8G8B8`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1568) **binary_expression** `sMode.Format==D3DFMT_X8R8G8B8 \|\| sMode.Format==D3DFMT_A8R8G8B8`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1568) **binary_expression** `sMode.Format==D3DFMT_X8R8G8B8 \|\| sMode.Format==D3DFMT_A8R8G8B8 \|\| sMode.Format==D3DFMT_R8G8B8`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1568) **if_statement** `if ( sMode.Format==D3DFMT_X8R8G8B8 \|\| sMode.Format==D3DFMT_A8R8G8B8 \|\| sMode.Format==D3DFMT_R8G8B8 )`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1570) **assignment_expression** `emDEVFMT = EMSCREEN_F32`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1573) **binary_expression** `emFMT==emDEVFMT`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1573) **if_statement** `if ( emFMT==emDEVFMT )`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1575) **binary_expression** `sMode.Height==dwHeight`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1575) **binary_expression** `sMode.Width==dwWidth`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1575) **binary_expression** `sMode.Width==dwWidth && sMode.Height==dwHeight`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1575) **if_statement** `if ( sMode.Width==dwWidth && sMode.Height==dwHeight )`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1575) **return_statement** `return i;`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1579) **return_statement** `return pDeviceInfo->dwCurrentMode;`


### CD3DApplication::ChangeDeviceMode — [L1582–1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1582-L1656)

`HRESULT CD3DApplication::ChangeDeviceMode ( DWORD dwChangeMode, DWORD dwChangeHz, BOOL bWin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1585) **init_declarator** `* pAdapterInfo = &m_Adapters[m_dwAdapter]`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1586) **init_declarator** `* pDeviceInfo = &pAdapterInfo->devices[pAdapterInfo->dwCurrentDevice]`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1588) **binary_expression** `pDeviceInfo->dwNumModes <= dwChangeMode`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1588) **if_statement** `if ( pDeviceInfo->dwNumModes <= dwChangeMode )`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1588) **return_statement** `return E_FAIL;`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1590) **assignment_expression** `pDeviceInfo->dwCurrentMode = dwChangeMode`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1591) **init_declarator** `* pModeInfo = &pDeviceInfo->modes[pDeviceInfo->dwCurrentMode]`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1592) **assignment_expression** `pModeInfo->nCurrentHz = dwChangeHz`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1594) **binary_expression** `bWin && !pDeviceInfo->bCanDoWindowed`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1594) **if_statement** `if( bWin && !pDeviceInfo->bCanDoWindowed )`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1594) **return_statement** `return E_FAIL;`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1594) **unary_expression** `!pDeviceInfo->bCanDoWindowed`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1596) **assignment_expression** `m_bReady = FALSE`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1598) **assignment_expression** `m_bDefWin = bWin`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1599) **assignment_expression** `pDeviceInfo->bWindowed = m_bDefWin`
- [L1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1602) **assignment_expression** `m_d3dpp.Windowed = pDeviceInfo->bWindowed`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1603) **if_statement** `if( m_bDefWin )`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1604) **assignment_expression** `m_d3dpp.MultiSampleType = pDeviceInfo->MultiSampleTypeWindowed`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1606) **assignment_expression** `m_d3dpp.MultiSampleType = pDeviceInfo->MultiSampleTypeFullscreen`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1608) **assignment_expression** `m_d3dpp.AutoDepthStencilFormat = pModeInfo->DepthStencilFormat`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1609) **assignment_expression** `m_d3dpp.hDeviceWindow = m_hWndApp`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1612) **if_statement** `if( m_bEnableGUI )`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1613) **assignment_expression** `m_d3dpp.SwapEffect = D3DSWAPEFFECT_COPY`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1615) **assignment_expression** `m_d3dpp.SwapEffect = D3DSWAPEFFECT_DISCARD`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1617) **if_statement** `if( m_bDefWin )`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1619) **assignment_expression** `m_d3dpp.BackBufferWidth = m_rcWindowClient.right - m_rcWindowClient.left`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1619) **binary_expression** `m_rcWindowClient.right - m_rcWindowClient.left`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1620) **assignment_expression** `m_d3dpp.BackBufferHeight = m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1620) **binary_expression** `m_rcWindowClient.bottom - m_rcWindowClient.top`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1621) **assignment_expression** `m_d3dpp.BackBufferFormat = pAdapterInfo->d3ddmDesktop.Format`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1622) **assignment_expression** `m_d3dpp.FullScreen_RefreshRateInHz = 0`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1626) **assignment_expression** `m_d3dpp.BackBufferWidth = pModeInfo->Width`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1627) **assignment_expression** `m_d3dpp.BackBufferHeight = pModeInfo->Height`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1628) **assignment_expression** `m_d3dpp.BackBufferFormat = pModeInfo->Format`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1629) **assignment_expression** `m_d3dpp.FullScreen_RefreshRateInHz = pModeInfo->nCurrentHz`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1633) **call_expression** `FAILED( Resize3DEnvironment() )`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1633) **call_expression** `Resize3DEnvironment()`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1633) **if_statement** `if( FAILED( Resize3DEnvironment() ) )`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1634) **return_statement** `return E_FAIL;`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1644) **if_statement** `if( m_bDefWin )`
- [L1646–1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1646-L1650) **call_expression** `SetWindowPos( m_hWndApp, HWND_NOTOPMOST, m_rcWindowBounds.left, m_rcWindowBounds.top, ( m_rcWindowBounds.right - m_rcWindowBounds.left ), ( m_rcWindowBounds.bottom - m_rcWindowBounds.top ), SWP_SHOWWINDOW )`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1648) **binary_expression** `m_rcWindowBounds.right - m_rcWindowBounds.left`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1649) **binary_expression** `m_rcWindowBounds.bottom - m_rcWindowBounds.top`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1653) **assignment_expression** `m_bReady = TRUE`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1655) **return_statement** `return S_OK;`


### CD3DApplication::ForceWindowed — [L1664–1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1664-L1726)

`HRESULT CD3DApplication::ForceWindowed()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1667) **init_declarator** `* pAdapterInfoCur = &m_Adapters[m_dwAdapter]`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1668) **init_declarator** `* pDeviceInfoCur = &pAdapterInfoCur->devices[pAdapterInfoCur->dwCurrentDevice]`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1669) **init_declarator** `bFoundDevice = FALSE`
- [L1671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1671) **if_statement** `if( pDeviceInfoCur->bCanDoWindowed )`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1673) **assignment_expression** `bFoundDevice = TRUE`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1682) **assignment_expression** `dwAdapter = 0`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1682) **binary_expression** `dwAdapter < m_dwNumAdapters`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1682) **for_statement** `for( dwAdapter = 0; dwAdapter < m_dwNumAdapters; dwAdapter++ )`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1682) **update_expression** `dwAdapter++`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1684) **assignment_expression** `pAdapterInfo = &m_Adapters[dwAdapter]`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1685) **assignment_expression** `dwDevice = 0`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1685) **binary_expression** `dwDevice < pAdapterInfo->dwNumDevices`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1685) **for_statement** `for( dwDevice = 0; dwDevice < pAdapterInfo->dwNumDevices; dwDevice++ )`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1685) **update_expression** `dwDevice++`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1687) **assignment_expression** `pDeviceInfo = &pAdapterInfo->devices[dwDevice]`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1688) **if_statement** `if( pDeviceInfo->bCanDoWindowed )`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1690) **assignment_expression** `m_dwAdapter = dwAdapter`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1691) **assignment_expression** `pDeviceInfoCur = pDeviceInfo`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1692) **assignment_expression** `pAdapterInfo->dwCurrentDevice = dwDevice`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1693) **assignment_expression** `bFoundDevice = TRUE`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1694) **break_statement** `break;`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1697) **if_statement** `if( bFoundDevice )`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1698) **break_statement** `break;`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1702) **if_statement** `if( !bFoundDevice )`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1702) **unary_expression** `!bFoundDevice`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1703) **return_statement** `return E_FAIL;`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1705) **assignment_expression** `pDeviceInfoCur->bWindowed = TRUE`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1706) **assignment_expression** `m_bDefWin = TRUE`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1710) **assignment_expression** `m_bReady = FALSE`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1713) **call_expression** `InvalidateDeviceObjects()`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1714) **call_expression** `DeleteDeviceObjects()`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1717) **binary_expression** `m_pd3dDevice->Release() > 0L`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1717) **call_expression** `m_pd3dDevice->Release()`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1717) **if_statement** `if( m_pd3dDevice->Release() > 0L )`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1718) **call_expression** `DisplayErrorMsg( D3DAPPERR_NONZEROREFCOUNT, MSGERR_APPMUSTEXIT )`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1718) **return_statement** `return DisplayErrorMsg( D3DAPPERR_NONZEROREFCOUNT, MSGERR_APPMUSTEXIT );`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1721) **assignment_expression** `hr = Initialize3DEnvironment()`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1721) **call_expression** `FAILED( hr = Initialize3DEnvironment() )`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1721) **call_expression** `Initialize3DEnvironment()`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1721) **if_statement** `if( FAILED( hr = Initialize3DEnvironment() ) )`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1722) **call_expression** `DisplayErrorMsg( hr, MSGERR_APPMUSTEXIT )`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1722) **return_statement** `return DisplayErrorMsg( hr, MSGERR_APPMUSTEXIT );`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1723) **assignment_expression** `m_bReady = TRUE`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1725) **return_statement** `return S_OK;`


### CD3DApplication::AdjustWindowForChange — [L1738–1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1738-L1751)

`HRESULT CD3DApplication::AdjustWindowForChange()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1740) **if_statement** `if( m_bDefWin )`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1743) **call_expression** `SetWindowLong( m_hWndApp, GWL_STYLE, m_dwWindowStyle )`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1748) **binary_expression** `WS_POPUP\|WS_SYSMENU`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1748) **binary_expression** `WS_POPUP\|WS_SYSMENU\|WS_VISIBLE`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1748) **call_expression** `SetWindowLong( m_hWndApp, GWL_STYLE, WS_POPUP\|WS_SYSMENU\|WS_VISIBLE )`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1750) **return_statement** `return S_OK;`


### CD3DApplication::UserSelectNewDevice — [L1761–1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1761-L1808)

`HRESULT CD3DApplication::UserSelectNewDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1807) **return_statement** `return S_OK;`


### CD3DApplication::SelectDeviceProc — [L1817–2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L1817-L2076)

`INT_PTR CALLBACK CD3DApplication::SelectDeviceProc( HWND hDlg, UINT msg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2075) **return_statement** `return FALSE;`


### CD3DApplication::Run — [L2085–2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2085-L2126)

`INT CD3DApplication::Run()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2093) **assignment_expression** `msg.message = WM_NULL`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2094) **call_expression** `PeekMessage( &msg, NULL, 0U, 0U, PM_NOREMOVE )`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2096) **binary_expression** `WM_QUIT != msg.message`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2096) **while_statement** `while( WM_QUIT != msg.message )`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2100) **if_statement** `if( m_bActive )`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2101) **assignment_expression** `bGotMsg = PeekMessage( &msg, NULL, 0U, 0U, PM_REMOVE )`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2101) **call_expression** `PeekMessage( &msg, NULL, 0U, 0U, PM_REMOVE )`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2103) **assignment_expression** `bGotMsg = GetMessage( &msg, NULL, 0U, 0U )`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2103) **call_expression** `GetMessage( &msg, NULL, 0U, 0U )`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2105) **if_statement** `if( bGotMsg )`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2117) **binary_expression** `m_bActive && m_bReady`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2117) **if_statement** `if( m_bActive && m_bReady )`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2119) **call_expression** `FAILED( Render3DEnvironment() )`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2119) **call_expression** `Render3DEnvironment()`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2119) **if_statement** `if( FAILED( Render3DEnvironment() ) )`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2120) **call_expression** `SendMessage( m_hWndApp, WM_CLOSE, 0, 0 )`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2125) **cast_expression** `(INT)msg.wParam`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2125) **return_statement** `return (INT)msg.wParam;`


### CD3DApplication::FrameMove3DEnvironment — [L2129–2174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2129-L2174)

`HRESULT CD3DApplication::FrameMove3DEnvironment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2134) **call_expression** `DXUtil_Timer( TIMER_GETAPPTIME )`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2134) **init_declarator** `fAppTime = DXUtil_Timer( TIMER_GETAPPTIME )`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2135) **call_expression** `DXUtil_Timer( TIMER_GETELAPSEDTIME )`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2135) **init_declarator** `fElapsedAppTime = DXUtil_Timer( TIMER_GETELAPSEDTIME )`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2136) **binary_expression** `( 0.0f == fElapsedAppTime ) && m_bFrameMoving`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2136) **binary_expression** `0.0f == fElapsedAppTime`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2136) **if_statement** `if( ( 0.0f == fElapsedAppTime ) && m_bFrameMoving )`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2137) **return_statement** `return S_OK;`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2140) **binary_expression** `m_bFrameMoving \|\| m_bSingleStep`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2140) **if_statement** `if( m_bFrameMoving \|\| m_bSingleStep )`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2143) **assignment_expression** `m_fTime = fAppTime`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2144) **assignment_expression** `m_fElapsedTime = fElapsedAppTime`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2147) **assignment_expression** `hr = FrameMove()`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2147) **call_expression** `FAILED( hr = FrameMove() )`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2147) **call_expression** `FrameMove()`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2147) **if_statement** `if( FAILED( hr = FrameMove() ) )`
- [L2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2148) **return_statement** `return hr;`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2150) **call_expression** `Sleep( 20 )`
- [L2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2152) **assignment_expression** `m_bSingleStep = FALSE`
- [L2158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2158) **init_declarator** `fLastTime = 0.0f`
- [L2159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2159) **init_declarator** `dwFrames = 0L`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2160) **call_expression** `DXUtil_Timer( TIMER_GETABSOLUTETIME )`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2160) **init_declarator** `fTime = DXUtil_Timer( TIMER_GETABSOLUTETIME )`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2161) **update_expression** `++dwFrames`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2164) **binary_expression** `fTime - fLastTime`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2164) **binary_expression** `fTime - fLastTime > 1.0f`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2164) **if_statement** `if( fTime - fLastTime > 1.0f )`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2166) **assignment_expression** `m_fFPS = dwFrames / (fTime - fLastTime)`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2166) **binary_expression** `dwFrames / (fTime - fLastTime)`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2166) **binary_expression** `fTime - fLastTime`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2167) **assignment_expression** `fLastTime = fTime`
- [L2168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2168) **assignment_expression** `dwFrames = 0L`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2173) **return_statement** `return S_OK;`


### CD3DApplication::Render3DEnvironment — [L2180–2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2180-L2396)

`HRESULT CD3DApplication::Render3DEnvironment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2185) **assignment_expression** `hr = m_pd3dDevice->TestCooperativeLevel()`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2185) **call_expression** `FAILED( hr = m_pd3dDevice->TestCooperativeLevel() )`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2185) **call_expression** `m_pd3dDevice->TestCooperativeLevel()`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2185) **if_statement** `if( FAILED( hr = m_pd3dDevice->TestCooperativeLevel() ) )`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2188) **binary_expression** `D3DERR_DEVICELOST == hr`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2188) **if_statement** `if( D3DERR_DEVICELOST == hr )`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2191) **call_expression** `Sleep( 50 )`
- [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2192) **return_statement** `return S_OK;`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2196) **binary_expression** `D3DERR_DEVICENOTRESET == hr`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2196) **if_statement** `if( D3DERR_DEVICENOTRESET == hr )`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2200) **if_statement** `if( m_bDefWin )`
- [L2202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2202) **init_declarator** `* pAdapterInfo = &m_Adapters[m_dwAdapter]`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2203) **call_expression** `m_pD3D->GetAdapterDisplayMode( m_dwAdapter, &pAdapterInfo->d3ddmDesktop )`
- [L2204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2204) **assignment_expression** `m_d3dpp.BackBufferFormat = pAdapterInfo->d3ddmDesktop.Format`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2207) **assignment_expression** `hr = Resize3DEnvironment()`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2207) **call_expression** `FAILED( hr = Resize3DEnvironment() )`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2207) **call_expression** `Resize3DEnvironment()`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2207) **if_statement** `if( FAILED( hr = Resize3DEnvironment() ) )`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2207) **return_statement** `return hr;`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2209) **return_statement** `return hr;`
- [L2212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2212) **init_declarator** `fBeforeTime = 0.0f`
- [L2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2213) **init_declarator** `fCurrentTime = 0.0f`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2214) **init_declarator** `fTimeDelta = 0.0f`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2216) **binary_expression** `!m_bDefWin \|\| g_bFRAME_LIMIT`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2216) **if_statement** `if( !m_bDefWin \|\| g_bFRAME_LIMIT )`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2216) **unary_expression** `!m_bDefWin`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2219) **assignment_expression** `fCurrentTime = DXUtil_Timer( TIMER_GETAPPTIME )`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2219) **call_expression** `DXUtil_Timer( TIMER_GETAPPTIME )`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2222) **assignment_expression** `fTimeDelta = fBeforeTime+0.033f`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2222) **binary_expression** `fBeforeTime+0.033f`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2225) **binary_expression** `fBeforeTime == 0.0f`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2225) **binary_expression** `fBeforeTime == 0.0f \|\| fCurrentTime >= fTimeDelta`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2225) **binary_expression** `fCurrentTime >= fTimeDelta`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2225) **if_statement** `if( fBeforeTime == 0.0f \|\| fCurrentTime >= fTimeDelta )`
- [L2229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2229) **assignment_expression** `fBeforeTime = fCurrentTime`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2233) **call_expression** `Sleep(0)`
- [L2234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2234) **return_statement** `return S_OK;`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2239) **call_expression** `DXUtil_Timer( TIMER_GETAPPTIME )`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2239) **init_declarator** `fAppTime = DXUtil_Timer( TIMER_GETAPPTIME )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2240) **call_expression** `DXUtil_Timer( TIMER_GETELAPSEDTIME )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2240) **init_declarator** `fElapsedAppTime = DXUtil_Timer( TIMER_GETELAPSEDTIME )`
- [L2242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2242) **binary_expression** `( 0.0f == fElapsedAppTime ) && m_bFrameMoving`
- [L2242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2242) **binary_expression** `0.0f == fElapsedAppTime`
- [L2242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2242) **if_statement** `if( ( 0.0f == fElapsedAppTime ) && m_bFrameMoving )`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2243) **return_statement** `return S_OK;`
- [L2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2246) **binary_expression** `m_bFrameMoving \|\| m_bSingleStep`
- [L2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2246) **if_statement** `if( m_bFrameMoving \|\| m_bSingleStep )`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2249) **assignment_expression** `m_fTime = fAppTime`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2250) **assignment_expression** `m_fElapsedTime = fElapsedAppTime`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2253) **assignment_expression** `hr = FrameMove()`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2253) **call_expression** `FAILED( hr = FrameMove() )`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2253) **call_expression** `FrameMove()`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2253) **if_statement** `if( FAILED( hr = FrameMove() ) )`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2254) **return_statement** `return hr;`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2256) **assignment_expression** `m_bSingleStep = FALSE`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2260) **assignment_expression** `hr = Render()`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2260) **call_expression** `FAILED( hr = Render() )`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2260) **call_expression** `Render()`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2260) **if_statement** `if( FAILED( hr = Render() ) )`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2261) **return_statement** `return hr;`
- [L2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2264) **call_expression** `Present()`
- [L2269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2269) **init_declarator** `fLastTime = 0.0f`
- [L2270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2270) **init_declarator** `dwFrames = 0L`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2271) **call_expression** `DXUtil_Timer( TIMER_GETABSOLUTETIME )`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2271) **init_declarator** `fTime = DXUtil_Timer( TIMER_GETABSOLUTETIME )`
- [L2272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2272) **update_expression** `++dwFrames`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2275) **binary_expression** `fTime - fLastTime`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2275) **binary_expression** `fTime - fLastTime > 1.0f`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2275) **if_statement** `if( fTime - fLastTime > 1.0f )`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2277) **assignment_expression** `m_fFPS = dwFrames / (fTime - fLastTime)`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2277) **binary_expression** `dwFrames / (fTime - fLastTime)`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2277) **binary_expression** `fTime - fLastTime`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2278) **assignment_expression** `fLastTime = fTime`
- [L2279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2279) **assignment_expression** `dwFrames = 0L`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2284) **call_expression** `m_pD3D->GetAdapterDisplayMode(m_dwAdapter, &mode)`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2286) **call_expression** `_T("<string>")`
- [L2286–2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2286-L2288) **call_expression** `_stprintf( m_strFrameStats, _T("<string>"), m_fFPS, m_d3dsdBackBuffer.Width, m_d3dsdBackBuffer.Height, mode.Format==D3DFMT_X8R8G8B8?32:16 )`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2288) **binary_expression** `mode.Format==D3DFMT_X8R8G8B8`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2288) **conditional_expression** `mode.Format==D3DFMT_X8R8G8B8?32:16`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2289) **init_declarator** `* pAdapterInfo = &m_Adapters[m_dwAdapter]`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2290) **init_declarator** `* pDeviceInfo = &pAdapterInfo->devices[pAdapterInfo->dwCurrentDevice]`
- [L2291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2291) **init_declarator** `* pModeInfo = &pDeviceInfo->modes[pDeviceInfo->dwCurrentMode]`
- [L2292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2292) **if_statement** `if( m_bUseDepthBuffer )`
- [L2294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2294) **switch_statement** `switch( pModeInfo->DepthStencilFormat )`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2296) **case_statement** `case D3DFMT_D16`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2297) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2297) **call_expression** `_T("<string>")`
- [L2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2298) **break_statement** `break;`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2299) **case_statement** `case D3DFMT_D15S1`
- [L2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2300) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2300) **call_expression** `_T("<string>")`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2301) **break_statement** `break;`
- [L2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2302) **case_statement** `case D3DFMT_D24X8`
- [L2303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2303) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2303) **call_expression** `_T("<string>")`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2304) **break_statement** `break;`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2305) **case_statement** `case D3DFMT_D24S8`
- [L2306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2306) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2306) **call_expression** `_T("<string>")`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2307) **break_statement** `break;`
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2308) **case_statement** `case D3DFMT_D24X4S4`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2309) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2309) **call_expression** `_T("<string>")`
- [L2310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2310) **break_statement** `break;`
- [L2311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2311) **case_statement** `case D3DFMT_D32`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2312) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2312) **call_expression** `_T("<string>")`
- [L2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2313) **break_statement** `break;`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2318) **if_statement** `if( m_bDefWin )`
- [L2319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2319) **assignment_expression** `MultiSampleType = pDeviceInfo->MultiSampleTypeWindowed`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2321) **assignment_expression** `MultiSampleType = pDeviceInfo->MultiSampleTypeFullscreen`
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2323) **switch_statement** `switch( MultiSampleType )`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2325) **case_statement** `case D3DMULTISAMPLE_2_SAMPLES`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2326) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2326) **call_expression** `_T("<string>")`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2327) **break_statement** `break;`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2328) **case_statement** `case D3DMULTISAMPLE_3_SAMPLES`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2329) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2329) **call_expression** `_T("<string>")`
- [L2330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2330) **break_statement** `break;`
- [L2331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2331) **case_statement** `case D3DMULTISAMPLE_4_SAMPLES`
- [L2332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2332) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2332) **call_expression** `_T("<string>")`
- [L2333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2333) **break_statement** `break;`
- [L2334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2334) **case_statement** `case D3DMULTISAMPLE_5_SAMPLES`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2335) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2335) **call_expression** `_T("<string>")`
- [L2336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2336) **break_statement** `break;`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2337) **case_statement** `case D3DMULTISAMPLE_6_SAMPLES`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2338) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2338) **call_expression** `_T("<string>")`
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2339) **break_statement** `break;`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2340) **case_statement** `case D3DMULTISAMPLE_7_SAMPLES`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2341) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2341) **call_expression** `_T("<string>")`
- [L2342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2342) **break_statement** `break;`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2343) **case_statement** `case D3DMULTISAMPLE_8_SAMPLES`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2344) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2344) **call_expression** `_T("<string>")`
- [L2345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2345) **break_statement** `break;`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2346) **case_statement** `case D3DMULTISAMPLE_9_SAMPLES`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2347) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2347) **call_expression** `_T("<string>")`
- [L2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2348) **break_statement** `break;`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2349) **case_statement** `case D3DMULTISAMPLE_10_SAMPLES`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2350) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2350) **call_expression** `_T("<string>")`
- [L2351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2351) **break_statement** `break;`
- [L2352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2352) **case_statement** `case D3DMULTISAMPLE_11_SAMPLES`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2353) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2353) **call_expression** `_T("<string>")`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2354) **break_statement** `break;`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2355) **case_statement** `case D3DMULTISAMPLE_12_SAMPLES`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2356) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2356) **call_expression** `_T("<string>")`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2357) **break_statement** `break;`
- [L2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2358) **case_statement** `case D3DMULTISAMPLE_13_SAMPLES`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2359) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2359) **call_expression** `_T("<string>")`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2360) **break_statement** `break;`
- [L2361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2361) **case_statement** `case D3DMULTISAMPLE_14_SAMPLES`
- [L2362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2362) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2362) **call_expression** `_T("<string>")`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2363) **break_statement** `break;`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2364) **case_statement** `case D3DMULTISAMPLE_15_SAMPLES`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2365) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2365) **call_expression** `_T("<string>")`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2366) **break_statement** `break;`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2367) **case_statement** `case D3DMULTISAMPLE_16_SAMPLES`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2368) **call_expression** `StringCchCat( m_strFrameStats, STRING_NUM_90, _T("<string>") )`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2368) **call_expression** `_T("<string>")`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2369) **break_statement** `break;`
- [L2395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2395) **return_statement** `return S_OK;`


### CD3DApplication::Present — [L2402–2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2402-L2420)

`VOID CD3DApplication::Present()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2404) **if_statement** `if( m_bVisibleGUI )`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2406) **init_declarator** `rcTop = { 0, 0, m_d3dsdBackBuffer.Width, m_rtBoundGUI.top }`
- [L2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2407) **init_declarator** `rcBottom = { 0, m_rtBoundGUI.bottom, m_d3dsdBackBuffer.Width, m_d3dsdBackBuffer.Height }`
- [L2408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2408) **init_declarator** `rcLeft = { 0, m_rtBoundGUI.top, m_rtBoundGUI.left, m_rtBoundGUI.bottom }`
- [L2409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2409) **init_declarator** `rcRight = { m_rtBoundGUI.right, m_rtBoundGUI.top, m_d3dsdBackBuffer.Width, m_rtBoundGUI.bottom }`
- [L2411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2411) **call_expression** `m_pd3dDevice->Present( &rcTop, &rcTop, NULL, NULL )`
- [L2412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2412) **call_expression** `m_pd3dDevice->Present( &rcBottom, &rcBottom, NULL, NULL )`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2413) **call_expression** `m_pd3dDevice->Present( &rcLeft, &rcLeft, NULL, NULL )`
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2414) **call_expression** `m_pd3dDevice->Present( &rcRight, &rcRight, NULL, NULL )`
- [L2418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2418) **call_expression** `m_pd3dDevice->Present( NULL, NULL, NULL, NULL )`


### CD3DApplication::Pause — [L2429–2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2429-L2450)

`VOID CD3DApplication::Pause( BOOL bPause )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2431) **init_declarator** `dwAppPausedCount = 0L`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2433) **assignment_expression** `dwAppPausedCount += ( bPause ? +1 : -1 )`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2433) **conditional_expression** `bPause ? +1 : -1`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2434) **assignment_expression** `m_bReady = ( dwAppPausedCount ? FALSE : TRUE )`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2434) **conditional_expression** `dwAppPausedCount ? FALSE : TRUE`
- [L2437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2437) **binary_expression** `1 == dwAppPausedCount`
- [L2437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2437) **binary_expression** `bPause && ( 1 == dwAppPausedCount )`
- [L2437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2437) **if_statement** `if( bPause && ( 1 == dwAppPausedCount ) )`
- [L2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2440) **if_statement** `if( m_bFrameMoving )`
- [L2441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2441) **call_expression** `DXUtil_Timer( TIMER_STOP )`
- [L2444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2444) **binary_expression** `0 == dwAppPausedCount`
- [L2444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2444) **if_statement** `if( 0 == dwAppPausedCount )`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2447) **if_statement** `if( m_bFrameMoving )`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2448) **call_expression** `DXUtil_Timer( TIMER_START )`


### CD3DApplication::Cleanup3DEnvironment — [L2459–2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2459-L2477)

`VOID CD3DApplication::Cleanup3DEnvironment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2461) **assignment_expression** `m_bActive = FALSE`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2462) **assignment_expression** `m_bReady = FALSE`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2464) **if_statement** `if( m_pd3dDevice )`
- [L2466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2466) **call_expression** `InvalidateDeviceObjects()`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2467) **call_expression** `DeleteDeviceObjects()`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2469) **call_expression** `m_pd3dDevice->Release()`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2470) **call_expression** `m_pD3D->Release()`
- [L2472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2472) **assignment_expression** `m_pd3dDevice = NULL`
- [L2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2473) **assignment_expression** `m_pD3D = NULL`
- [L2476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2476) **call_expression** `FinalCleanup()`


### CD3DApplication::DisplayErrorMsg — [L2486–2597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2486-L2597)

`HRESULT CD3DApplication::DisplayErrorMsg( HRESULT hr, DWORD dwType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2490) **switch_statement** `switch( hr )`
- [L2492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2492) **case_statement** `case D3DAPPERR_NODIRECT3D`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2493) **call_expression** `_T("<string>")`
- [L2493–2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2493-L2498) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") _T("<string>") _T("<string>") _T("<string>") _T("<string>") )`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2494) **call_expression** `_T("<string>")`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2495) **call_expression** `_T("<string>")`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2496) **call_expression** `_T("<string>")`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2497) **call_expression** `_T("<string>")`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2498) **call_expression** `_T("<string>")`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2499) **break_statement** `break;`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2501) **case_statement** `case D3DAPPERR_NOCOMPATIBLEDEVICES`
- [L2502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2502) **call_expression** `_T("<string>")`
- [L2502–2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2502-L2503) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") )`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2503) **call_expression** `_T("<string>")`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2504) **break_statement** `break;`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2506) **case_statement** `case D3DAPPERR_NOWINDOWABLEDEVICES`
- [L2507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2507) **call_expression** `_T("<string>")`
- [L2507–2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2507-L2511) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") _T("<string>") _T("<string>") _T("<string>") )`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2508) **call_expression** `_T("<string>")`
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2509) **call_expression** `_T("<string>")`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2510) **call_expression** `_T("<string>")`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2511) **call_expression** `_T("<string>")`
- [L2512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2512) **break_statement** `break;`
- [L2514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2514) **case_statement** `case D3DAPPERR_NOHARDWAREDEVICE`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2515) **call_expression** `_T("<string>")`
- [L2515–2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2515-L2516) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") )`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2516) **call_expression** `_T("<string>")`
- [L2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2517) **break_statement** `break;`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2519) **case_statement** `case D3DAPPERR_HALNOTCOMPATIBLE`
- [L2520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2520) **call_expression** `_T("<string>")`
- [L2520–2522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2520-L2522) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") _T("<string>") )`
- [L2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2521) **call_expression** `_T("<string>")`
- [L2522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2522) **call_expression** `_T("<string>")`
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2523) **break_statement** `break;`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2525) **case_statement** `case D3DAPPERR_NOWINDOWEDHAL`
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2526) **call_expression** `_T("<string>")`
- [L2526–2527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2526-L2527) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") )`
- [L2527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2527) **call_expression** `_T("<string>")`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2528) **break_statement** `break;`
- [L2530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2530) **case_statement** `case D3DAPPERR_NODESKTOPHAL`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2531) **call_expression** `_T("<string>")`
- [L2531–2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2531-L2533) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") _T("<string>") )`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2532) **call_expression** `_T("<string>")`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2533) **call_expression** `_T("<string>")`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2534) **break_statement** `break;`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2536) **case_statement** `case D3DAPPERR_NOHALTHISMODE`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2537) **call_expression** `_T("<string>")`
- [L2537–2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2537-L2540) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") _T("<string>") _T("<string>") )`
- [L2538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2538) **call_expression** `_T("<string>")`
- [L2539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2539) **call_expression** `_T("<string>")`
- [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2540) **call_expression** `_T("<string>")`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2541) **break_statement** `break;`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2543) **case_statement** `case D3DAPPERR_MEDIANOTFOUND`
- [L2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2544) **call_expression** `_T("<string>" )`
- [L2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2544) **call_expression** `_tcscpy( strMsg, _T("<string>" ) )`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2545) **break_statement** `break;`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2547) **case_statement** `case D3DAPPERR_RESIZEFAILED`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2548) **call_expression** `_T("<string>" )`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2548) **call_expression** `_tcscpy( strMsg, _T("<string>" ) )`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2549) **break_statement** `break;`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2551) **case_statement** `case D3DAPPERR_NONZEROREFCOUNT`
- [L2552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2552) **call_expression** `_T("<string>")`
- [L2552–2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2552-L2554) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") _T("<string>") )`
- [L2553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2553) **call_expression** `_T("<string>")`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2554) **call_expression** `_T("<string>")`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2555) **break_statement** `break;`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2557) **case_statement** `case D3DAPPERR_NULLREFDEVICE`
- [L2558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2558) **call_expression** `_T("<string>")`
- [L2558–2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2558-L2562) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") _T("<string>") _T("<string>") _T("<string>") )`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2559) **call_expression** `_T("<string>")`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2560) **call_expression** `_T("<string>")`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2561) **call_expression** `_T("<string>")`
- [L2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2562) **call_expression** `_T("<string>")`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2563) **break_statement** `break;`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2565) **case_statement** `case E_OUTOFMEMORY`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2566) **call_expression** `_T("<string>")`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2566) **call_expression** `_tcscpy( strMsg, _T("<string>") )`
- [L2567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2567) **break_statement** `break;`
- [L2569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2569) **case_statement** `case D3DERR_OUTOFVIDEOMEMORY`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2570) **call_expression** `_T("<string>")`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2570) **call_expression** `_tcscpy( strMsg, _T("<string>") )`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2571) **break_statement** `break;`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2573) **case_statement** `default`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2574) **call_expression** `_T("<string>")`
- [L2574–2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2574-L2575) **call_expression** `_tcscpy( strMsg, _T("<string>") _T("<string>") )`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2575) **call_expression** `_T("<string>")`
- [L2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2578) **binary_expression** `MSGERR_APPMUSTEXIT == dwType`
- [L2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2578) **if_statement** `if( MSGERR_APPMUSTEXIT == dwType )`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2580) **call_expression** `_T("<string>")`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2580) **call_expression** `_tcscat( strMsg, _T("<string>") )`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2581) **binary_expression** `MB_ICONERROR\|MB_OK`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2581) **call_expression** `MessageBox( NULL, strMsg, m_strWindowTitle, MB_ICONERROR\|MB_OK )`
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2584) **if_statement** `if( m_hWndApp )`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2585) **call_expression** `SendMessage( m_hWndApp, WM_CLOSE, 0, 0 )`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2589) **binary_expression** `MSGWARN_SWITCHEDTOREF == dwType`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2589) **if_statement** `if( MSGWARN_SWITCHEDTOREF == dwType )`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2590) **call_expression** `_T("<string>")`
- [L2590–2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2590-L2592) **call_expression** `_tcscat( strMsg, _T("<string>") _T("<string>") _T("<string>") )`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2591) **call_expression** `_T("<string>")`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2592) **call_expression** `_T("<string>")`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2593) **binary_expression** `MB_ICONWARNING\|MB_OK`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2593) **call_expression** `MessageBox( NULL, strMsg, m_strWindowTitle, MB_ICONWARNING\|MB_OK )`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L2596) **return_statement** `return hr;`


## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L26) **init_declarator** `* g_pD3DApp = NULL`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L32) **init_declarator** `CD3DApplication::m_bDefWin = TRUE`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L36) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L36) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L36) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L36) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(TW_PARAM)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L36) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(TW_PARAM) \|\| defined(HK_PARAM)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp#L36) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(TW_PARAM) \|\| defined(HK_PARAM) \|\| defined( PH_PARAM )`
