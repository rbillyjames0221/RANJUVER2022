# RanSource/GameClient/GameClientWnd.cpp

Source: [RanSource/GameClient/GameClientWnd.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp)

- Encoding: `utf-8-sig`; lines: 244
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/GameClient/GameClient.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L6) `DxGlobalStage.h` — basename-candidate: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L8) `SUBPATH.h` — basename-candidate: [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L9) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L10) `dxparamset.h` — basename-candidate: [RanSource/Lib_Client/DxParamSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L11) `../Lib_Engine/GUInterface/Cursor.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/Cursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/Cursor.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L12) `DxCursor.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxCursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCursor.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L13) `GameClient.h` — relative-exact: [RanSource/GameClient/GameClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L15) `GameClientWnd.h` — relative-exact: [RanSource/GameClient/GameClientWnd.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L16) `BlockProg.h` — basename-candidate: [RanSource/Lib_Engine/Utils/BlockProg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L17) `GLogicData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L18) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L19) `s_NetClient.h` — basename-candidate: [RanSource/Lib_Network/s_NetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClient.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L20) `rol_clipboard.h` — basename-candidate: [RanSource/Lib_Helper/rol_clipboard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.h)

## Types, fields, declarations, enumerators and macros
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L4-L5) **preproc_def** `#define STRICT`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L23-L24) **preproc_def** `#define new DEBUG_NEW`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L26) **declaration** `HWND g_hWnd(NULL);`

## Conditional compilation and directives
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L3) `#ifndef STRICT`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L4) `#define STRICT`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L5) `#endif`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L22) `#ifdef _DEBUG`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L23) `#define new DEBUG_NEW`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L24) `#endif`

## Function list
- [L31–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L31-L45) `CGameClientWnd::CGameClientWnd() : CD3DApplication(), m_bCreated(FALSE), m_wndSizeX(1024), m_wndSizeY(768), m_hCursorDefault(FALSE), m_nGGTimer(0), m_nGGATimer(0), m_nGGA12Timer(0), m_hMutex( NULL )` → [`CGameClientWnd`](../../symbols/17.md#sym-17ad87a306a2c555c59b9102553465494589559f)
- [L47–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L47-L49) `CGameClientWnd::~CGameClientWnd()` → [`~CGameClientWnd`](../../symbols/26.md#sym-26c321296e1d8d9163d267d780de06d3c323a2ae)
- [L68–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L68-L170) `BOOL CGameClientWnd::Create()` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L172–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L172-L192) `void CGameClientWnd::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L194-L197) `void CGameClientWnd::OnActivateApp(BOOL bActive, DWORD hTask)` → [`OnActivateApp`](../../symbols/94.md#sym-9498bae7f8022e70be959ad42debf9e8415a5d1f)
- [L199–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L199-L212) `BOOL CGameClientWnd::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)` → [`OnSetCursor`](../../symbols/f4.md#sym-f4fa4cbc679af9c7ec8345824d9e2c26fc47f246)
- [L214–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L214-L227) `void CGameClientWnd::OnMouseMove(UINT nFlags, CPoint point)` → [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211)
- [L229–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L229-L238) `void CGameClientWnd::OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags)` → [`OnKeyDown`](../../symbols/2e.md#sym-2ee471bd36d735d376cffd4b2e889305fd08d0da)
- [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L240-L244) `LRESULT CGameClientWnd::OnNetNotify(WPARAM wParam, LPARAM lParam)` → [`OnNetNotify`](../../symbols/bb.md#sym-bba4ba99961cd683a13cbfc95024eb3345840302)

### CGameClientWnd::CGameClientWnd — [L31–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L31-L45)

`CGameClientWnd::CGameClientWnd() : CD3DApplication(), m_bCreated(FALSE), m_wndSizeX(1024), m_wndSizeY(768), m_hCursorDefault(FALSE), m_nGGTimer(0), m_nGGATimer(0), m_nGGA12Timer(0), m_hMutex( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L43) **assignment_expression** `m_bUseDepthBuffer = TRUE`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L44) **assignment_expression** `m_pApp = (CGameClientApp*)AfxGetApp()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L44) **call_expression** `AfxGetApp()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L44) **cast_expression** `(CGameClientApp*)AfxGetApp()`

