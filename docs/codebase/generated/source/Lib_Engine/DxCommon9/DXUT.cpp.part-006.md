# RanSource/Lib_Engine/DxCommon9/DXUT.cpp — part 6

[Back to file index](DXUT.cpp.md)

- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4536) **init_declarator** `* pTimerList = GetDXUTState().GetTimerList()`
- [L4537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4537) **binary_expression** `pTimerList == NULL`
- [L4537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4537) **if_statement** `if( pTimerList == NULL )`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4539) **assignment_expression** `pTimerList = new CGrowableArray<DXUT_TIMER>`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4539) **new_expression** `new CGrowableArray<DXUT_TIMER>`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4540) **binary_expression** `pTimerList == NULL`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4540) **if_statement** `if( pTimerList == NULL )`
- [L4541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4541) **return_statement** `return E_OUTOFMEMORY;`
- [L4542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4542) **call_expression** `GetDXUTState()`
- [L4542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4542) **call_expression** `GetDXUTState().SetTimerList( pTimerList )`
- [L4545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4545) **assignment_expression** `hr = pTimerList->Add( DXUTTimer )`
- [L4545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4545) **call_expression** `FAILED( hr = pTimerList->Add( DXUTTimer ) )`
- [L4545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4545) **call_expression** `pTimerList->Add( DXUTTimer )`
- [L4545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4545) **if_statement** `if( FAILED( hr = pTimerList->Add( DXUTTimer ) ) )`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4546) **return_statement** `return hr;`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4548) **if_statement** `if( pnIDEvent )`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4549) **assignment_expression** `*pnIDEvent = pTimerList->GetSize()`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4549) **call_expression** `pTimerList->GetSize()`
- [L4551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4551) **return_statement** `return S_OK;`


### DXUTKillTimer — [L4558–4576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4558-L4576)

`HRESULT DXUTKillTimer( UINT nIDEvent )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4560) **call_expression** `GetDXUTState()`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4560) **call_expression** `GetDXUTState().GetTimerList()`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4560) **init_declarator** `* pTimerList = GetDXUTState().GetTimerList()`
- [L4561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4561) **binary_expression** `pTimerList == NULL`
- [L4561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4561) **if_statement** `if( pTimerList == NULL )`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4562) **return_statement** `return S_FALSE;`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4564) **binary_expression** `nIDEvent < (UINT)pTimerList->GetSize()`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4564) **call_expression** `pTimerList->GetSize()`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4564) **cast_expression** `(UINT)pTimerList->GetSize()`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4564) **if_statement** `if( nIDEvent < (UINT)pTimerList->GetSize() )`
- [L4566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4566) **call_expression** `pTimerList->GetAt(nIDEvent)`
- [L4566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4566) **init_declarator** `DXUTTimer = pTimerList->GetAt(nIDEvent)`
- [L4567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4567) **assignment_expression** `DXUTTimer.bEnabled = false`
- [L4568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4568) **call_expression** `pTimerList->SetAt(nIDEvent, DXUTTimer)`
- [L4572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4572) **call_expression** `DXUT_ERR_MSGBOX( L"<string>", E_INVALIDARG )`
- [L4572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4572) **return_statement** `return DXUT_ERR_MSGBOX( L"<string>", E_INVALIDARG );`
- [L4575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4575) **return_statement** `return S_OK;`


### DXUTHandleTimers — [L4582–4607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4582-L4607)

`void DXUTHandleTimers()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4584) **call_expression** `DXUTGetElapsedTime()`
- [L4584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4584) **init_declarator** `fElapsedTime = DXUTGetElapsedTime()`
- [L4586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4586) **call_expression** `GetDXUTState()`
- [L4586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4586) **call_expression** `GetDXUTState().GetTimerList()`
- [L4586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4586) **init_declarator** `* pTimerList = GetDXUTState().GetTimerList()`
- [L4587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4587) **binary_expression** `pTimerList == NULL`
- [L4587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4587) **if_statement** `if( pTimerList == NULL )`
- [L4588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4588) **return_statement** `return;`
- [L4591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4591) **binary_expression** `i<pTimerList->GetSize()`
- [L4591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4591) **call_expression** `pTimerList->GetSize()`
- [L4591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4591) **for_statement** `for( int i=0; i<pTimerList->GetSize(); i++ )`
- [L4591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4591) **init_declarator** `i=0`
- [L4591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4591) **update_expression** `i++`
- [L4593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4593) **call_expression** `pTimerList->GetAt(i)`
- [L4593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4593) **init_declarator** `DXUTTimer = pTimerList->GetAt(i)`
- [L4594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4594) **if_statement** `if( DXUTTimer.bEnabled )`
- [L4596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4596) **assignment_expression** `DXUTTimer.fCountdown -= fElapsedTime`
- [L4599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4599) **binary_expression** `DXUTTimer.fCountdown < 0`
- [L4599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4599) **if_statement** `if( DXUTTimer.fCountdown < 0 )`
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4601) **call_expression** `DXUTTimer.pCallbackTimer( i, DXUTTimer.pCallbackUserContext )`
- [L4602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4602) **assignment_expression** `DXUTTimer.fCountdown = DXUTTimer.fTimeoutInSecs`
- [L4604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4604) **call_expression** `pTimerList->SetAt(i, DXUTTimer)`


### DXUTGetD3DObject — [L4613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4613)

`IDirect3D9* DXUTGetD3DObject()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4613) **call_expression** `GetDXUTState()`
- [L4613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4613) **call_expression** `GetDXUTState().GetD3D()`
- [L4613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4613) **return_statement** `return GetDXUTState().GetD3D();`


### DXUTGetD3DDevice — [L4614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4614)

`IDirect3DDevice9* DXUTGetD3DDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4614) **call_expression** `GetDXUTState()`
- [L4614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4614) **call_expression** `GetDXUTState().GetD3DDevice()`
- [L4614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4614) **return_statement** `return GetDXUTState().GetD3DDevice();`


### DXUTGetBackBufferSurfaceDesc — [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4615)

`const D3DSURFACE_DESC* DXUTGetBackBufferSurfaceDesc()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4615) **call_expression** `GetDXUTState()`
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4615) **call_expression** `GetDXUTState().GetBackBufferSurfaceDesc()`
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4615) **return_statement** `return GetDXUTState().GetBackBufferSurfaceDesc();`


### DXUTGetDeviceCaps — [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4616)

`const D3DCAPSQ* DXUTGetDeviceCaps()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4616) **call_expression** `GetDXUTState()`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4616) **call_expression** `GetDXUTState().GetCaps()`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4616) **return_statement** `return GetDXUTState().GetCaps();`


### DXUTGetHINSTANCE — [L4617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4617)

`HINSTANCE DXUTGetHINSTANCE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4617) **call_expression** `GetDXUTState()`
- [L4617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4617) **call_expression** `GetDXUTState().GetHInstance()`
- [L4617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4617) **return_statement** `return GetDXUTState().GetHInstance();`


### DXUTGetHWND — [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618)

`HWND DXUTGetHWND()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618) **call_expression** `DXUTIsWindowed()`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618) **call_expression** `GetDXUTState()`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618) **call_expression** `GetDXUTState().GetHWNDDeviceFullScreen()`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618) **call_expression** `GetDXUTState().GetHWNDDeviceWindowed()`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618) **conditional_expression** `DXUTIsWindowed() ? GetDXUTState().GetHWNDDeviceWindowed() : GetDXUTState().GetHWNDDeviceFullScreen()`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618) **return_statement** `return DXUTIsWindowed() ? GetDXUTState().GetHWNDDeviceWindowed() : GetDXUTState().GetHWNDDeviceFullScreen();`


### DXUTGetHWNDFocus — [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4619)

`HWND DXUTGetHWNDFocus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4619) **call_expression** `GetDXUTState()`
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4619) **call_expression** `GetDXUTState().GetHWNDFocus()`
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4619) **return_statement** `return GetDXUTState().GetHWNDFocus();`


### DXUTGetHWNDDeviceFullScreen — [L4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4620)

`HWND DXUTGetHWNDDeviceFullScreen()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4620) **call_expression** `GetDXUTState()`
- [L4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4620) **call_expression** `GetDXUTState().GetHWNDDeviceFullScreen()`
- [L4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4620) **return_statement** `return GetDXUTState().GetHWNDDeviceFullScreen();`


### DXUTGetHWNDDeviceWindowed — [L4621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4621)

`HWND DXUTGetHWNDDeviceWindowed()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4621) **call_expression** `GetDXUTState()`
- [L4621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4621) **call_expression** `GetDXUTState().GetHWNDDeviceWindowed()`
- [L4621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4621) **return_statement** `return GetDXUTState().GetHWNDDeviceWindowed();`


### DXUTGetWindowClientRect — [L4622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4622)

`RECT DXUTGetWindowClientRect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4622) **call_expression** `DXUTGetHWND()`
- [L4622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4622) **call_expression** `GetClientRect( DXUTGetHWND(), &rc )`
- [L4622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4622) **return_statement** `return rc;`


### DXUTGetWindowClientRectAtModeChange — [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4623)

`RECT DXUTGetWindowClientRectAtModeChange()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4623) **call_expression** `GetDXUTState()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4623) **call_expression** `GetDXUTState().GetWindowBackBufferHeightAtModeChange()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4623) **call_expression** `GetDXUTState().GetWindowBackBufferWidthAtModeChange()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4623) **init_declarator** `rc = { 0, 0, GetDXUTState().GetWindowBackBufferWidthAtModeChange(), GetDXUTState().GetWindowBackBufferHeightAtModeChange() }`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4623) **return_statement** `return rc;`


### DXUTGetFullsceenClientRectAtModeChange — [L4624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4624)

`RECT DXUTGetFullsceenClientRectAtModeChange()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4624) **call_expression** `GetDXUTState()`
- [L4624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4624) **call_expression** `GetDXUTState().GetFullScreenBackBufferHeightAtModeChange()`
- [L4624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4624) **call_expression** `GetDXUTState().GetFullScreenBackBufferWidthAtModeChange()`
- [L4624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4624) **init_declarator** `rc = { 0, 0, GetDXUTState().GetFullScreenBackBufferWidthAtModeChange(), GetDXUTState().GetFullScreenBackBufferHeightAtModeChange() }`
- [L4624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4624) **return_statement** `return rc;`


### DXUTGetTime — [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4625)

`double DXUTGetTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4625) **call_expression** `GetDXUTState()`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4625) **call_expression** `GetDXUTState().GetTime()`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4625) **return_statement** `return GetDXUTState().GetTime();`


### DXUTGetElapsedTime — [L4626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4626)

`float DXUTGetElapsedTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4626) **call_expression** `GetDXUTState()`
- [L4626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4626) **call_expression** `GetDXUTState().GetElapsedTime()`
- [L4626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4626) **return_statement** `return GetDXUTState().GetElapsedTime();`


### DXUTGetFPS — [L4627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4627)

`float DXUTGetFPS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4627) **call_expression** `GetDXUTState()`
- [L4627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4627) **call_expression** `GetDXUTState().GetFPS()`
- [L4627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4627) **return_statement** `return GetDXUTState().GetFPS();`


### DXUTGetWindowTitle — [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4628)

`LPCWSTR DXUTGetWindowTitle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4628) **call_expression** `GetDXUTState()`
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4628) **call_expression** `GetDXUTState().GetWindowTitle()`
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4628) **return_statement** `return GetDXUTState().GetWindowTitle();`


### DXUTGetFrameStats — [L4629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4629)

`LPCWSTR DXUTGetFrameStats()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4629) **call_expression** `GetDXUTState()`
- [L4629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4629) **call_expression** `GetDXUTState().GetFrameStats()`
- [L4629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4629) **return_statement** `return GetDXUTState().GetFrameStats();`


### DXUTGetDeviceStats — [L4630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4630)

`LPCWSTR DXUTGetDeviceStats()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4630) **call_expression** `GetDXUTState()`
- [L4630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4630) **call_expression** `GetDXUTState().GetDeviceStats()`
- [L4630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4630) **return_statement** `return GetDXUTState().GetDeviceStats();`


### DXUTIsRenderingPaused — [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4631)

`bool DXUTIsRenderingPaused()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4631) **binary_expression** `GetDXUTState().GetPauseRenderingCount() > 0`
- [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4631) **call_expression** `GetDXUTState()`
- [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4631) **call_expression** `GetDXUTState().GetPauseRenderingCount()`
- [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4631) **return_statement** `return GetDXUTState().GetPauseRenderingCount() > 0;`


### DXUTIsTimePaused — [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4632)

`bool DXUTIsTimePaused()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4632) **binary_expression** `GetDXUTState().GetPauseTimeCount() > 0`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4632) **call_expression** `GetDXUTState()`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4632) **call_expression** `GetDXUTState().GetPauseTimeCount()`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4632) **return_statement** `return GetDXUTState().GetPauseTimeCount() > 0;`


### DXUTGetExitCode — [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4633)

`int DXUTGetExitCode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4633) **call_expression** `GetDXUTState()`
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4633) **call_expression** `GetDXUTState().GetExitCode()`
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4633) **return_statement** `return GetDXUTState().GetExitCode();`


### DXUTGetShowMsgBoxOnError — [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4634)

`bool DXUTGetShowMsgBoxOnError()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4634) **call_expression** `GetDXUTState()`
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4634) **call_expression** `GetDXUTState().GetShowMsgBoxOnError()`
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4634) **return_statement** `return GetDXUTState().GetShowMsgBoxOnError();`


### DXUTGetAutomation — [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4635)

`bool DXUTGetAutomation()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4635) **call_expression** `GetDXUTState()`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4635) **call_expression** `GetDXUTState().GetAutomation()`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4635) **return_statement** `return GetDXUTState().GetAutomation();`


### DXUTIsKeyDown — [L4636–4645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4636-L4645)

`bool DXUTIsKeyDown( BYTE vKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4638) **call_expression** `GetDXUTState()`
- [L4638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4638) **call_expression** `GetDXUTState().GetKeys()`
- [L4638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4638) **init_declarator** `* bKeys = GetDXUTState().GetKeys()`
- [L4639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4639) **binary_expression** `vKey <= 0xA5`
- [L4639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4639) **binary_expression** `vKey >= 0xA0`
- [L4639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4639) **binary_expression** `vKey >= 0xA0 && vKey <= 0xA5`
- [L4639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4639) **if_statement** `if( vKey >= 0xA0 && vKey <= 0xA5 ) // VK_LSHIFT, VK_RSHIFT, VK_LCONTROL, VK_RCONTROL, VK_LMENU, VK_RMENU`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4640) **binary_expression** `GetAsyncKeyState( vKey ) != 0`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4640) **call_expression** `GetAsyncKeyState( vKey )`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4640) **return_statement** `return GetAsyncKeyState( vKey ) != 0;`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4641) **binary_expression** `vKey != 0x03`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4641) **binary_expression** `vKey <= 0x06`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4641) **binary_expression** `vKey >= 0x01`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4641) **binary_expression** `vKey >= 0x01 && vKey <= 0x06`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4641) **binary_expression** `vKey >= 0x01 && vKey <= 0x06 && vKey != 0x03`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4641) **if_statement** `if( vKey >= 0x01 && vKey <= 0x06 && vKey != 0x03 ) // mouse buttons (VK_*BUTTON)`
- [L4642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4642) **call_expression** `DXUTIsMouseButtonDown(vKey)`
- [L4642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4642) **return_statement** `return DXUTIsMouseButtonDown(vKey);`
- [L4644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4644) **return_statement** `return bKeys[vKey];`


### DXUTIsMouseButtonDown — [L4646–4651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4646-L4651)

`bool DXUTIsMouseButtonDown( BYTE vButton )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4648) **call_expression** `GetDXUTState()`
- [L4648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4648) **call_expression** `GetDXUTState().GetMouseButtons()`
- [L4648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4648) **init_declarator** `* bMouseButtons = GetDXUTState().GetMouseButtons()`
- [L4649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4649) **call_expression** `DXUTMapButtonToArrayIndex(vButton)`
- [L4649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4649) **init_declarator** `nIndex = DXUTMapButtonToArrayIndex(vButton)`
- [L4650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4650) **return_statement** `return bMouseButtons[nIndex];`


### DXUTSetMultimonSettings — [L4652–4655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4652-L4655)

`void DXUTSetMultimonSettings( bool bAutoChangeAdapter )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4654) **call_expression** `GetDXUTState()`
- [L4654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4654) **call_expression** `GetDXUTState().SetAutoChangeAdapter( bAutoChangeAdapter )`


### DXUTSetCursorSettings — [L4656–4660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4656-L4660)