### CGameClientWnd::~CGameClientWnd — [L47–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L47-L49)

`CGameClientWnd::~CGameClientWnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGameClientWnd::Create — [L68–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L68-L170)

`BOOL CGameClientWnd::Create()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L70) **call_expression** `AfxGetApp()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L70) **cast_expression** `(CGameClientApp *) AfxGetApp()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L70) **init_declarator** `*pRanClientApp = (CGameClientApp *) AfxGetApp()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L73) **binary_expression** `WS_POPUP \| WS_VISIBLE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L73) **init_declarator** `nWindowStyle = WS_POPUP \| WS_VISIBLE`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L75) **if_statement** `if ( RANPARAM::bScrWindowed )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L77) **assignment_expression** `m_nScreenWinX = GetSystemMetrics(SM_CXSCREEN)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L77) **call_expression** `GetSystemMetrics(SM_CXSCREEN)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L78) **assignment_expression** `m_nScreenWinY = GetSystemMetrics(SM_CYSCREEN)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L78) **call_expression** `GetSystemMetrics(SM_CYSCREEN)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L80) **assignment_expression** `m_wndSizeX = RANPARAM::dwScrWidth`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L81) **assignment_expression** `m_wndSizeY = RANPARAM::dwScrHeight`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L83) **binary_expression** `m_wndSizeX>m_nScreenWinX`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L83) **binary_expression** `m_wndSizeX>m_nScreenWinX \|\| m_wndSizeY>m_nScreenWinY`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L83) **binary_expression** `m_wndSizeY>m_nScreenWinY`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L83) **if_statement** `if ( m_wndSizeX>m_nScreenWinX \|\| m_wndSizeY>m_nScreenWinY )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L85) **assignment_expression** `m_wndSizeX = m_nScreenWinX`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L86) **assignment_expression** `m_wndSizeY = m_nScreenWinY`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L89) **if_statement** `if ( RANPARAM::bScrWndFullSize )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L91) **assignment_expression** `m_wndSizeX = m_nScreenWinX`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L92) **assignment_expression** `m_wndSizeY = m_nScreenWinY`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L100) **assignment_expression** `rectWnd = CRect( 0, 0, m_wndSizeX, m_wndSizeY )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L100) **call_expression** `CRect( 0, 0, m_wndSizeX, m_wndSizeY )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L102) **binary_expression** `m_wndSizeX>=(m_nScreenWinX)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L102) **binary_expression** `m_wndSizeX>=(m_nScreenWinX) \|\| m_wndSizeY>=(m_nScreenWinY)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L102) **binary_expression** `m_wndSizeY>=(m_nScreenWinY)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L102) **if_statement** `if ( m_wndSizeX>=(m_nScreenWinX) \|\| m_wndSizeY>=(m_nScreenWinY) )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L104) **assignment_expression** `m_wndSizeX = 1024`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L105) **assignment_expression** `m_wndSizeY = 768`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L107) **binary_expression** `m_wndSizeX>=m_nScreenWinX`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L107) **binary_expression** `m_wndSizeX>=m_nScreenWinX \|\| m_wndSizeY>=m_nScreenWinY`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L107) **binary_expression** `m_wndSizeY>=m_nScreenWinY`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L107) **if_statement** `if ( m_wndSizeX>=m_nScreenWinX \|\| m_wndSizeY>=m_nScreenWinY )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L109) **assignment_expression** `m_wndSizeX = m_nScreenWinX-60`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L109) **binary_expression** `m_nScreenWinX-60`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L110) **assignment_expression** `m_wndSizeY = m_nScreenWinY-80`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L110) **binary_expression** `m_nScreenWinY-80`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L114) **assignment_expression** `nWindowStyle = WS_OVERLAPPED \| WS_VISIBLE \| WS_CAPTION \| WS_SYSMENU \| WS_THICKFRAME \| WS_MINIMIZEBOX \| WS_CLIPCHILDREN`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L114) **binary_expression** `WS_OVERLAPPED \| WS_VISIBLE`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L114) **binary_expression** `WS_OVERLAPPED \| WS_VISIBLE \| WS_CAPTION`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L114) **binary_expression** `WS_OVERLAPPED \| WS_VISIBLE \| WS_CAPTION \| WS_SYSMENU`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L114) **binary_expression** `WS_OVERLAPPED \| WS_VISIBLE \| WS_CAPTION \| WS_SYSMENU \| WS_THICKFRAME`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L114) **binary_expression** `WS_OVERLAPPED \| WS_VISIBLE \| WS_CAPTION \| WS_SYSMENU \| WS_THICKFRAME \| WS_MINIMIZEBOX`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L114) **binary_expression** `WS_OVERLAPPED \| WS_VISIBLE \| WS_CAPTION \| WS_SYSMENU \| WS_THICKFRAME \| WS_MINIMIZEBOX \| WS_CLIPCHILDREN`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L116) **init_declarator** `rt = {0, 0, m_wndSizeX, m_wndSizeY}`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L117) **call_expression** `AdjustWindowRectEx(&rt, nWindowStyle, FALSE, WS_EX_APPWINDOW)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L119) **assignment_expression** `m_wndSizeX = rt.right - rt.left`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L119) **binary_expression** `rt.right - rt.left`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L120) **assignment_expression** `m_wndSizeY = rt.bottom - rt.top`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L120) **binary_expression** `rt.bottom - rt.top`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L121) **binary_expression** `(m_nScreenWinX - m_wndSizeX) / 2`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L121) **binary_expression** `m_nScreenWinX - m_wndSizeX`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L121) **init_declarator** `nX = (m_nScreenWinX - m_wndSizeX) / 2`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L122) **binary_expression** `(m_nScreenWinY - m_wndSizeY) / 2`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L122) **binary_expression** `m_nScreenWinY - m_wndSizeY`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L122) **init_declarator** `nY = (m_nScreenWinY - m_wndSizeY) / 2`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L124) **assignment_expression** `rectWnd = CRect( nX, nY, m_wndSizeX, m_wndSizeY )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L124) **call_expression** `CRect( nX, nY, m_wndSizeX, m_wndSizeY )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L129) **assignment_expression** `m_nScreenWinX = GetSystemMetrics(SM_CXSCREEN)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L129) **call_expression** `GetSystemMetrics(SM_CXSCREEN)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L130) **assignment_expression** `m_nScreenWinY = GetSystemMetrics(SM_CYSCREEN)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L130) **call_expression** `GetSystemMetrics(SM_CYSCREEN)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L132) **assignment_expression** `m_wndSizeX = m_nScreenWinX`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L133) **assignment_expression** `m_wndSizeY = m_nScreenWinY`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L135) **assignment_expression** `rectWnd = CRect( 0, 0, m_wndSizeX, m_wndSizeY )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L135) **call_expression** `CRect( 0, 0, m_wndSizeX, m_wndSizeY )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145) **call_expression** `::LoadCursor(NULL, IDC_ARROW)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145) **call_expression** `AfxGetApp()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145) **call_expression** `AfxRegisterWndClass(CS_DBLCLKS, ::LoadCursor(NULL, IDC_ARROW), (HBRUSH)GetStockObject(BLACK_BRUSH), AfxGetApp()->LoadIcon(IDR_MAINFRAME) )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145) **call_expression** `GetStockObject(BLACK_BRUSH)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145) **cast_expression** `(HBRUSH)GetStockObject(BLACK_BRUSH)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145) **init_declarator** `strClass = AfxRegisterWndClass(CS_DBLCLKS, ::LoadCursor(NULL, IDC_ARROW), (HBRUSH)GetStockObject(BLACK_BRUSH), AfxGetApp()->LoadIcon(IDR_MAINFRAME) )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L146) **if_statement** `if( !strClass )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L146) **unary_expression** `!strClass`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L148) **call_expression** `AfxMessageBox( _T( "<string>" ) )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L148) **call_expression** `_T( "<string>" )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L149) **return_statement** `return FALSE;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L152) **binary_expression** `CreateEx ( WS_EX_APPWINDOW, strClass, AfxGetAppName(), nWindowStyle, rectWnd.left, rectWnd.top, rectWnd.right, rectWnd.bottom, NULL, NULL, 0 ) == FALSE`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L152) **call_expression** `AfxGetAppName()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L152) **call_expression** `CreateEx ( WS_EX_APPWINDOW, strClass, AfxGetAppName(), nWindowStyle, rectWnd.left, rectWnd.top, rectWnd.right, rectWnd.bottom, NULL, NULL, 0 )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L152) **if_statement** `if ( CreateEx ( WS_EX_APPWINDOW, strClass, AfxGetAppName(), nWindowStyle, rectWnd.left, rectWnd.top, rectWnd.right, rectWnd.bottom, NULL, NULL, 0 ) == FALSE )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L154) **return_statement** `return FALSE;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L157) **call_expression** `SetWindowText (_T(RANPARAM::ClientWindowTitle))`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L157) **call_expression** `_T(RANPARAM::ClientWindowTitle)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L159) **call_expression** `UpdateWindow()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L161) **call_expression** `CD3DApplication::SetScreen( RANPARAM::dwScrWidth, RANPARAM::dwScrHeight, RANPARAM::emScrFormat, RANPARAM::uScrRefreshHz, RANPARAM::bScrWindowed )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L163) **call_expression** `AfxGetInstanceHandle()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L163) **call_expression** `CD3DApplication::Create ( m_hWnd, m_hWnd, AfxGetInstanceHandle() )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L163) **call_expression** `FAILED( CD3DApplication::Create ( m_hWnd, m_hWnd, AfxGetInstanceHandle() ) )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L163) **if_statement** `if ( FAILED( CD3DApplication::Create ( m_hWnd, m_hWnd, AfxGetInstanceHandle() ) ) )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L164) **return_statement** `return FALSE;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L166) **assignment_expression** `m_bCreated = TRUE`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L167) **assignment_expression** `g_hWnd = m_hWnd`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L169) **return_statement** `return TRUE;`

### CGameClientWnd::PostNcDestroy — [L172–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L172-L192)

`void CGameClientWnd::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L174) **call_expression** `::UnregisterClass( AfxGetAppName(), AfxGetInstanceHandle() )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L174) **call_expression** `AfxGetAppName()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L174) **call_expression** `AfxGetInstanceHandle()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L176) **call_expression** `Cleanup3DEnvironment()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L178) **call_expression** `CWnd::PostNcDestroy()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L180) **call_expression** `m_pApp->ShutDown()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L182) **if_statement** `if ( RANPARAM::bGameCursor )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L184) **call_expression** `::SetCursor ( NULL )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L185) **call_expression** `::DestroyCursor ( m_hCursorDefault )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L185) **if_statement** `if ( m_hCursorDefault )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L188) **delete_expression** `delete this`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L190) **call_expression** `::FindWindow("<string>", NULL)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L190) **init_declarator** `hTrayWnd = ::FindWindow("<string>", NULL)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L191) **call_expression** `::SendMessage( hTrayWnd, WM_COMMAND, 416, 0 )`