`void DXUTSetCursorSettings( bool bShowCursorWhenFullScreen, bool bClipCursorWhenFullScreen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4658) **call_expression** `GetDXUTState()`
- [L4658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4658) **call_expression** `GetDXUTState().SetClipCursorWhenFullScreen(bClipCursorWhenFullScreen)`
- [L4659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4659) **call_expression** `GetDXUTState()`
- [L4659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4659) **call_expression** `GetDXUTState().SetShowCursorWhenFullScreen(bShowCursorWhenFullScreen)`


### DXUTSetConstantFrameTime — [L4661–4670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4661-L4670)

`void DXUTSetConstantFrameTime( bool bEnabled, float fTimePerFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4663) **call_expression** `GetDXUTState()`
- [L4663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4663) **call_expression** `GetDXUTState().GetOverrideConstantFrameTime()`
- [L4663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4663) **if_statement** `if( GetDXUTState().GetOverrideConstantFrameTime() )`
- [L4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4665) **assignment_expression** `bEnabled = GetDXUTState().GetOverrideConstantFrameTime()`
- [L4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4665) **call_expression** `GetDXUTState()`
- [L4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4665) **call_expression** `GetDXUTState().GetOverrideConstantFrameTime()`
- [L4666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4666) **assignment_expression** `fTimePerFrame = GetDXUTState().GetOverrideConstantTimePerFrame()`
- [L4666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4666) **call_expression** `GetDXUTState()`
- [L4666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4666) **call_expression** `GetDXUTState().GetOverrideConstantTimePerFrame()`
- [L4668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4668) **call_expression** `GetDXUTState()`
- [L4668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4668) **call_expression** `GetDXUTState().SetConstantFrameTime(bEnabled)`
- [L4669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4669) **call_expression** `GetDXUTState()`
- [L4669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4669) **call_expression** `GetDXUTState().SetTimePerFrame(fTimePerFrame)`


### DXUTIsWindowed — [L4676–4683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4676-L4683)

`bool DXUTIsWindowed()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4678) **call_expression** `GetDXUTState()`
- [L4678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4678) **call_expression** `GetDXUTState().GetCurrentDeviceSettings()`
- [L4678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4678) **init_declarator** `* pDeviceSettings = GetDXUTState().GetCurrentDeviceSettings()`
- [L4679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4679) **if_statement** `if(pDeviceSettings)`
- [L4680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4680) **binary_expression** `pDeviceSettings->pp.Windowed != 0`
- [L4680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4680) **return_statement** `return (pDeviceSettings->pp.Windowed != 0);`
- [L4682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4682) **return_statement** `return false;`


### DXUTGetPresentParameters — [L4690–4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4690-L4703)

`D3DPRESENT_PARAMETERS DXUTGetPresentParameters()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4692) **call_expression** `GetDXUTState()`
- [L4692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4692) **call_expression** `GetDXUTState().GetCurrentDeviceSettings()`
- [L4692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4692) **init_declarator** `* pDS = GetDXUTState().GetCurrentDeviceSettings()`
- [L4693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4693) **if_statement** `if( pDS )`
- [L4695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4695) **return_statement** `return pDS->pp;`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4700) **call_expression** `SecureZeroMemory( &pp, sizeof(D3DPRESENT_PARAMETERS) )`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4700) **sizeof_expression** `sizeof(D3DPRESENT_PARAMETERS)`
- [L4701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4701) **return_statement** `return pp;`


### DXUTGetDeviceSettings — [L4710–4723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4710-L4723)

`DXUTDeviceSettings DXUTGetDeviceSettings()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4712) **call_expression** `GetDXUTState()`
- [L4712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4712) **call_expression** `GetDXUTState().GetCurrentDeviceSettings()`
- [L4712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4712) **init_declarator** `* pDS = GetDXUTState().GetCurrentDeviceSettings()`
- [L4713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4713) **if_statement** `if( pDS )`
- [L4715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4715) **return_statement** `return *pDS;`
- [L4720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4720) **call_expression** `SecureZeroMemory( &ds, sizeof(DXUTDeviceSettings) )`
- [L4720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4720) **sizeof_expression** `sizeof(DXUTDeviceSettings)`
- [L4721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4721) **return_statement** `return ds;`


### DXUTDisplayErrorMessage — [L4733–4769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4733-L4769)

`void DXUTDisplayErrorMessage( HRESULT hr )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4738) **init_declarator** `bFound = true`
- [L4739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4739) **switch_statement** `switch( hr )`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4741) **assignment_expression** `nExitCode = 2`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4741) **break_statement** `break;`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4741) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4741) **case_statement** `case DXUTERR_NODIRECT3D`
- [L4742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4742) **assignment_expression** `nExitCode = 10`
- [L4742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4742) **break_statement** `break;`
- [L4742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4742) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4742) **case_statement** `case DXUTERR_INCORRECTVERSION`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4743) **assignment_expression** `nExitCode = 4`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4743) **break_statement** `break;`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4743) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4743) **case_statement** `case DXUTERR_MEDIANOTFOUND`
- [L4744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4744) **assignment_expression** `nExitCode = 5`
- [L4744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4744) **break_statement** `break;`
- [L4744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4744) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4744) **case_statement** `case DXUTERR_NONZEROREFCOUNT`
- [L4745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4745) **assignment_expression** `nExitCode = 6`
- [L4745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4745) **break_statement** `break;`
- [L4745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4745) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4745) **case_statement** `case DXUTERR_CREATINGDEVICE`
- [L4746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4746) **assignment_expression** `nExitCode = 7`
- [L4746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4746) **break_statement** `break;`
- [L4746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4746) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4746) **case_statement** `case DXUTERR_RESETTINGDEVICE`
- [L4747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4747) **assignment_expression** `nExitCode = 8`
- [L4747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4747) **break_statement** `break;`
- [L4747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4747) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4747) **case_statement** `case DXUTERR_CREATINGDEVICEOBJECTS`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4748) **assignment_expression** `nExitCode = 9`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4748) **break_statement** `break;`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4748) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4748) **case_statement** `case DXUTERR_RESETTINGDEVICEOBJECTS`
- [L4749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4749) **case_statement** `case DXUTERR_NOCOMPATIBLEDEVICES`
- [L4750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4750) **assignment_expression** `nExitCode = 3`
- [L4751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4751) **binary_expression** `GetSystemMetrics(SM_REMOTESESSION) != 0`
- [L4751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4751) **call_expression** `GetSystemMetrics(SM_REMOTESESSION)`
- [L4751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4751) **if_statement** `if( GetSystemMetrics(SM_REMOTESESSION) != 0 )`
- [L4752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4752) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4754) **call_expression** `StringCchCopyW( strBuffer, 512, L"<string>" )`
- [L4755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4755) **break_statement** `break;`
- [L4756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4756) **assignment_expression** `bFound = false`
- [L4756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4756) **assignment_expression** `nExitCode = 1`
- [L4756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4756) **break_statement** `break;`
- [L4756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4756) **case_statement** `default`
- [L4759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4759) **call_expression** `GetDXUTState()`
- [L4759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4759) **call_expression** `GetDXUTState().SetExitCode(nExitCode)`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4761) **call_expression** `GetDXUTState()`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4761) **call_expression** `GetDXUTState().GetShowMsgBoxOnError()`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4761) **init_declarator** `bShowMsgBoxOnError = GetDXUTState().GetShowMsgBoxOnError()`
- [L4762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4762) **binary_expression** `bFound && bShowMsgBoxOnError`
- [L4762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4762) **if_statement** `if( bFound && bShowMsgBoxOnError )`
- [L4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4764) **binary_expression** `DXUTGetWindowTitle()[0] == 0`
- [L4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4764) **call_expression** `DXUTGetWindowTitle()`
- [L4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4764) **if_statement** `if( DXUTGetWindowTitle()[0] == 0 )`
- [L4765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4765) **binary_expression** `MB_ICONERROR\|MB_OK`
- [L4765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4765) **call_expression** `DXUTGetHWND()`
- [L4765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4765) **call_expression** `MessageBoxW( DXUTGetHWND(), strBuffer, L"<string>", MB_ICONERROR\|MB_OK )`
- [L4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4767) **binary_expression** `MB_ICONERROR\|MB_OK`
- [L4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4767) **call_expression** `DXUTGetHWND()`
- [L4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4767) **call_expression** `DXUTGetWindowTitle()`
- [L4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4767) **call_expression** `MessageBoxW( DXUTGetHWND(), strBuffer, DXUTGetWindowTitle(), MB_ICONERROR\|MB_OK )`


### DXUTTrace — [L4775–4783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4775-L4783)

`HRESULT WINAPI DXUTTrace( const CHAR* strFile, DWORD dwLine, HRESULT hr, const WCHAR* strMsg, bool bPopMsgBox )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4778) **call_expression** `GetDXUTState()`
- [L4778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4778) **call_expression** `GetDXUTState().GetShowMsgBoxOnError()`
- [L4778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4778) **init_declarator** `bShowMsgBoxOnError = GetDXUTState().GetShowMsgBoxOnError()`
- [L4779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4779) **binary_expression** `bPopMsgBox && bShowMsgBoxOnError == false`
- [L4779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4779) **binary_expression** `bShowMsgBoxOnError == false`
- [L4779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4779) **if_statement** `if( bPopMsgBox && bShowMsgBoxOnError == false )`
- [L4780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4780) **assignment_expression** `bPopMsgBox = false`
- [L4782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4782) **call_expression** `DXTraceW( strFile, dwLine, hr, strMsg, bPopMsgBox )`
- [L4782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4782) **return_statement** `return DXTraceW( strFile, dwLine, hr, strMsg, bPopMsgBox );`


### DXUTCheckForWindowChangingMonitors — [L4790–4852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4790-L4852)

`void DXUTCheckForWindowChangingMonitors()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4793) **call_expression** `GetDXUTState()`
- [L4793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4793) **call_expression** `GetDXUTState().GetAutoChangeAdapter()`
- [L4793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4793) **if_statement** `if( !GetDXUTState().GetAutoChangeAdapter() \|\| GetDXUTState().GetIgnoreSizeChange() \|\| !GetDXUTState().GetDeviceCreated() \|\| !GetDXUTState().GetCurrentDeviceSettings()->pp.Windowed )`
- [L4793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4793) **unary_expression** `!GetDXUTState().GetAutoChangeAdapter()`
- [L4793–4794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4793-L4794) **binary_expression** `!GetDXUTState().GetAutoChangeAdapter() \|\| GetDXUTState().GetIgnoreSizeChange()`
- [L4793–4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4793-L4795) **binary_expression** `!GetDXUTState().GetAutoChangeAdapter() \|\| GetDXUTState().GetIgnoreSizeChange() \|\| !GetDXUTState().GetDeviceCreated()`
- [L4793–4796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4793-L4796) **binary_expression** `!GetDXUTState().GetAutoChangeAdapter() \|\| GetDXUTState().GetIgnoreSizeChange() \|\| !GetDXUTState().GetDeviceCreated() \|\| !GetDXUTState().GetCurrentDeviceSettings()->pp.Windowed`
- [L4794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4794) **call_expression** `GetDXUTState()`
- [L4794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4794) **call_expression** `GetDXUTState().GetIgnoreSizeChange()`
- [L4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4795) **call_expression** `GetDXUTState()`
- [L4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4795) **call_expression** `GetDXUTState().GetDeviceCreated()`
- [L4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4795) **unary_expression** `!GetDXUTState().GetDeviceCreated()`
- [L4796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4796) **call_expression** `GetDXUTState()`
- [L4796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4796) **call_expression** `GetDXUTState().GetCurrentDeviceSettings()`
- [L4796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4796) **unary_expression** `!GetDXUTState().GetCurrentDeviceSettings()->pp.Windowed`
- [L4798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4798) **return_statement** `return;`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4802) **call_expression** `DXUTGetHWND()`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4802) **call_expression** `MonitorFromWindow( DXUTGetHWND(), MONITOR_DEFAULTTOPRIMARY )`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4802) **init_declarator** `hWindowMonitor = MonitorFromWindow( DXUTGetHWND(), MONITOR_DEFAULTTOPRIMARY )`
- [L4803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4803) **call_expression** `GetDXUTState()`
- [L4803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4803) **call_expression** `GetDXUTState().GetAdapterMonitor()`
- [L4803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4803) **init_declarator** `hAdapterMonitor = GetDXUTState().GetAdapterMonitor()`
- [L4804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4804) **binary_expression** `hWindowMonitor != hAdapterMonitor`
- [L4804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4804) **if_statement** `if( hWindowMonitor != hAdapterMonitor )`
- [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4807) **call_expression** `DXUTGetAdapterOrdinalFromMonitor( hWindowMonitor, &newOrdinal )`
- [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4807) **call_expression** `SUCCEEDED( DXUTGetAdapterOrdinalFromMonitor( hWindowMonitor, &newOrdinal ) )`
- [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4807) **if_statement** `if( SUCCEEDED( DXUTGetAdapterOrdinalFromMonitor( hWindowMonitor, &newOrdinal ) ) )`
- [L4810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4810) **call_expression** `DXUTGetDeviceSettings()`
- [L4810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4810) **init_declarator** `deviceSettings = DXUTGetDeviceSettings()`
- [L4811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4811) **assignment_expression** `deviceSettings.AdapterOrdinal = newOrdinal`
- [L4814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4814) **assignment_expression** `matchOptions.eAdapterOrdinal = DXUTMT_PRESERVE_INPUT`
- [L4815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4815) **assignment_expression** `matchOptions.eDeviceType = DXUTMT_CLOSEST_TO_INPUT`
- [L4816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4816) **assignment_expression** `matchOptions.eWindowed = DXUTMT_CLOSEST_TO_INPUT`
- [L4817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4817) **assignment_expression** `matchOptions.eAdapterFormat = DXUTMT_CLOSEST_TO_INPUT`
- [L4818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4818) **assignment_expression** `matchOptions.eVertexProcessing = DXUTMT_CLOSEST_TO_INPUT`
- [L4819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4819) **assignment_expression** `matchOptions.eResolution = DXUTMT_CLOSEST_TO_INPUT`
- [L4820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4820) **assignment_expression** `matchOptions.eBackBufferFormat = DXUTMT_CLOSEST_TO_INPUT`
- [L4821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4821) **assignment_expression** `matchOptions.eBackBufferCount = DXUTMT_CLOSEST_TO_INPUT`
- [L4822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4822) **assignment_expression** `matchOptions.eMultiSample = DXUTMT_CLOSEST_TO_INPUT`
- [L4823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4823) **assignment_expression** `matchOptions.eSwapEffect = DXUTMT_CLOSEST_TO_INPUT`
- [L4824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4824) **assignment_expression** `matchOptions.eDepthFormat = DXUTMT_CLOSEST_TO_INPUT`
- [L4825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4825) **assignment_expression** `matchOptions.eStencilFormat = DXUTMT_CLOSEST_TO_INPUT`
- [L4826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4826) **assignment_expression** `matchOptions.ePresentFlags = DXUTMT_CLOSEST_TO_INPUT`
- [L4827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4827) **assignment_expression** `matchOptions.eRefreshRate = DXUTMT_CLOSEST_TO_INPUT`
- [L4828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4828) **assignment_expression** `matchOptions.ePresentInterval = DXUTMT_CLOSEST_TO_INPUT`
- [L4830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4830) **assignment_expression** `hr = DXUTFindValidDeviceSettings( &deviceSettings, &deviceSettings, &matchOptions )`
- [L4830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4830) **call_expression** `DXUTFindValidDeviceSettings( &deviceSettings, &deviceSettings, &matchOptions )`
- [L4831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4831) **call_expression** `SUCCEEDED(hr)`
- [L4831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4831) **if_statement** `if( SUCCEEDED(hr) )`
- [L4835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4835) **assignment_expression** `hr = DXUTChangeDevice( &deviceSettings, NULL, false, false )`
- [L4835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4835) **call_expression** `DXUTChangeDevice( &deviceSettings, NULL, false, false )`
- [L4838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4838) **binary_expression** `hr == E_ABORT`
- [L4838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4838) **if_statement** `if( hr == E_ABORT )`
- [L4841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4841) **call_expression** `GetDXUTState()`
- [L4841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4841) **call_expression** `GetDXUTState().SetAutoChangeAdapter( false )`
- [L4843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4843) **call_expression** `FAILED(hr)`
- [L4843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4843) **if_statement** `if( FAILED(hr) )`
- [L4845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4845) **call_expression** `DXUTShutdown()`
- [L4846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4846) **call_expression** `DXUTPause( false, false )`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4847) **return_statement** `return;`


### DXUTGetAdapterOrdinalFromMonitor — [L4858–4878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4858-L4878)