### CGameClientWnd::OnActivateApp — [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L194-L197)

`void CGameClientWnd::OnActivateApp(BOOL bActive, DWORD hTask)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L196) **call_expression** `CWnd::OnActivateApp(bActive, hTask)`

### CGameClientWnd::OnSetCursor — [L199–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L199-L212)

`BOOL CGameClientWnd::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L201) **if_statement** `if ( RANPARAM::bGameCursor )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L203) **call_expression** `CCursor::GetInstance()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L203) **call_expression** `CCursor::GetInstance().GetCurCursor()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L203) **init_declarator** `hCursl = CCursor::GetInstance().GetCurCursor()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L204) **if_statement** `if ( hCursl )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L206) **call_expression** `CCursor::GetInstance()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L206) **call_expression** `CCursor::GetInstance().SetCursorNow ()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L207) **return_statement** `return TRUE;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L211) **call_expression** `CWnd::OnSetCursor ( pWnd, nHitTest, message )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L211) **return_statement** `return CWnd::OnSetCursor ( pWnd, nHitTest, message );`

### CGameClientWnd::OnMouseMove — [L214–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L214-L227)

`void CGameClientWnd::OnMouseMove(UINT nFlags, CPoint point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L216) **if_statement** `if ( RANPARAM::bGameCursor )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L218) **call_expression** `CCursor::GetInstance()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L218) **call_expression** `CCursor::GetInstance().GetCurCursor()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L218) **init_declarator** `hCursl = CCursor::GetInstance().GetCurCursor()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L219) **if_statement** `if ( hCursl )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L221) **call_expression** `CCursor::GetInstance()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L221) **call_expression** `CCursor::GetInstance().SetCursorNow ()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L222) **return_statement** `return;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L226) **call_expression** `__super::OnMouseMove(nFlags, point)`