`HRESULT DXUTGetAdapterOrdinalFromMonitor( HMONITOR hMonitor, UINT* pAdapterOrdinal )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4860) **assignment_expression** `*pAdapterOrdinal = 0`
- [L4862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4862) **call_expression** `DXUTPrepareEnumerationObject()`
- [L4862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4862) **init_declarator** `* pd3dEnum = DXUTPrepareEnumerationObject()`
- [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4863) **call_expression** `DXUTGetD3DObject()`
- [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4863) **init_declarator** `* pD3D = DXUTGetD3DObject()`
- [L4865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4865) **call_expression** `pd3dEnum->GetAdapterInfoList()`
- [L4865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4865) **init_declarator** `* pAdapterList = pd3dEnum->GetAdapterInfoList()`
- [L4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4866) **binary_expression** `iAdapter<pAdapterList->GetSize()`
- [L4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4866) **call_expression** `pAdapterList->GetSize()`
- [L4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4866) **for_statement** `for( int iAdapter=0; iAdapter<pAdapterList->GetSize(); iAdapter++ )`
- [L4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4866) **init_declarator** `iAdapter=0`
- [L4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4866) **update_expression** `iAdapter++`
- [L4868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4868) **call_expression** `pAdapterList->GetAt(iAdapter)`
- [L4868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4868) **init_declarator** `* pAdapterInfo = pAdapterList->GetAt(iAdapter)`
- [L4869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4869) **call_expression** `pD3D->GetAdapterMonitor( pAdapterInfo->AdapterOrdinal )`
- [L4869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4869) **init_declarator** `hAdapterMonitor = pD3D->GetAdapterMonitor( pAdapterInfo->AdapterOrdinal )`
- [L4870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4870) **binary_expression** `hAdapterMonitor == hMonitor`
- [L4870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4870) **if_statement** `if( hAdapterMonitor == hMonitor )`
- [L4872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4872) **assignment_expression** `*pAdapterOrdinal = pAdapterInfo->AdapterOrdinal`
- [L4873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4873) **return_statement** `return S_OK;`
- [L4877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4877) **return_statement** `return E_FAIL;`


### DXUTMapButtonToArrayIndex — [L4884–4899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4884-L4899)

`int DXUTMapButtonToArrayIndex( BYTE vButton )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4886) **switch_statement** `switch( vButton )`
- [L4888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4888) **case_statement** `case MK_LBUTTON`
- [L4888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4888) **return_statement** `return 0;`
- [L4889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4889) **case_statement** `case VK_MBUTTON`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4890) **case_statement** `case MK_MBUTTON`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4890) **return_statement** `return 1;`
- [L4891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4891) **case_statement** `case MK_RBUTTON`
- [L4891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4891) **return_statement** `return 2;`
- [L4892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4892) **case_statement** `case VK_XBUTTON1`
- [L4893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4893) **case_statement** `case MK_XBUTTON1`
- [L4893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4893) **return_statement** `return 3;`
- [L4894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4894) **case_statement** `case VK_XBUTTON2`
- [L4895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4895) **case_statement** `case MK_XBUTTON2`
- [L4895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4895) **return_statement** `return 4;`
- [L4898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4898) **return_statement** `return 0;`


### DXUTInitHWCursor — [L4905–4923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4905-L4923)

`void DXUTInitHWCursor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4908) **call_expression** `DXUTIsWindowed()`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4908) **if_statement** `if( !DXUTIsWindowed() )`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4908) **unary_expression** `!DXUTIsWindowed()`
- [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4910) **call_expression** `DXUTGetHWNDDeviceFullScreen()`
- [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4910) **call_expression** `GetClassLongPtr( DXUTGetHWNDDeviceFullScreen(), GCLP_HCURSOR )`
- [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4910) **cast_expression** `(HCURSOR)(ULONG_PTR)GetClassLongPtr( DXUTGetHWNDDeviceFullScreen(), GCLP_HCURSOR )`
- [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4910) **cast_expression** `(ULONG_PTR)GetClassLongPtr( DXUTGetHWNDDeviceFullScreen(), GCLP_HCURSOR )`
- [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4910) **init_declarator** `hCursor = (HCURSOR)(ULONG_PTR)GetClassLongPtr( DXUTGetHWNDDeviceFullScreen(), GCLP_HCURSOR )`
- [L4911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4911) **call_expression** `DXUTSetDeviceCursor( GetDXUTState().GetD3DDevice(), hCursor, false )`
- [L4911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4911) **call_expression** `GetDXUTState()`
- [L4911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4911) **call_expression** `GetDXUTState().GetD3DDevice()`
- [L4912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4912) **call_expression** `DXUTGetD3DDevice()`
- [L4912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4912) **call_expression** `DXUTGetD3DDevice()->ShowCursor( true )`
- [L4916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4916) **call_expression** `DXUTGetHWNDDeviceFullScreen()`
- [L4916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4916) **call_expression** `GetWindowRect( DXUTGetHWNDDeviceFullScreen(), &rcWindow )`
- [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4917) **call_expression** `ClipCursor( &rcWindow )`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4921) **call_expression** `ClipCursor( NULL )`


### DXUTSetDeviceCursor — [L4928–5085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4928-L5085)

`HRESULT DXUTSetDeviceCursor( IDirect3DDevice9* pd3dDevice, HCURSOR hCursor, bool bAddWatermark )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4930) **init_declarator** `hr = E_FAIL`
- [L4933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4933) **init_declarator** `pCursorSurface = NULL`
- [L4934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4934) **init_declarator** `hdcColor = NULL`
- [L4935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4935) **init_declarator** `hdcMask = NULL`
- [L4936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4936) **init_declarator** `hdcScreen = NULL`
- [L4946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4946) **init_declarator** `* pcrArrayColor = NULL`
- [L4947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4947) **init_declarator** `* pcrArrayMask = NULL`
- [L4951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4951) **call_expression** `SecureZeroMemory( &iconinfo, sizeof(iconinfo) )`
- [L4951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4951) **sizeof_expression** `sizeof(iconinfo)`
- [L4952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4952) **call_expression** `GetIconInfo( hCursor, &iconinfo )`
- [L4952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4952) **if_statement** `if( !GetIconInfo( hCursor, &iconinfo ) )`
- [L4952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4952) **unary_expression** `!GetIconInfo( hCursor, &iconinfo )`
- [L4953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4953) **goto_statement** `goto End;`
- [L4955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4955) **binary_expression** `(LPVOID)&bm`
- [L4955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4955) **binary_expression** `0 == GetObject((HGDIOBJ)iconinfo.hbmMask, sizeof(BITMAP), (LPVOID)&bm)`
- [L4955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4955) **call_expression** `GetObject((HGDIOBJ)iconinfo.hbmMask, sizeof(BITMAP), (LPVOID)&bm)`
- [L4955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4955) **cast_expression** `(HGDIOBJ)iconinfo.hbmMask`
- [L4955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4955) **if_statement** `if (0 == GetObject((HGDIOBJ)iconinfo.hbmMask, sizeof(BITMAP), (LPVOID)&bm))`
- [L4955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4955) **sizeof_expression** `sizeof(BITMAP)`
- [L4956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4956) **goto_statement** `goto End;`
- [L4957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4957) **assignment_expression** `dwWidth = bm.bmWidth`
- [L4958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4958) **assignment_expression** `dwHeightSrc = bm.bmHeight`
- [L4960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4960) **binary_expression** `iconinfo.hbmColor == NULL`
- [L4960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4960) **if_statement** `if( iconinfo.hbmColor == NULL )`
- [L4962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4962) **assignment_expression** `bBWCursor = TRUE`
- [L4963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4963) **assignment_expression** `dwHeightDest = dwHeightSrc / 2`
- [L4963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4963) **binary_expression** `dwHeightSrc / 2`
- [L4967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4967) **assignment_expression** `bBWCursor = FALSE`
- [L4968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4968) **assignment_expression** `dwHeightDest = dwHeightSrc`
- [L4972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4972) **if_statement** `if( FAILED( hr = pd3dDevice->CreateOffscreenPlainSurface( dwWidth, dwHeightDest, D3DFMT_A8R8G8B8, D3DPOOL_SCRATCH, &pCursorSurface, NULL ) ) )`
- [L4972–4973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4972-L4973) **assignment_expression** `hr = pd3dDevice->CreateOffscreenPlainSurface( dwWidth, dwHeightDest, D3DFMT_A8R8G8B8, D3DPOOL_SCRATCH, &pCursorSurface, NULL )`
- [L4972–4973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4972-L4973) **call_expression** `FAILED( hr = pd3dDevice->CreateOffscreenPlainSurface( dwWidth, dwHeightDest, D3DFMT_A8R8G8B8, D3DPOOL_SCRATCH, &pCursorSurface, NULL ) )`
- [L4972–4973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4972-L4973) **call_expression** `pd3dDevice->CreateOffscreenPlainSurface( dwWidth, dwHeightDest, D3DFMT_A8R8G8B8, D3DPOOL_SCRATCH, &pCursorSurface, NULL )`
- [L4975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4975) **goto_statement** `goto End;`
- [L4978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4978) **assignment_expression** `pcrArrayMask = new DWORD[dwWidth * dwHeightSrc]`
- [L4978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4978) **binary_expression** `dwWidth * dwHeightSrc`
- [L4978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4978) **new_expression** `new DWORD[dwWidth * dwHeightSrc]`
- [L4980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4980) **call_expression** `SecureZeroMemory(&bmi, sizeof(bmi))`
- [L4980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4980) **sizeof_expression** `sizeof(bmi)`
- [L4981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4981) **assignment_expression** `bmi.bmiHeader.biSize = sizeof(bmi.bmiHeader)`
- [L4981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4981) **sizeof_expression** `sizeof(bmi.bmiHeader)`
- [L4982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4982) **assignment_expression** `bmi.bmiHeader.biWidth = dwWidth`
- [L4983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4983) **assignment_expression** `bmi.bmiHeader.biHeight = dwHeightSrc`
- [L4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4984) **assignment_expression** `bmi.bmiHeader.biPlanes = 1`
- [L4985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4985) **assignment_expression** `bmi.bmiHeader.biBitCount = 32`
- [L4986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4986) **assignment_expression** `bmi.bmiHeader.biCompression = BI_RGB`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4988) **assignment_expression** `hdcScreen = GetDC( NULL )`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4988) **call_expression** `GetDC( NULL )`
- [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4989) **assignment_expression** `hdcMask = CreateCompatibleDC( hdcScreen )`
- [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4989) **call_expression** `CreateCompatibleDC( hdcScreen )`
- [L4990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4990) **binary_expression** `hdcMask == NULL`
- [L4990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4990) **if_statement** `if( hdcMask == NULL )`
- [L4992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4992) **assignment_expression** `hr = E_FAIL`
- [L4993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4993) **goto_statement** `goto End;`
- [L4995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4995) **assignment_expression** `hgdiobjOld = SelectObject(hdcMask, iconinfo.hbmMask)`
- [L4995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4995) **call_expression** `SelectObject(hdcMask, iconinfo.hbmMask)`
- [L4996–4997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4996-L4997) **call_expression** `GetDIBits(hdcMask, iconinfo.hbmMask, 0, dwHeightSrc, pcrArrayMask, &bmi, DIB_RGB_COLORS)`
- [L4998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4998) **call_expression** `SelectObject(hdcMask, hgdiobjOld)`
- [L5000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5000) **if_statement** `if (!bBWCursor)`
- [L5000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5000) **unary_expression** `!bBWCursor`
- [L5002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5002) **assignment_expression** `pcrArrayColor = new DWORD[dwWidth * dwHeightDest]`
- [L5002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5002) **binary_expression** `dwWidth * dwHeightDest`
- [L5002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5002) **new_expression** `new DWORD[dwWidth * dwHeightDest]`
- [L5003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5003) **assignment_expression** `hdcColor = CreateCompatibleDC( hdcScreen )`
- [L5003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5003) **call_expression** `CreateCompatibleDC( hdcScreen )`
- [L5004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5004) **binary_expression** `hdcColor == NULL`
- [L5004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5004) **if_statement** `if( hdcColor == NULL )`
- [L5006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5006) **assignment_expression** `hr = E_FAIL`
- [L5007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5007) **goto_statement** `goto End;`
- [L5009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5009) **call_expression** `SelectObject(hdcColor, iconinfo.hbmColor)`
- [L5010–5011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5010-L5011) **call_expression** `GetDIBits(hdcColor, iconinfo.hbmColor, 0, dwHeightDest, pcrArrayColor, &bmi, DIB_RGB_COLORS)`
- [L5016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5016) **call_expression** `pCursorSurface->LockRect( &lr, NULL, 0 )`
- [L5017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5017) **assignment_expression** `pBitmap = (DWORD*)lr.pBits`
- [L5017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5017) **cast_expression** `(DWORD*)lr.pBits`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5018) **assignment_expression** `y = 0`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5018) **binary_expression** `y < dwHeightDest`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5018) **for_statement** `for( y = 0; y < dwHeightDest; y++ )`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5018) **update_expression** `y++`
- [L5020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5020) **assignment_expression** `x = 0`
- [L5020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5020) **binary_expression** `x < dwWidth`
- [L5020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5020) **for_statement** `for( x = 0; x < dwWidth; x++ )`
- [L5020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5020) **update_expression** `x++`
- [L5022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5022) **if_statement** `if (bBWCursor)`
- [L5024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5024) **assignment_expression** `crColor = pcrArrayMask[dwWidth*(dwHeightDest-1-y) + x]`
- [L5024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5024) **binary_expression** `dwHeightDest-1`
- [L5024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5024) **binary_expression** `dwHeightDest-1-y`
- [L5024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5024) **binary_expression** `dwWidth*(dwHeightDest-1-y)`
- [L5024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5024) **binary_expression** `dwWidth*(dwHeightDest-1-y) + x`
- [L5025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5025) **assignment_expression** `crMask = pcrArrayMask[dwWidth*(dwHeightSrc-1-y) + x]`
- [L5025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5025) **binary_expression** `dwHeightSrc-1`
- [L5025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5025) **binary_expression** `dwHeightSrc-1-y`
- [L5025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5025) **binary_expression** `dwWidth*(dwHeightSrc-1-y)`
- [L5025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5025) **binary_expression** `dwWidth*(dwHeightSrc-1-y) + x`
- [L5029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5029) **assignment_expression** `crColor = pcrArrayColor[dwWidth*(dwHeightDest-1-y) + x]`
- [L5029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5029) **binary_expression** `dwHeightDest-1`
- [L5029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5029) **binary_expression** `dwHeightDest-1-y`
- [L5029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5029) **binary_expression** `dwWidth*(dwHeightDest-1-y)`
- [L5029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5029) **binary_expression** `dwWidth*(dwHeightDest-1-y) + x`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5030) **assignment_expression** `crMask = pcrArrayMask[dwWidth*(dwHeightDest-1-y) + x]`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5030) **binary_expression** `dwHeightDest-1`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5030) **binary_expression** `dwHeightDest-1-y`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5030) **binary_expression** `dwWidth*(dwHeightDest-1-y)`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5030) **binary_expression** `dwWidth*(dwHeightDest-1-y) + x`
- [L5032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5032) **binary_expression** `crMask == 0`
- [L5032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5032) **if_statement** `if (crMask == 0)`
- [L5033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5033) **assignment_expression** `pBitmap[dwWidth*y + x] = 0xff000000 \| crColor`
- [L5033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5033) **binary_expression** `0xff000000 \| crColor`
- [L5033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5033) **binary_expression** `dwWidth*y`
- [L5033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5033) **binary_expression** `dwWidth*y + x`
- [L5035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5035) **assignment_expression** `pBitmap[dwWidth*y + x] = 0x00000000`
- [L5035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5035) **binary_expression** `dwWidth*y`
- [L5035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5035) **binary_expression** `dwWidth*y + x`
- [L5043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5043) **binary_expression** `bAddWatermark && x < 12`
- [L5043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5043) **binary_expression** `bAddWatermark && x < 12 && y < 5`
- [L5043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5043) **binary_expression** `x < 12`
- [L5043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5043) **binary_expression** `y < 5`
- [L5043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5043) **if_statement** `if( bAddWatermark && x < 12 && y < 5 )`
- [L5051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5051) **init_declarator** `wMask[5] = { 0xccc0, 0xa2a0, 0xa4a0, 0xa2a0, 0xccc0 }`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5052) **binary_expression** `1 << (15 - x)`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5052) **binary_expression** `15 - x`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5052) **binary_expression** `wMask[y] & (1 << (15 - x))`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5052) **if_statement** `if( wMask[y] & (1 << (15 - x)) )`
- [L5054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5054) **assignment_expression** `pBitmap[dwWidth*y + x] \|= 0xff808080`
- [L5054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5054) **binary_expression** `dwWidth*y`
- [L5054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5054) **binary_expression** `dwWidth*y + x`
- [L5059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5059) **call_expression** `pCursorSurface->UnlockRect()`
- [L5062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5062) **if_statement** `if( FAILED( hr = pd3dDevice->SetCursorProperties( iconinfo.xHotspot, iconinfo.yHotspot, pCursorSurface ) ) )`
- [L5062–5063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5062-L5063) **assignment_expression** `hr = pd3dDevice->SetCursorProperties( iconinfo.xHotspot, iconinfo.yHotspot, pCursorSurface )`
- [L5062–5063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5062-L5063) **call_expression** `FAILED( hr = pd3dDevice->SetCursorProperties( iconinfo.xHotspot, iconinfo.yHotspot, pCursorSurface ) )`
- [L5062–5063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5062-L5063) **call_expression** `pd3dDevice->SetCursorProperties( iconinfo.xHotspot, iconinfo.yHotspot, pCursorSurface )`
- [L5065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5065) **goto_statement** `goto End;`
- [L5068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5068) **assignment_expression** `hr = S_OK`
- [L5071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5071) **binary_expression** `iconinfo.hbmMask != NULL`
- [L5071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5071) **if_statement** `if( iconinfo.hbmMask != NULL )`
- [L5072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5072) **call_expression** `DeleteObject( iconinfo.hbmMask )`
- [L5073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5073) **binary_expression** `iconinfo.hbmColor != NULL`
- [L5073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5073) **if_statement** `if( iconinfo.hbmColor != NULL )`
- [L5074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5074) **call_expression** `DeleteObject( iconinfo.hbmColor )`
- [L5075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5075) **binary_expression** `hdcScreen != NULL`
- [L5075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5075) **if_statement** `if( hdcScreen != NULL )`
- [L5076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5076) **call_expression** `ReleaseDC( NULL, hdcScreen )`
- [L5077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5077) **binary_expression** `hdcColor != NULL`
- [L5077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5077) **if_statement** `if( hdcColor != NULL )`
- [L5078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5078) **call_expression** `DeleteDC( hdcColor )`
- [L5079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5079) **binary_expression** `hdcMask != NULL`
- [L5079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5079) **if_statement** `if( hdcMask != NULL )`
- [L5080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5080) **call_expression** `DeleteDC( hdcMask )`
- [L5081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5081) **call_expression** `SAFE_DELETE_ARRAY( pcrArrayColor )`
- [L5082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5082) **call_expression** `SAFE_DELETE_ARRAY( pcrArrayMask )`
- [L5083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5083) **call_expression** `SAFE_RELEASE( pCursorSurface )`
- [L5084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5084) **return_statement** `return hr;`