### CGameClientWnd::OnKeyDown — [L229–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L229-L238)

`void CGameClientWnd::OnKeyDown(UINT nChar, UINT nRepCnt, UINT nFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L231) **switch_statement** `switch(nChar)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L233) **case_statement** `case VK_ESCAPE`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L234) **break_statement** `break;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L237) **call_expression** `CWnd::OnKeyDown(nChar, nRepCnt, nFlags)`

### CGameClientWnd::OnNetNotify — [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L240-L244)

`LRESULT CGameClientWnd::OnNetNotify(WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L242) **call_expression** `DxGlobalStage::GetInstance()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L242) **call_expression** `DxGlobalStage::GetInstance().OnNetNotify ( wParam, lParam )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L243) **return_statement** `return NULL;`

## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L26) **init_declarator** `g_hWnd(NULL)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L51) **call_expression** `BEGIN_MESSAGE_MAP(CGameClientWnd, CWnd)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L52) **call_expression** `ON_WM_ACTIVATEAPP()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L53) **call_expression** `ON_WM_SETCURSOR()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L54) **call_expression** `ON_WM_KEYDOWN()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L55) **call_expression** `ON_WM_SIZE()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L56) **call_expression** `ON_MESSAGE(NET_NOTIFY, OnNetNotify)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L57) **call_expression** `ON_WM_SYSCOMMAND()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L58) **call_expression** `ON_WM_MOUSEMOVE()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L59) **call_expression** `ON_WM_GETMINMAXINFO()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L60) **call_expression** `ON_WM_NCACTIVATE()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L61) **call_expression** `ON_WM_TIMER()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L62) **call_expression** `ON_WM_ACTIVATE()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L63) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AdjustWindowRectEx`](../../symbols/bb.md#sym-bb9c6e2ab5dd50a21f0b915b8bf14937b924b25d): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L117)
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L44), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L70), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145)
- [`AfxGetAppName`](../../symbols/f8.md#sym-f8067f05ea3ea92dedea7cd2145fd51c32930203): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L152), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L174)
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L163), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L174)
- [`AfxMessageBox`](../../symbols/d9.md#sym-d972b91c14e79e141ce8490c09cf38511864650b): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L148)
- [`AfxRegisterWndClass`](../../symbols/f2.md#sym-f2ebc7a9f55d52fc46b9eb0dbdb0048b4a853d0b): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L51)
- [`CRect`](../../symbols/22.md#sym-22f8a48c52a7fb1603722f020c236538219e76a8): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L100), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L124), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L135)
- [`Cleanup3DEnvironment`](../../symbols/ff.md#sym-ffd11117250822f1ff910712e5c0a114937a8969): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L176)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L163)
- [`CreateEx`](../../symbols/8b.md#sym-8b4deb5925b01efde673580e7aeab91c1b7e2ae8): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L152)
- [`DestroyCursor`](../../symbols/89.md#sym-895dc2513adbf96f3f3570ba1bb4206c2412f828): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L185)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L63)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L163)
- [`FindWindow`](../../symbols/3c.md#sym-3c49c1e484a17f4bf72b4599f49624296cd5c034): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L190)
- [`GetCurCursor`](../../symbols/bc.md#sym-bc694f4db41855917f5ff584a9ac142cbb9c6d55): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L203), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L218)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L203), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L206), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L218), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L221), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L242)
- [`GetStockObject`](../../symbols/82.md#sym-826793c766ee63651ba82b94b8692a3766901c2a): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L77), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L78), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L129), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L130)
- [`LoadCursor`](../../symbols/60.md#sym-608bede2fb1f8ec565fb9811a29bbb366d163ebe): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L145)
- [`ON_MESSAGE`](../../symbols/be.md#sym-be05deb3d06cc3dff67b0d14e97ac2f78bb71406): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L56)
- [`ON_WM_ACTIVATE`](../../symbols/79.md#sym-799a4c7298e0725ae3ad20ec4702039340027d85): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L62)
- [`ON_WM_ACTIVATEAPP`](../../symbols/c4.md#sym-c43a32519a5434ce13a0865b99be3b3644b9219a): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L52)
- [`ON_WM_GETMINMAXINFO`](../../symbols/0e.md#sym-0e02ce04c5890d55adb996eee9c7496e1b52a212): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L59)
- [`ON_WM_KEYDOWN`](../../symbols/10.md#sym-10b39392cd86a9a0d39d0c2589c5306f280bbf8b): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L54)
- [`ON_WM_MOUSEMOVE`](../../symbols/8b.md#sym-8bdb4bc243473ffefcb3ed17230a1be087bb327a): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L58)
- [`ON_WM_NCACTIVATE`](../../symbols/ff.md#sym-ff3ec5ddaf2b5aa0209311a7a22ce9a985d992d1): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L60)
- [`ON_WM_SETCURSOR`](../../symbols/ea.md#sym-eadb7a39f6ef5343fc11ec51ebb9b25a10cfde14): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L53)
- [`ON_WM_SIZE`](../../symbols/ab.md#sym-ab0e7cb0de2c9c0ff4ec86a02c1a58da17b74d2f): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L55)
- [`ON_WM_SYSCOMMAND`](../../symbols/ca.md#sym-ca08121552e3da60298abc9ca82775afa3f54d17): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L57)
- [`ON_WM_TIMER`](../../symbols/55.md#sym-551d7218b8dd9578997c682a8cd861f2b5113dd4): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L61)
- [`OnActivateApp`](../../symbols/94.md#sym-9498bae7f8022e70be959ad42debf9e8415a5d1f): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L196)
- [`OnKeyDown`](../../symbols/2e.md#sym-2ee471bd36d735d376cffd4b2e889305fd08d0da): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L237)
- [`OnMouseMove`](../../symbols/8e.md#sym-8e355ca5ee4cc8298f634fa33c4d68201af06211): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L226)
- [`OnNetNotify`](../../symbols/bb.md#sym-bba4ba99961cd683a13cbfc95024eb3345840302): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L242)
- [`OnSetCursor`](../../symbols/f4.md#sym-f4fa4cbc679af9c7ec8345824d9e2c26fc47f246): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L211)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L178)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L191)
- [`SetCursor`](../../symbols/f2.md#sym-f25decfd013a6d0b3dba29a72244c591fe21b7f5): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L184)
- [`SetCursorNow`](../../symbols/f5.md#sym-f5339359bf62e713e4bbc1509807d1d726bdeff3): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L206), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L221)
- [`SetScreen`](../../symbols/87.md#sym-8731f3950bdc066fe2b1418cab0873437834cf86): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L161)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L157)
- [`ShutDown`](../../symbols/fa.md#sym-faab58fa88221c24577cd0f7d251d7c656a44f9a): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L180)
- [`UnregisterClass`](../../symbols/19.md#sym-19f49c78567ab13e8d87f847563dc23b8303a187): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L174)
- [`UpdateWindow`](../../symbols/fc.md#sym-fc3a718c839e0d06108118f55ce3a92f5f9881dd): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L159)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L148), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L157)

## Lexical fallback (review macro or parser coverage)
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L101) `}else{`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L127) `else`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.cpp#L199) `BOOL CGameClientWnd::OnSetCursor(CWnd* pWnd, UINT nHitTest, UINT message)`