### DXUTGetDesktopResolution — [L5091–5104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5091-L5104)

`void DXUTGetDesktopResolution( UINT AdapterOrdinal, DWORD* pdwWidth, DWORD* pdwHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5093) **call_expression** `DXUTPrepareEnumerationObject()`
- [L5093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5093) **init_declarator** `* pd3dEnum = DXUTPrepareEnumerationObject()`
- [L5094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5094) **call_expression** `pd3dEnum->GetAdapterInfo( AdapterOrdinal )`
- [L5094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5094) **init_declarator** `* pAdapterInfo = pd3dEnum->GetAdapterInfo( AdapterOrdinal )`
- [L5096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5096) **call_expression** `SecureZeroMemory( &devMode, sizeof(DEVMODE) )`
- [L5096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5096) **sizeof_expression** `sizeof(DEVMODE)`
- [L5097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5097) **assignment_expression** `devMode.dmSize = sizeof(DEVMODE)`
- [L5097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5097) **sizeof_expression** `sizeof(DEVMODE)`
- [L5099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5099) **call_expression** `MultiByteToWideChar( CP_ACP, 0, pAdapterInfo->AdapterIdentifier.DeviceName, -1, strDeviceName, 256 )`
- [L5100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5100) **assignment_expression** `strDeviceName[255] = 0`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5101) **call_expression** `EnumDisplaySettingsW( strDeviceName, ENUM_REGISTRY_SETTINGS, &devMode )`
- [L5102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5102) **assignment_expression** `*pdwWidth = devMode.dmPelsWidth`
- [L5103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5103) **assignment_expression** `*pdwHeight = devMode.dmPelsHeight`


## Global, member initializer and inline expression evidence
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L25) **init_declarator** `g_bThreadSafe = true`


## Call-name cross-reference candidates
- [`Add`](../../../symbols/61.md#sym-61cc55aa0453184734c3fa0b621eda6fa874bd83): [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2337), [L4545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4545)
- [`AddRef`](../../../symbols/cf.md#sym-cf95dbfbe34af6368ec80f269c857d5cdd1fddde): [L3283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3283)
- [`AdjustWindowRect`](../../../symbols/4b.md#sym-4b98f0099e19b2c156cb117e759a49b59aa7a875): [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L852), [L2901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2901), [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2996), [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3031)
- [`BYTE`](../../../symbols/1d.md#sym-1d7caa593761d5e9b3a933c7c28bf276e5fe0725): [L3969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3969)
- [`CallNextHookEx`](../../../symbols/a6.md#sym-a60a8b1f1264fd9b5bc9dc56819b537bc4921551): [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3092), [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3110)
- [`ClipCursor`](../../../symbols/e7.md#sym-e7d3a67973cb561b36a26897282f98ec890b4370): [L4088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4088), [L4211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4211), [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4917), [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4921)
- [`Contains`](../../../symbols/33.md#sym-33e15d008d511f3101566a2e25203ef2a3f605a0): [L1811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1811), [L1885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1885), [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2046), [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2073), [L2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2500)
- [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L202), [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4398)
- [`CreateCompatibleDC`](../../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4989), [L5003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5003)
- [`CreateDevice`](../../../symbols/de.md#sym-de276deff051fa8de7db996639006882912c22cb): [L3272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3272)
- [`CreateOffscreenPlainSurface`](../../../symbols/44.md#sym-44289f9f77c9cee086000ace4cea0006ab3508f4): [L4972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4972)
- [`CreateWindowW`](../../../symbols/f6.md#sym-f6baa88589b15e8d7e29311ef790b5b9493e0ad7): [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L858)
- [`D3DXCheckVersion`](../../../symbols/90.md#sym-90deb2d7d4c510719027142ca412480b23be50c3): [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L491)
- [`DXTraceW`](../../../symbols/1d.md#sym-1d2e0371efdf411a6e15ff6e1836009a911911e2): [L4782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4782)
- [`DXUTAllowShortcutKeys`](../../../symbols/0e.md#sym-0ecae6cbbe200543a5d1763a1f2f194c7d9062be): [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2840), [L3128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3128), [L3130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3130), [L4200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4200), [L4222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4222), [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4423)
- [`DXUTBuildOptimalDeviceSettings`](../../../symbols/56.md#sym-562c0338d5000274646a6014a381a5e5e0b01afc): [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1437)
- [`DXUTBuildValidDeviceSettings`](../../../symbols/03.md#sym-0322c6a3e83d415aea75cf596bab4d2cc64fb39a): [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1499)
- [`DXUTChangeDevice`](../../../symbols/41.md#sym-4150a35b4fb91d1f8ce2d1caac748f2fdc36999e): [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1065), [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1141), [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1207), [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1264), [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1286), [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1334), [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1347), [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2804), [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3057), [L3488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3488), [L3662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3662), [L3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3695), [L4835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4835)
- [`DXUTCheckForWindowChangingMonitors`](../../../symbols/ce.md#sym-ce096390e5d739ef8c7bd76d370b912cde53f3b9): [L4114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4114), [L4122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4122), [L4129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4129), [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4143), [L4163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4163)
- [`DXUTCheckForWindowSizeChange`](../../../symbols/99.md#sym-99ffdaa5c57844a44f0bca15dfaa23ed57b7c2b1): [L4113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4113), [L4121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4121), [L4128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4128), [L4142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4142), [L4162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4162)
- [`DXUTCleanup3DEnvironment`](../../../symbols/2e.md#sym-2e1f454768e7ac088e27f6f50ead10ec594ddf60): [L2823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2823), [L2830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2830), [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3061), [L4413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4413)
- [`DXUTColorChannelBits`](../../../symbols/d8.md#sym-d8295e257fd0ca8e92f30da588d706cea6d48333): [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1554), [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1642), [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1945), [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1946), [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1955), [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2002), [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2003), [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2307)
- [`DXUTCreate3DEnvironment`](../../../symbols/95.md#sym-95c29193284c6c462b764c1c0ac8aa03d8a1606a): [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2826)
- [`DXUTCreateDevice`](../../../symbols/fb.md#sym-fbd132112e5dee08d9ac69122bf1141654d80bc4): [L3522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3522)
- [`DXUTCreateWindow`](../../../symbols/b7.md#sym-b7b0bbb00b0ecbefb1a486344a24bbdaf487a371): [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L979), [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1103), [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1172)
- [`DXUTD3DFormatToString`](../../../symbols/c1.md#sym-c1309d90f4880d6264eb897797dc5458568b35ef): [L3918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3918), [L3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3923), [L3924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3924), [L3930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3930)
- [`DXUTDepthBits`](../../../symbols/8b.md#sym-8b54b3d1d6ea23d283e56de06e0c2191927f79de): [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1820), [L1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1824), [L2310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2310), [L2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2315)
- [`DXUTDisplayErrorMessage`](../../../symbols/22.md#sym-22123f412326ca80a047f3939ff16a7dceac7e36): [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L493), [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L510), [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1059), [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1200), [L2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2656), [L2795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2795), [L2831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2831), [L3656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3656), [L3686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3686), [L4478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4478)
- [`DXUTDoesDeviceComboMatchPreserveOptions`](../../../symbols/6d.md#sym-6d7fc8a57a006cbfc6d797205010ea8c8132e34b): [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1476)
- [`DXUTFindAdapterFormat`](../../../symbols/b0.md#sym-b0e2c734313c69072f56848a7f2d387fe42b1a4a): [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1135)
- [`DXUTFindValidDeviceSettings`](../../../symbols/f1.md#sym-f13aa1155c71fdd454e25faf573587dd251e6603): [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1056), [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1197), [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1259), [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1284), [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1329), [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1345), [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3653), [L4830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4830)
- [`DXUTFindValidResolution`](../../../symbols/8b.md#sym-8bf5cba971b388989a41c9077e8abf1c9017fab3): [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2192)
- [`DXUTGetAdapterOrdinalFromMonitor`](../../../symbols/e3.md#sym-e356a046acc99de5ac5ba3fc427d5fc933c63a8a): [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4807)
- [`DXUTGetBackBufferSurfaceDesc`](../../../symbols/2c.md#sym-2cf7b96c1bc2c04010cfcdd46bce26e25c2523c0): [L3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3311), [L3401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3401), [L3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3753), [L3754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3754)
- [`DXUTGetCmdParam`](../../../symbols/e6.md#sym-e6f1aec8e77a12566dad8f84ff742fd1f2e63133): [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L570), [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L637), [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L648), [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L660), [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L672), [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L684), [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L697)
- [`DXUTGetD3DDevice`](../../../symbols/10.md#sym-107ec0fcc9f6e53ec11e6eb839770ea4e91e3357): [L2774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2774), [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2851), [L3316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3316), [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3318), [L3337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3337), [L3339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3339), [L3364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3364), [L3592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3592), [L3731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3731), [L3743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3743), [L4043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4043), [L4170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4170), [L4336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4336), [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4441), [L4912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4912)
- [`DXUTGetD3DObject`](../../../symbols/bb.md#sym-bb20a3e0c4b0ad8fa5738a6a7912371fadce87b0): [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L498), [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1388), [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1422), [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1516), [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2089), [L2632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2632), [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2648), [L2842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2842), [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2930), [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2972), [L3271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3271), [L3628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3628), [L4427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4427), [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4863)
- [`DXUTGetDeviceSettings`](../../../symbols/e9.md#sym-e939739b3a5968ab520d3fa89f74c89f9e3aa8dd): [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1224), [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1306), [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3054), [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3485), [L3650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3650), [L4810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4810)
- [`DXUTGetElapsedTime`](../../../symbols/de.md#sym-dec3246f43b724970542d8b9504691c0a59abba4): [L4051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4051), [L4584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4584)
- [`DXUTGetEnumeration`](../../../symbols/73.md#sym-737f9481614146685e4d7e8ee9a6032fc3c43cd7): [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1370)
- [`DXUTGetGlobalResourceCache`](../../../symbols/cf.md#sym-cf8433b4d05272a2c3c3a4daf59f73830db063e5): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L209), [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3306), [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3328), [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3378), [L3395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3395), [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3420), [L4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4455), [L4467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4467)
- [`DXUTGetGlobalTimer`](../../../symbols/3d.md#sym-3d5f973eec94c316907bb88056502515c5a2068a): [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L515), [L3451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3451), [L3456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3456), [L3708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3708), [L3709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3709), [L3877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3877), [L4271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4271)
- [`DXUTGetHWND`](../../../symbols/16.md#sym-161d4be9c63a99d35a861bdb6b5cb359688e3abb): [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2932), [L2977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2977), [L3070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3070), [L3071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3071), [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3476), [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3531), [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3752), [L4099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4099), [L4407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4407), [L4622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4622), [L4765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4765), [L4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4767), [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4802)
- [`DXUTGetHWNDDeviceFullScreen`](../../../symbols/97.md#sym-977a3bc037bfae85a41c2efbe52ae669643a95a4): [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2526), [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2712), [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2713), [L2716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2716), [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2745), [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2748), [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2751), [L2753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2753), [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2755), [L2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2764), [L2767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2767), [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4910), [L4916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4916)
- [`DXUTGetHWNDDeviceWindowed`](../../../symbols/fd.md#sym-fd942a3088bb8e15cee8d89a029613d14784f845): [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2526), [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2707), [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2712), [L2716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2716), [L2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2719), [L2733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2733), [L2734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2734), [L2751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2751), [L2862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2862), [L2873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2873), [L2881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2881), [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2889), [L2891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2891), [L2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2894), [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2912), [L2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2925), [L2936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2936), [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2944), [L2962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2962), [L2963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2963), [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2964), [L2965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2965), [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2988), [L2996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2996), [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3023), [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3031), [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3038), [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3046)
- [`DXUTGetHWNDFocus`](../../../symbols/ad.md#sym-ad38a918c424566a446ad9516b6851fada68e9bb): [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L796), [L3273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3273)
- [`DXUTGetTime`](../../../symbols/a6.md#sym-a6df817aecc1b468961f0a43d623dd5ac0dfd2c6): [L3715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3715), [L4050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4050)
- [`DXUTGetWindowTitle`](../../../symbols/62.md#sym-62414f4f534717b1d6b65dc6f19a53244b7b7ceb): [L4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4764), [L4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4767)
- [`DXUTHandleTimers`](../../../symbols/fb.md#sym-fb023fdbcd4abe5a31cce4c8bcc5f7163edd7bba): [L3724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3724)
- [`DXUTInit`](../../../symbols/69.md#sym-69ac706653ee28708b1ef9eb9e0e2b8b2d3e1d35): [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L791), [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L922)
- [`DXUTInitHWCursor`](../../../symbols/b2.md#sym-b2d3cd6070a97ecdea03b07b55abb3ee5d0f1891): [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3075), [L4187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4187)
- [`DXUTIsMouseButtonDown`](../../../symbols/96.md#sym-965c1e7b46fd0bbd7cceb79cf1991934461805ee): [L4642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4642)
- [`DXUTIsRenderingPaused`](../../../symbols/bc.md#sym-bc6777c70c01ac6c29d013f696420d7e2db99799): [L3596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3596), [L4046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4046), [L4168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4168)
- [`DXUTIsTimePaused`](../../../symbols/45.md#sym-45c6d7c67cadded2969dddf0e52e917fb5ea0ddf): [L4350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4350)
- [`DXUTIsWindowed`](../../../symbols/a2.md#sym-a2e9ec71cf3ccc3676373ba9f0416acdf4dde3ca): [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3127), [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3625), [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4087), [L4168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4168), [L4186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4186), [L4200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4200), [L4208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4208), [L4243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4243), [L4286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4286), [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618), [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4908)
- [`DXUTMapButtonToArrayIndex`](../../../symbols/04.md#sym-04f1579214a0ece00db1f94a1ffa271c773354f2): [L4649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4649)
- [`DXUTOutputDebugStringW`](../../../symbols/ba.md#sym-baab2a365f820949b7e2dc2cd6f32e94c68818b5): [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L728)
- [`DXUTParseCommandLine`](../../../symbols/40.md#sym-403c59499a899badd65c8744d6c9cde98370d595): [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L488)
- [`DXUTPause`](../../../symbols/b7.md#sym-b779a70a908d761754807d9bbe56dcd2cc107790): [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2669), [L2832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2832), [L3062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3062), [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3079), [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4089), [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4110), [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4126), [L4156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4156), [L4161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4161), [L4194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4194), [L4212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4212), [L4228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4228), [L4232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4232), [L4305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4305), [L4307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4307), [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4324), [L4326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4326), [L4353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4353), [L4355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4355), [L4846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4846)
- [`DXUTPrepareEnumerationObject`](../../../symbols/6b.md#sym-6b8543fede8dfce381899e49f71d98c3f6da43d7): [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L985), [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1421), [L2599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2599), [L3299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3299), [L3851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3851), [L3905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3905), [L4862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4862), [L5093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5093)
- [`DXUTRankDeviceCombo`](../../../symbols/7e.md#sym-7eed1769ba08d8da4a96848804c5e3be3c2da2de): [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1480)
- [`DXUTRender3DEnvironment`](../../../symbols/88.md#sym-889332e726f816dea1aeb23d7ccc057cbb3b9cc2): [L3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3567)
- [`DXUTReset3DEnvironment`](../../../symbols/7c.md#sym-7ca0c16b1e6c20bac08691bc8f8566a342688a20): [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2781), [L3675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3675)
- [`DXUTSetConstantFrameTime`](../../../symbols/56.md#sym-56eecfe6e9cecaf69b6aa4eeaadab9a824b00a7e): [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L690)
- [`DXUTSetDeviceCursor`](../../../symbols/78.md#sym-7880e5e2a3d181d47bc030fe416dbf5a44f82725): [L4911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4911)
- [`DXUTShutdown`](../../../symbols/24.md#sym-24bad8fcbbce82faa8d4126954f82e2985f0ac56): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L225), [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1290), [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1351), [L2796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2796), [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2808), [L3657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3657), [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3667), [L3687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3687), [L3697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3697), [L3795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3795), [L4845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4845)
