# RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp — part 3

[Back to file index](DXUTmisc.cpp.md)

- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1673) **call_expression** `Reset()`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1676) **binary_expression** `m_nActiveButtonMask & m_nCurrentButtonMask`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1676) **if_statement** `if( m_nActiveButtonMask & m_nCurrentButtonMask )`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1677) **call_expression** `UpdateMouseDelta( fElapsedTime )`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1680) **call_expression** `UpdateVelocity( fElapsedTime )`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1683) **binary_expression** `m_vVelocity * fElapsedTime`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1683) **init_declarator** `vPosDelta = m_vVelocity * fElapsedTime`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1686) **binary_expression** `m_nActiveButtonMask & m_nCurrentButtonMask`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1686) **if_statement** `if( m_nActiveButtonMask & m_nCurrentButtonMask )`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1689) **init_declarator** `fYawDelta = m_vRotVelocity.x`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1690) **init_declarator** `fPitchDelta = m_vRotVelocity.y`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1693) **if_statement** `if( m_bInvertPitch )`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1694) **assignment_expression** `fPitchDelta = -fPitchDelta`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1694) **unary_expression** `-fPitchDelta`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1696) **assignment_expression** `m_fCameraPitchAngle += fPitchDelta`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1697) **assignment_expression** `m_fCameraYawAngle += fYawDelta`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1700) **assignment_expression** `m_fCameraPitchAngle = __max( -D3DX_PI/2.0f, m_fCameraPitchAngle )`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1700) **binary_expression** `-D3DX_PI/2.0f`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1700) **call_expression** `__max( -D3DX_PI/2.0f, m_fCameraPitchAngle )`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1700) **unary_expression** `-D3DX_PI`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1701) **assignment_expression** `m_fCameraPitchAngle = __min( +D3DX_PI/2.0f, m_fCameraPitchAngle )`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1701) **binary_expression** `+D3DX_PI/2.0f`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1701) **call_expression** `__min( +D3DX_PI/2.0f, m_fCameraPitchAngle )`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1701) **unary_expression** `+D3DX_PI`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1706) **call_expression** `D3DXMatrixRotationYawPitchRoll( &mCameraRot, m_fCameraYawAngle, m_fCameraPitchAngle, 0 )`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1710) **call_expression** `D3DXVECTOR3(0,1,0)`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1710) **init_declarator** `vLocalUp = D3DXVECTOR3(0,1,0)`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1711) **call_expression** `D3DXVECTOR3(0,0,1)`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1711) **init_declarator** `vLocalAhead = D3DXVECTOR3(0,0,1)`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1712) **call_expression** `D3DXVec3TransformCoord( &vWorldUp, &vLocalUp, &mCameraRot )`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1713) **call_expression** `D3DXVec3TransformCoord( &vWorldAhead, &vLocalAhead, &mCameraRot )`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1717) **if_statement** `if( !m_bEnableYAxisMovement )`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1717) **unary_expression** `!m_bEnableYAxisMovement`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1721) **call_expression** `D3DXMatrixRotationYawPitchRoll( &mCameraRot, m_fCameraYawAngle, 0.0f, 0.0f )`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1723) **call_expression** `D3DXVec3TransformCoord( &vPosDeltaWorld, &vPosDelta, &mCameraRot )`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1726) **assignment_expression** `m_vEye += vPosDeltaWorld`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1727) **if_statement** `if( m_bClipToBoundary )`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1728) **call_expression** `ConstrainToBoundary( &m_vEye )`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1731) **assignment_expression** `m_vLookAt = m_vEye + vWorldAhead`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1731) **binary_expression** `m_vEye + vWorldAhead`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1734) **call_expression** `D3DXMatrixLookAtLH( &m_mView, &m_vEye, &m_vLookAt, &vWorldUp )`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1736) **call_expression** `D3DXMatrixInverse( &m_mCameraWorld, NULL, &m_mView )`


### CFirstPersonCamera::SetRotateButtons — [L1743–1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1743-L1748)

`void CFirstPersonCamera::SetRotateButtons( bool bLeft, bool bMiddle, bool bRight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1745) **conditional_expression** `bLeft ? MOUSE_LEFT_BUTTON : 0`
- [L1745–1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1745-L1746) **binary_expression** `( bLeft ? MOUSE_LEFT_BUTTON : 0 ) \| ( bMiddle ? MOUSE_MIDDLE_BUTTON : 0 )`
- [L1745–1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1745-L1747) **assignment_expression** `m_nActiveButtonMask = ( bLeft ? MOUSE_LEFT_BUTTON : 0 ) \| ( bMiddle ? MOUSE_MIDDLE_BUTTON : 0 ) \| ( bRight ? MOUSE_RIGHT_BUTTON : 0 )`
- [L1745–1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1745-L1747) **binary_expression** `( bLeft ? MOUSE_LEFT_BUTTON : 0 ) \| ( bMiddle ? MOUSE_MIDDLE_BUTTON : 0 ) \| ( bRight ? MOUSE_RIGHT_BUTTON : 0 )`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1746) **conditional_expression** `bMiddle ? MOUSE_MIDDLE_BUTTON : 0`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1747) **conditional_expression** `bRight ? MOUSE_RIGHT_BUTTON : 0`


### CModelViewerCamera::CModelViewerCamera — [L1754–1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1754-L1773)

`CModelViewerCamera::CModelViewerCamera()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1756) **call_expression** `D3DXMatrixIdentity( &m_mWorld )`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1757) **call_expression** `D3DXMatrixIdentity( &m_mModelRot )`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1758) **call_expression** `D3DXMatrixIdentity( &m_mModelLastRot )`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1759) **call_expression** `D3DXMatrixIdentity( &m_mCameraRotLast )`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1760) **assignment_expression** `m_vModelCenter = D3DXVECTOR3(0,0,0)`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1760) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1761) **assignment_expression** `m_fRadius = 5.0f`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1762) **assignment_expression** `m_fDefaultRadius = 5.0f`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1763) **assignment_expression** `m_fMinRadius = 1.0f`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1764) **assignment_expression** `m_fMaxRadius = FLT_MAX`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1765) **assignment_expression** `m_bLimitPitch = false`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1766) **assignment_expression** `m_bEnablePositionMovement = false`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1767) **assignment_expression** `m_bAttachCameraToModel = false`
- [L1769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1769) **assignment_expression** `m_nRotateModelButtonMask = MOUSE_LEFT_BUTTON`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1770) **assignment_expression** `m_nZoomButtonMask = MOUSE_WHEEL`
- [L1771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1771) **assignment_expression** `m_nRotateCameraButtonMask = MOUSE_RIGHT_BUTTON`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1772) **assignment_expression** `m_bDragSinceLastUpdate = true`


### CModelViewerCamera::FrameMove — [L1782–1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1782-L1881)

`VOID CModelViewerCamera::FrameMove( FLOAT fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1784) **call_expression** `IsKeyDown(m_aKeys[CAM_RESET])`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1784) **if_statement** `if( IsKeyDown(m_aKeys[CAM_RESET]) )`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1785) **call_expression** `Reset()`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1789) **if_statement** `if( !m_bDragSinceLastUpdate )`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1789) **unary_expression** `!m_bDragSinceLastUpdate`
- [L1790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1790) **return_statement** `return;`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1791) **assignment_expression** `m_bDragSinceLastUpdate = false`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1795) **binary_expression** `m_nCurrentButtonMask != 0`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1795) **if_statement** `if( m_nCurrentButtonMask != 0 )`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1796) **call_expression** `UpdateMouseDelta( fElapsedTime )`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1799) **call_expression** `UpdateVelocity( fElapsedTime )`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1802) **binary_expression** `m_vVelocity * fElapsedTime`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1802) **init_declarator** `vPosDelta = m_vVelocity * fElapsedTime`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1805) **binary_expression** `m_nMouseWheelDelta && m_nZoomButtonMask == MOUSE_WHEEL`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1805) **binary_expression** `m_nZoomButtonMask == MOUSE_WHEEL`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1805) **if_statement** `if( m_nMouseWheelDelta && m_nZoomButtonMask == MOUSE_WHEEL )`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1806) **assignment_expression** `m_fRadius -= m_nMouseWheelDelta * m_fRadius * 0.1f`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1806) **binary_expression** `m_nMouseWheelDelta * m_fRadius`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1806) **binary_expression** `m_nMouseWheelDelta * m_fRadius * 0.1f`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1807) **assignment_expression** `m_fRadius = __min( m_fMaxRadius, m_fRadius )`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1807) **call_expression** `__min( m_fMaxRadius, m_fRadius )`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1808) **assignment_expression** `m_fRadius = __max( m_fMinRadius, m_fRadius )`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1808) **call_expression** `__max( m_fMinRadius, m_fRadius )`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1809) **assignment_expression** `m_nMouseWheelDelta = 0`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1813) **call_expression** `D3DXMatrixInverse( &mCameraRot, NULL, m_ViewArcBall.GetRotationMatrix() )`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1813) **call_expression** `m_ViewArcBall.GetRotationMatrix()`
- [L1817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1817) **call_expression** `D3DXVECTOR3(0,1,0)`
- [L1817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1817) **init_declarator** `vLocalUp = D3DXVECTOR3(0,1,0)`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1818) **call_expression** `D3DXVECTOR3(0,0,1)`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1818) **init_declarator** `vLocalAhead = D3DXVECTOR3(0,0,1)`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1819) **call_expression** `D3DXVec3TransformCoord( &vWorldUp, &vLocalUp, &mCameraRot )`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1820) **call_expression** `D3DXVec3TransformCoord( &vWorldAhead, &vLocalAhead, &mCameraRot )`
- [L1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1824) **call_expression** `D3DXVec3TransformCoord( &vPosDeltaWorld, &vPosDelta, &mCameraRot )`
- [L1827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1827) **assignment_expression** `m_vLookAt += vPosDeltaWorld`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1828) **if_statement** `if( m_bClipToBoundary )`
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1829) **call_expression** `ConstrainToBoundary( &m_vLookAt )`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1832) **assignment_expression** `m_vEye = m_vLookAt - vWorldAhead * m_fRadius`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1832) **binary_expression** `m_vLookAt - vWorldAhead * m_fRadius`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1832) **binary_expression** `vWorldAhead * m_fRadius`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1835) **call_expression** `D3DXMatrixLookAtLH( &m_mView, &m_vEye, &m_vLookAt, &vWorldUp )`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1838) **call_expression** `D3DXMatrixInverse( &mInvView, NULL, &m_mView )`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1839) **assignment_expression** `mInvView._41 = mInvView._42 = mInvView._43 = 0`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1839) **assignment_expression** `mInvView._42 = mInvView._43 = 0`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1839) **assignment_expression** `mInvView._43 = 0`
- [L1842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1842) **call_expression** `D3DXMatrixInverse(&mModelLastRotInv, NULL, &m_mModelLastRot)`
- [L1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1847) **assignment_expression** `mModelRot = *m_WorldArcBall.GetRotationMatrix()`
- [L1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1847) **call_expression** `m_WorldArcBall.GetRotationMatrix()`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1848) **assignment_expression** `m_mModelRot *= m_mView * mModelLastRotInv * mModelRot * mInvView`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1848) **binary_expression** `m_mView * mModelLastRotInv`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1848) **binary_expression** `m_mView * mModelLastRotInv * mModelRot`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1848) **binary_expression** `m_mView * mModelLastRotInv * mModelRot * mInvView`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1850) **binary_expression** `m_ViewArcBall.IsBeingDragged() && m_bAttachCameraToModel`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1850) **binary_expression** `m_ViewArcBall.IsBeingDragged() && m_bAttachCameraToModel && !IsKeyDown(m_aKeys[CAM_CONTROLDOWN])`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1850) **call_expression** `IsKeyDown(m_aKeys[CAM_CONTROLDOWN])`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1850) **call_expression** `m_ViewArcBall.IsBeingDragged()`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1850) **if_statement** `if( m_ViewArcBall.IsBeingDragged() && m_bAttachCameraToModel && !IsKeyDown(m_aKeys[CAM_CONTROLDOWN]) )`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1850) **unary_expression** `!IsKeyDown(m_aKeys[CAM_CONTROLDOWN])`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1854) **call_expression** `D3DXMatrixInverse(&mCameraLastRotInv, NULL, &m_mCameraRotLast)`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1855) **binary_expression** `mCameraLastRotInv * mCameraRot`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1855) **init_declarator** `mCameraRotDelta = mCameraLastRotInv * mCameraRot`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1856) **assignment_expression** `m_mModelRot *= mCameraRotDelta`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1858) **assignment_expression** `m_mCameraRotLast = mCameraRot`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1860) **assignment_expression** `m_mModelLastRot = mModelRot`
- [L1864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1864) **cast_expression** `(D3DXVECTOR3*) &m_mModelRot._11`
- [L1864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1864) **init_declarator** `* pXBasis = (D3DXVECTOR3*) &m_mModelRot._11`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1865) **cast_expression** `(D3DXVECTOR3*) &m_mModelRot._21`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1865) **init_declarator** `* pYBasis = (D3DXVECTOR3*) &m_mModelRot._21`
- [L1866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1866) **cast_expression** `(D3DXVECTOR3*) &m_mModelRot._31`
- [L1866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1866) **init_declarator** `* pZBasis = (D3DXVECTOR3*) &m_mModelRot._31`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1867) **call_expression** `D3DXVec3Normalize( pXBasis, pXBasis )`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1868) **call_expression** `D3DXVec3Cross( pYBasis, pZBasis, pXBasis )`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1869) **call_expression** `D3DXVec3Normalize( pYBasis, pYBasis )`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1870) **call_expression** `D3DXVec3Cross( pZBasis, pXBasis, pYBasis )`
- [L1873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1873) **assignment_expression** `m_mModelRot._41 = m_vLookAt.x`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1874) **assignment_expression** `m_mModelRot._42 = m_vLookAt.y`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1875) **assignment_expression** `m_mModelRot._43 = m_vLookAt.z`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1879) **call_expression** `D3DXMatrixTranslation( &mTrans, -m_vModelCenter.x, -m_vModelCenter.y, -m_vModelCenter.z )`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1879) **unary_expression** `-m_vModelCenter.x`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1879) **unary_expression** `-m_vModelCenter.y`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1879) **unary_expression** `-m_vModelCenter.z`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1880) **assignment_expression** `m_mWorld = mTrans * m_mModelRot`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1880) **binary_expression** `mTrans * m_mModelRot`


### CModelViewerCamera::SetDragRect — [L1884–1891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1884-L1891)

`void CModelViewerCamera::SetDragRect( RECT &rc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1886) **call_expression** `CBaseCamera::SetDragRect( rc )`
- [L1888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1888) **call_expression** `m_WorldArcBall.SetOffset( rc.left, rc.top )`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1889) **call_expression** `m_ViewArcBall.SetOffset( rc.left, rc.top )`
- [L1890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1890) **binary_expression** `rc.bottom - rc.top`
- [L1890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1890) **binary_expression** `rc.right - rc.left`
- [L1890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1890) **call_expression** `SetWindow( rc.right - rc.left, rc.bottom - rc.top )`


### CModelViewerCamera::Reset — [L1897–1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1897-L1909)

`VOID CModelViewerCamera::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1899) **call_expression** `CBaseCamera::Reset()`
- [L1901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1901) **call_expression** `D3DXMatrixIdentity( &m_mWorld )`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1902) **call_expression** `D3DXMatrixIdentity( &m_mModelRot )`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1903) **call_expression** `D3DXMatrixIdentity( &m_mModelLastRot )`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1904) **call_expression** `D3DXMatrixIdentity( &m_mCameraRotLast )`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1906) **assignment_expression** `m_fRadius = m_fDefaultRadius`
- [L1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1907) **call_expression** `m_WorldArcBall.Reset()`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1908) **call_expression** `m_ViewArcBall.Reset()`


### CModelViewerCamera::SetViewParams — [L1915–1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1915-L1934)

`void CModelViewerCamera::SetViewParams( D3DXVECTOR3* pvEyePt, D3DXVECTOR3* pvLookatPt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1917) **call_expression** `CBaseCamera::SetViewParams( pvEyePt, pvLookatPt )`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1922) **init_declarator** `vUp(0,1,0)`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1923) **call_expression** `D3DXMatrixLookAtLH( &mRotation, pvEyePt, pvLookatPt, &vUp )`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1924) **call_expression** `D3DXQuaternionRotationMatrix( &quat, &mRotation )`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1925) **call_expression** `m_ViewArcBall.SetQuatNow( quat )`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1929) **call_expression** `D3DXVec3Subtract( &vEyeToPoint, pvLookatPt, pvEyePt )`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1930) **call_expression** `D3DXVec3Length( &vEyeToPoint )`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1930) **call_expression** `SetRadius( D3DXVec3Length( &vEyeToPoint ) )`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1933) **assignment_expression** `m_bDragSinceLastUpdate = true`


### CModelViewerCamera::HandleMessages — [L1941–2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1941-L2001)

`LRESULT CModelViewerCamera::HandleMessages( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1943) **call_expression** `CBaseCamera::HandleMessages( hWnd, uMsg, wParam, lParam )`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945) **binary_expression** `(uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945) **binary_expression** `m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945) **binary_expression** `uMsg == WM_LBUTTONDBLCLK`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945) **binary_expression** `uMsg == WM_LBUTTONDOWN`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945) **if_statement** `if( ( (uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON) \|\| ( (uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON) \|\| ( (uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON) )`
- [L1945–1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945-L1946) **binary_expression** `( (uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON) \|\| ( (uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON)`
- [L1945–1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1945-L1947) **binary_expression** `( (uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON) \|\| ( (uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON) \|\| ( (uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON)`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1946) **binary_expression** `(uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1946) **binary_expression** `m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1946) **binary_expression** `uMsg == WM_MBUTTONDBLCLK`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1946) **binary_expression** `uMsg == WM_MBUTTONDOWN`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1946) **binary_expression** `uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1947) **binary_expression** `(uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1947) **binary_expression** `m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1947) **binary_expression** `uMsg == WM_RBUTTONDBLCLK`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1947) **binary_expression** `uMsg == WM_RBUTTONDOWN`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1947) **binary_expression** `uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1949) **call_expression** `LOWORD(lParam)`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1949) **cast_expression** `(short)LOWORD(lParam)`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1949) **init_declarator** `iMouseX = (short)LOWORD(lParam)`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1950) **call_expression** `HIWORD(lParam)`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1950) **cast_expression** `(short)HIWORD(lParam)`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1950) **init_declarator** `iMouseY = (short)HIWORD(lParam)`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1951) **call_expression** `m_WorldArcBall.OnBegin( iMouseX, iMouseY )`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954) **binary_expression** `(uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954) **binary_expression** `m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954) **binary_expression** `uMsg == WM_LBUTTONDBLCLK`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954) **binary_expression** `uMsg == WM_LBUTTONDOWN`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954) **if_statement** `if( ( (uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON) \|\| ( (uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON) \|\| ( (uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON) )`
- [L1954–1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954-L1955) **binary_expression** `( (uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON) \|\| ( (uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON)`
- [L1954–1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1954-L1956) **binary_expression** `( (uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON) \|\| ( (uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON) \|\| ( (uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON)`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1955) **binary_expression** `(uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1955) **binary_expression** `m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1955) **binary_expression** `uMsg == WM_MBUTTONDBLCLK`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1955) **binary_expression** `uMsg == WM_MBUTTONDOWN`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1955) **binary_expression** `uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1956) **binary_expression** `(uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1956) **binary_expression** `m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1956) **binary_expression** `uMsg == WM_RBUTTONDBLCLK`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1956) **binary_expression** `uMsg == WM_RBUTTONDOWN`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1956) **binary_expression** `uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1958) **call_expression** `LOWORD(lParam)`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1958) **cast_expression** `(short)LOWORD(lParam)`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1958) **init_declarator** `iMouseX = (short)LOWORD(lParam)`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1959) **call_expression** `HIWORD(lParam)`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1959) **cast_expression** `(short)HIWORD(lParam)`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1959) **init_declarator** `iMouseY = (short)HIWORD(lParam)`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1960) **call_expression** `m_ViewArcBall.OnBegin( iMouseX, iMouseY )`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1963) **binary_expression** `uMsg == WM_MOUSEMOVE`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1963) **if_statement** `if( uMsg == WM_MOUSEMOVE )`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1965) **call_expression** `LOWORD(lParam)`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1965) **cast_expression** `(short)LOWORD(lParam)`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1965) **init_declarator** `iMouseX = (short)LOWORD(lParam)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1966) **call_expression** `HIWORD(lParam)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1966) **cast_expression** `(short)HIWORD(lParam)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1966) **init_declarator** `iMouseY = (short)HIWORD(lParam)`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1967) **call_expression** `m_WorldArcBall.OnMove( iMouseX, iMouseY )`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1968) **call_expression** `m_ViewArcBall.OnMove( iMouseX, iMouseY )`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1971) **binary_expression** `m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1971) **binary_expression** `uMsg == WM_LBUTTONUP`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1971) **binary_expression** `uMsg == WM_LBUTTONUP && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1971) **if_statement** `if( (uMsg == WM_LBUTTONUP && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON) \|\| (uMsg == WM_MBUTTONUP && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON) \|\| (uMsg == WM_RBUTTONUP && m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON) )`
- [L1971–1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1971-L1972) **binary_expression** `(uMsg == WM_LBUTTONUP && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON) \|\| (uMsg == WM_MBUTTONUP && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON)`
- [L1971–1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1971-L1973) **binary_expression** `(uMsg == WM_LBUTTONUP && m_nRotateModelButtonMask & MOUSE_LEFT_BUTTON) \|\| (uMsg == WM_MBUTTONUP && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON) \|\| (uMsg == WM_RBUTTONUP && m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON)`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1972) **binary_expression** `m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1972) **binary_expression** `uMsg == WM_MBUTTONUP`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1972) **binary_expression** `uMsg == WM_MBUTTONUP && m_nRotateModelButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1973) **binary_expression** `m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1973) **binary_expression** `uMsg == WM_RBUTTONUP`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1973) **binary_expression** `uMsg == WM_RBUTTONUP && m_nRotateModelButtonMask & MOUSE_RIGHT_BUTTON`
- [L1975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1975) **call_expression** `m_WorldArcBall.OnEnd()`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1978) **binary_expression** `m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1978) **binary_expression** `uMsg == WM_LBUTTONUP`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1978) **binary_expression** `uMsg == WM_LBUTTONUP && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1978) **if_statement** `if( (uMsg == WM_LBUTTONUP && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON) \|\| (uMsg == WM_MBUTTONUP && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON) \|\| (uMsg == WM_RBUTTONUP && m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON) )`
- [L1978–1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1978-L1979) **binary_expression** `(uMsg == WM_LBUTTONUP && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON) \|\| (uMsg == WM_MBUTTONUP && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON)`
- [L1978–1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1978-L1980) **binary_expression** `(uMsg == WM_LBUTTONUP && m_nRotateCameraButtonMask & MOUSE_LEFT_BUTTON) \|\| (uMsg == WM_MBUTTONUP && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON) \|\| (uMsg == WM_RBUTTONUP && m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON)`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1979) **binary_expression** `m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1979) **binary_expression** `uMsg == WM_MBUTTONUP`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1979) **binary_expression** `uMsg == WM_MBUTTONUP && m_nRotateCameraButtonMask & MOUSE_MIDDLE_BUTTON`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1980) **binary_expression** `m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1980) **binary_expression** `uMsg == WM_RBUTTONUP`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1980) **binary_expression** `uMsg == WM_RBUTTONUP && m_nRotateCameraButtonMask & MOUSE_RIGHT_BUTTON`
- [L1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1982) **call_expression** `m_ViewArcBall.OnEnd()`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985) **binary_expression** `uMsg == WM_LBUTTONDOWN`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985) **if_statement** `if( uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK \|\| uMsg == WM_LBUTTONUP \|\| uMsg == WM_MBUTTONUP \|\| uMsg == WM_RBUTTONUP \|\| uMsg == WM_MOUSEWHEEL \|\| uMsg == WM_MOUSEMOVE )`
- [L1985–1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1986) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK`
- [L1985–1987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1987) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN`
- [L1985–1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1988) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK`
- [L1985–1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1989) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN`
- [L1985–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1990) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK`
- [L1985–1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1991) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK \|\| uMsg == WM_LBUTTONUP`
- [L1985–1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1992) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK \|\| uMsg == WM_LBUTTONUP \|\| uMsg == WM_MBUTTONUP`
- [L1985–1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1993) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK \|\| uMsg == WM_LBUTTONUP \|\| uMsg == WM_MBUTTONUP \|\| uMsg == WM_RBUTTONUP`
- [L1985–1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1994) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK \|\| uMsg == WM_LBUTTONUP \|\| uMsg == WM_MBUTTONUP \|\| uMsg == WM_RBUTTONUP \|\| uMsg == WM_MOUSEWHEEL`
- [L1985–1995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1985-L1995) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK \|\| uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK \|\| uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK \|\| uMsg == WM_LBUTTONUP \|\| uMsg == WM_MBUTTONUP \|\| uMsg == WM_RBUTTONUP \|\| uMsg == WM_MOUSEWHEEL \|\| uMsg == WM_MOUSEMOVE`
- [L1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1986) **binary_expression** `uMsg == WM_LBUTTONDBLCLK`
- [L1987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1987) **binary_expression** `uMsg == WM_MBUTTONDOWN`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1988) **binary_expression** `uMsg == WM_MBUTTONDBLCLK`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1989) **binary_expression** `uMsg == WM_RBUTTONDOWN`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1990) **binary_expression** `uMsg == WM_RBUTTONDBLCLK`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1991) **binary_expression** `uMsg == WM_LBUTTONUP`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1992) **binary_expression** `uMsg == WM_MBUTTONUP`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1993) **binary_expression** `uMsg == WM_RBUTTONUP`
- [L1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1994) **binary_expression** `uMsg == WM_MOUSEWHEEL`
- [L1995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1995) **binary_expression** `uMsg == WM_MOUSEMOVE`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1997) **assignment_expression** `m_bDragSinceLastUpdate = true`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2000) **return_statement** `return FALSE;`


### DXUTGetCubeMapViewMatrix — [L2009–2047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2009-L2047)

`D3DXMATRIX DXUTGetCubeMapViewMatrix( DWORD dwFace )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2011) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L2011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2011) **init_declarator** `vEyePt = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2015) **switch_statement** `switch( dwFace )`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2017) **case_statement** `case D3DCUBEMAP_FACE_POSITIVE_X`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2018) **assignment_expression** `vLookDir = D3DXVECTOR3( 1.0f, 0.0f, 0.0f )`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2018) **call_expression** `D3DXVECTOR3( 1.0f, 0.0f, 0.0f )`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2019) **assignment_expression** `vUpDir = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2019) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2020) **break_statement** `break;`
- [L2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2021) **case_statement** `case D3DCUBEMAP_FACE_NEGATIVE_X`
- [L2022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2022) **assignment_expression** `vLookDir = D3DXVECTOR3(-1.0f, 0.0f, 0.0f )`
- [L2022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2022) **call_expression** `D3DXVECTOR3(-1.0f, 0.0f, 0.0f )`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2023) **assignment_expression** `vUpDir = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2023) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2024) **break_statement** `break;`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2025) **case_statement** `case D3DCUBEMAP_FACE_POSITIVE_Y`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2026) **assignment_expression** `vLookDir = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2026) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2027) **assignment_expression** `vUpDir = D3DXVECTOR3( 0.0f, 0.0f,-1.0f )`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2027) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f,-1.0f )`
- [L2028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2028) **break_statement** `break;`
- [L2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2029) **case_statement** `case D3DCUBEMAP_FACE_NEGATIVE_Y`
- [L2030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2030) **assignment_expression** `vLookDir = D3DXVECTOR3( 0.0f,-1.0f, 0.0f )`
- [L2030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2030) **call_expression** `D3DXVECTOR3( 0.0f,-1.0f, 0.0f )`
- [L2031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2031) **assignment_expression** `vUpDir = D3DXVECTOR3( 0.0f, 0.0f, 1.0f )`
- [L2031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2031) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 1.0f )`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2032) **break_statement** `break;`
- [L2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2033) **case_statement** `case D3DCUBEMAP_FACE_POSITIVE_Z`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2034) **assignment_expression** `vLookDir = D3DXVECTOR3( 0.0f, 0.0f, 1.0f )`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2034) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 1.0f )`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2035) **assignment_expression** `vUpDir = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2035) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2036) **break_statement** `break;`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2037) **case_statement** `case D3DCUBEMAP_FACE_NEGATIVE_Z`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2038) **assignment_expression** `vLookDir = D3DXVECTOR3( 0.0f, 0.0f,-1.0f )`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2038) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f,-1.0f )`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2039) **assignment_expression** `vUpDir = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2039) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2040) **break_statement** `break;`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2045) **call_expression** `D3DXMatrixLookAtLH( &mView, &vEyePt, &vLookDir, &vUpDir )`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2046) **return_statement** `return mView;`


### DXUTD3DFormatToString — [L2053–2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2053-L2120)

`LPCWSTR DXUTD3DFormatToString( D3DFORMAT format, bool bWithPrefix )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2055) **init_declarator** `* pstr = NULL`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2056) **switch_statement** `switch( format )`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2058) **assignment_expression** `pstr = L"<string>"`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2058) **break_statement** `break;`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2058) **case_statement** `case D3DFMT_UNKNOWN`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2059) **assignment_expression** `pstr = L"<string>"`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2059) **break_statement** `break;`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2059) **case_statement** `case D3DFMT_R8G8B8`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2060) **assignment_expression** `pstr = L"<string>"`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2060) **break_statement** `break;`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2060) **case_statement** `case D3DFMT_A8R8G8B8`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2061) **assignment_expression** `pstr = L"<string>"`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2061) **break_statement** `break;`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2061) **case_statement** `case D3DFMT_X8R8G8B8`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2062) **assignment_expression** `pstr = L"<string>"`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2062) **break_statement** `break;`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2062) **case_statement** `case D3DFMT_R5G6B5`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2063) **assignment_expression** `pstr = L"<string>"`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2063) **break_statement** `break;`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2063) **case_statement** `case D3DFMT_X1R5G5B5`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2064) **assignment_expression** `pstr = L"<string>"`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2064) **break_statement** `break;`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2064) **case_statement** `case D3DFMT_A1R5G5B5`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2065) **assignment_expression** `pstr = L"<string>"`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2065) **break_statement** `break;`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2065) **case_statement** `case D3DFMT_A4R4G4B4`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2066) **assignment_expression** `pstr = L"<string>"`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2066) **break_statement** `break;`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2066) **case_statement** `case D3DFMT_R3G3B2`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2067) **assignment_expression** `pstr = L"<string>"`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2067) **break_statement** `break;`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2067) **case_statement** `case D3DFMT_A8`
- [L2068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2068) **assignment_expression** `pstr = L"<string>"`
- [L2068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2068) **break_statement** `break;`
- [L2068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2068) **case_statement** `case D3DFMT_A8R3G3B2`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2069) **assignment_expression** `pstr = L"<string>"`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2069) **break_statement** `break;`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2069) **case_statement** `case D3DFMT_X4R4G4B4`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2070) **assignment_expression** `pstr = L"<string>"`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2070) **break_statement** `break;`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2070) **case_statement** `case D3DFMT_A2B10G10R10`
- [L2071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2071) **assignment_expression** `pstr = L"<string>"`
- [L2071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2071) **break_statement** `break;`
- [L2071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2071) **case_statement** `case D3DFMT_A8B8G8R8`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2072) **assignment_expression** `pstr = L"<string>"`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2072) **break_statement** `break;`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2072) **case_statement** `case D3DFMT_X8B8G8R8`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2073) **assignment_expression** `pstr = L"<string>"`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2073) **break_statement** `break;`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2073) **case_statement** `case D3DFMT_G16R16`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2074) **assignment_expression** `pstr = L"<string>"`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2074) **break_statement** `break;`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2074) **case_statement** `case D3DFMT_A2R10G10B10`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2075) **assignment_expression** `pstr = L"<string>"`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2075) **break_statement** `break;`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2075) **case_statement** `case D3DFMT_A16B16G16R16`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2076) **assignment_expression** `pstr = L"<string>"`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2076) **break_statement** `break;`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2076) **case_statement** `case D3DFMT_A8P8`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2077) **assignment_expression** `pstr = L"<string>"`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2077) **break_statement** `break;`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2077) **case_statement** `case D3DFMT_P8`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2078) **assignment_expression** `pstr = L"<string>"`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2078) **break_statement** `break;`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2078) **case_statement** `case D3DFMT_L8`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2079) **assignment_expression** `pstr = L"<string>"`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2079) **break_statement** `break;`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2079) **case_statement** `case D3DFMT_A8L8`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2080) **assignment_expression** `pstr = L"<string>"`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2080) **break_statement** `break;`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2080) **case_statement** `case D3DFMT_A4L4`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2081) **assignment_expression** `pstr = L"<string>"`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2081) **break_statement** `break;`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2081) **case_statement** `case D3DFMT_V8U8`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2082) **assignment_expression** `pstr = L"<string>"`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2082) **break_statement** `break;`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2082) **case_statement** `case D3DFMT_L6V5U5`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2083) **assignment_expression** `pstr = L"<string>"`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2083) **break_statement** `break;`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2083) **case_statement** `case D3DFMT_X8L8V8U8`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2084) **assignment_expression** `pstr = L"<string>"`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2084) **break_statement** `break;`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2084) **case_statement** `case D3DFMT_Q8W8V8U8`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2085) **assignment_expression** `pstr = L"<string>"`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2085) **break_statement** `break;`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2085) **case_statement** `case D3DFMT_V16U16`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2086) **assignment_expression** `pstr = L"<string>"`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2086) **break_statement** `break;`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2086) **case_statement** `case D3DFMT_A2W10V10U10`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2087) **assignment_expression** `pstr = L"<string>"`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2087) **break_statement** `break;`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2087) **case_statement** `case D3DFMT_UYVY`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2088) **assignment_expression** `pstr = L"<string>"`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2088) **break_statement** `break;`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2088) **case_statement** `case D3DFMT_YUY2`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2089) **assignment_expression** `pstr = L"<string>"`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2089) **break_statement** `break;`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2089) **case_statement** `case D3DFMT_DXT1`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2090) **assignment_expression** `pstr = L"<string>"`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2090) **break_statement** `break;`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2090) **case_statement** `case D3DFMT_DXT2`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2091) **assignment_expression** `pstr = L"<string>"`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2091) **break_statement** `break;`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2091) **case_statement** `case D3DFMT_DXT3`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2092) **assignment_expression** `pstr = L"<string>"`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2092) **break_statement** `break;`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2092) **case_statement** `case D3DFMT_DXT4`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2093) **assignment_expression** `pstr = L"<string>"`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2093) **break_statement** `break;`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2093) **case_statement** `case D3DFMT_DXT5`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2094) **assignment_expression** `pstr = L"<string>"`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2094) **break_statement** `break;`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2094) **case_statement** `case D3DFMT_D16_LOCKABLE`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2095) **assignment_expression** `pstr = L"<string>"`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2095) **break_statement** `break;`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2095) **case_statement** `case D3DFMT_D32`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2096) **assignment_expression** `pstr = L"<string>"`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2096) **break_statement** `break;`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2096) **case_statement** `case D3DFMT_D15S1`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2097) **assignment_expression** `pstr = L"<string>"`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2097) **break_statement** `break;`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2097) **case_statement** `case D3DFMT_D24S8`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2098) **assignment_expression** `pstr = L"<string>"`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2098) **break_statement** `break;`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2098) **case_statement** `case D3DFMT_D24X8`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2099) **assignment_expression** `pstr = L"<string>"`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2099) **break_statement** `break;`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2099) **case_statement** `case D3DFMT_D24X4S4`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2100) **assignment_expression** `pstr = L"<string>"`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2100) **break_statement** `break;`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2100) **case_statement** `case D3DFMT_D16`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2101) **assignment_expression** `pstr = L"<string>"`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2101) **break_statement** `break;`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2101) **case_statement** `case D3DFMT_L16`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2102) **assignment_expression** `pstr = L"<string>"`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2102) **break_statement** `break;`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2102) **case_statement** `case D3DFMT_VERTEXDATA`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2103) **assignment_expression** `pstr = L"<string>"`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2103) **break_statement** `break;`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2103) **case_statement** `case D3DFMT_INDEX16`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2104) **assignment_expression** `pstr = L"<string>"`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2104) **break_statement** `break;`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2104) **case_statement** `case D3DFMT_INDEX32`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2105) **assignment_expression** `pstr = L"<string>"`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2105) **break_statement** `break;`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2105) **case_statement** `case D3DFMT_Q16W16V16U16`
- [L2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2106) **assignment_expression** `pstr = L"<string>"`
- [L2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2106) **break_statement** `break;`
- [L2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2106) **case_statement** `case D3DFMT_MULTI2_ARGB8`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2107) **assignment_expression** `pstr = L"<string>"`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2107) **break_statement** `break;`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2107) **case_statement** `case D3DFMT_R16F`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2108) **assignment_expression** `pstr = L"<string>"`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2108) **break_statement** `break;`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2108) **case_statement** `case D3DFMT_G16R16F`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2109) **assignment_expression** `pstr = L"<string>"`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2109) **break_statement** `break;`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2109) **case_statement** `case D3DFMT_A16B16G16R16F`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2110) **assignment_expression** `pstr = L"<string>"`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2110) **break_statement** `break;`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2110) **case_statement** `case D3DFMT_R32F`
- [L2111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2111) **assignment_expression** `pstr = L"<string>"`
- [L2111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2111) **break_statement** `break;`
- [L2111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2111) **case_statement** `case D3DFMT_G32R32F`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2112) **assignment_expression** `pstr = L"<string>"`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2112) **break_statement** `break;`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2112) **case_statement** `case D3DFMT_A32B32G32R32F`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2113) **assignment_expression** `pstr = L"<string>"`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2113) **break_statement** `break;`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2113) **case_statement** `case D3DFMT_CxV8U8`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2114) **assignment_expression** `pstr = L"<string>"`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2114) **break_statement** `break;`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2114) **case_statement** `default`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2116) **binary_expression** `bWithPrefix \|\| wcsstr( pstr, L"<string>" )== NULL`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2116) **binary_expression** `wcsstr( pstr, L"<string>" )== NULL`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2116) **call_expression** `wcsstr( pstr, L"<string>" )`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2116) **if_statement** `if( bWithPrefix \|\| wcsstr( pstr, L"<string>" )== NULL )`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2117) **return_statement** `return pstr;`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2119) **binary_expression** `pstr + lstrlenW( L"<string>" )`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2119) **call_expression** `lstrlenW( L"<string>" )`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2119) **return_statement** `return pstr + lstrlenW( L"<string>" );`


### DXUTOutputDebugStringW — [L2127–2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2127-L2142)

`VOID DXUTOutputDebugStringW( LPCWSTR strMsg, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2129) **binary_expression** `defined(DEBUG) \| defined(_DEBUG)`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2133) **call_expression** `va_start(args, strMsg)`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2134) **call_expression** `StringCchVPrintfW( strBuffer, 512, strMsg, args )`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2135) **assignment_expression** `strBuffer[511] = L"<string>"`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2136) **call_expression** `va_end(args)`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2138) **call_expression** `OutputDebugStringW( strBuffer )`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2140) **call_expression** `UNREFERENCED_PARAMETER(strMsg)`


### DXUTOutputDebugStringA — [L2148–2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2148-L2163)

`VOID DXUTOutputDebugStringA( LPCSTR strMsg, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2150) **binary_expression** `defined(DEBUG) \| defined(_DEBUG)`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2154) **call_expression** `va_start(args, strMsg)`
- [L2155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2155) **call_expression** `StringCchVPrintfA( strBuffer, 512, strMsg, args )`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2156) **assignment_expression** `strBuffer[511] = "<string>"`
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2157) **call_expression** `va_end(args)`
- [L2159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2159) **call_expression** `OutputDebugStringA( strBuffer )`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2161) **call_expression** `UNREFERENCED_PARAMETER(strMsg)`


### CDXUTLineManager::CDXUTLineManager — [L2167–2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2167-L2171)

`CDXUTLineManager::CDXUTLineManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2169) **assignment_expression** `m_pd3dDevice = NULL`
- [L2170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2170) **assignment_expression** `m_pD3DXLine = NULL`


### CDXUTLineManager::~CDXUTLineManager — [L2175–2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2175-L2178)

`CDXUTLineManager::~CDXUTLineManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2177) **call_expression** `OnDeletedDevice()`


### CDXUTLineManager::OnCreatedDevice — [L2182–2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2182-L2192)

`HRESULT CDXUTLineManager::OnCreatedDevice( IDirect3DDevice9* pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2184) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2187) **assignment_expression** `hr = D3DXCreateLine( m_pd3dDevice, &m_pD3DXLine )`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2187) **call_expression** `D3DXCreateLine( m_pd3dDevice, &m_pD3DXLine )`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2188) **call_expression** `FAILED(hr)`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2188) **if_statement** `if( FAILED(hr) )`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2189) **return_statement** `return hr;`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2191) **return_statement** `return S_OK;`


### CDXUTLineManager::OnResetDevice — [L2196–2202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2196-L2202)

`HRESULT CDXUTLineManager::OnResetDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2198) **if_statement** `if( m_pD3DXLine )`
- [L2199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2199) **call_expression** `m_pD3DXLine->OnResetDevice()`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2201) **return_statement** `return S_OK;`


### CDXUTLineManager::OnRender — [L2206–2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2206-L2258)

`HRESULT CDXUTLineManager::OnRender()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2209) **binary_expression** `NULL == m_pD3DXLine`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2209) **if_statement** `if( NULL == m_pD3DXLine )`
- [L2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2210) **return_statement** `return E_INVALIDARG;`
- [L2212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2212) **init_declarator** `bDrawingHasBegun = false`
- [L2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2213) **init_declarator** `fLastWidth = 0.0f`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2214) **init_declarator** `bLastAntiAlias = false`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2216) **binary_expression** `i<m_LinesList.GetSize()`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2216) **call_expression** `m_LinesList.GetSize()`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2216) **for_statement** `for( int i=0; i<m_LinesList.GetSize(); i++ )`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2216) **init_declarator** `i=0`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2216) **update_expression** `i++`
- [L2218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2218) **call_expression** `m_LinesList.GetAt(i)`
- [L2218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2218) **init_declarator** `* pLineNode = m_LinesList.GetAt(i)`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2219) **if_statement** `if( pLineNode )`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2221) **if_statement** `if( !bDrawingHasBegun \|\| fLastWidth != pLineNode->fWidth \|\| bLastAntiAlias != pLineNode->bAntiAlias )`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2221) **unary_expression** `!bDrawingHasBegun`
- [L2221–2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2221-L2222) **binary_expression** `!bDrawingHasBegun \|\| fLastWidth != pLineNode->fWidth`
- [L2221–2223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2221-L2223) **binary_expression** `!bDrawingHasBegun \|\| fLastWidth != pLineNode->fWidth \|\| bLastAntiAlias != pLineNode->bAntiAlias`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2222) **binary_expression** `fLastWidth != pLineNode->fWidth`
- [L2223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2223) **binary_expression** `bLastAntiAlias != pLineNode->bAntiAlias`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2225) **if_statement** `if( bDrawingHasBegun )`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2227) **assignment_expression** `hr = m_pD3DXLine->End()`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2227) **call_expression** `m_pD3DXLine->End()`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2228) **call_expression** `FAILED(hr)`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2228) **if_statement** `if( FAILED(hr) )`
- [L2229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2229) **return_statement** `return hr;`
- [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2232) **call_expression** `m_pD3DXLine->SetWidth( pLineNode->fWidth )`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2233) **call_expression** `m_pD3DXLine->SetAntialias( pLineNode->bAntiAlias )`
- [L2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2235) **assignment_expression** `fLastWidth = pLineNode->fWidth`
- [L2236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2236) **assignment_expression** `bLastAntiAlias = pLineNode->bAntiAlias`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2238) **assignment_expression** `hr = m_pD3DXLine->Begin()`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2238) **call_expression** `m_pD3DXLine->Begin()`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2239) **call_expression** `FAILED(hr)`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2239) **if_statement** `if( FAILED(hr) )`
- [L2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2240) **return_statement** `return hr;`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2241) **assignment_expression** `bDrawingHasBegun = true`
- [L2244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2244) **assignment_expression** `hr = m_pD3DXLine->Draw( pLineNode->pVertexList, pLineNode->dwVertexListCount, pLineNode->Color )`
- [L2244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2244) **call_expression** `m_pD3DXLine->Draw( pLineNode->pVertexList, pLineNode->dwVertexListCount, pLineNode->Color )`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2245) **call_expression** `FAILED(hr)`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2245) **if_statement** `if( FAILED(hr) )`
- [L2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2246) **return_statement** `return hr;`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2250) **if_statement** `if( bDrawingHasBegun )`
- [L2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2252) **assignment_expression** `hr = m_pD3DXLine->End()`
- [L2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2252) **call_expression** `m_pD3DXLine->End()`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2253) **call_expression** `FAILED(hr)`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2253) **if_statement** `if( FAILED(hr) )`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2254) **return_statement** `return hr;`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2257) **return_statement** `return S_OK;`


### CDXUTLineManager::OnLostDevice — [L2262–2268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2262-L2268)

`HRESULT CDXUTLineManager::OnLostDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2264) **if_statement** `if( m_pD3DXLine )`
- [L2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2265) **call_expression** `m_pD3DXLine->OnLostDevice()`
- [L2267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2267) **return_statement** `return S_OK;`


### CDXUTLineManager::OnDeletedDevice — [L2272–2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2272-L2278)

`HRESULT CDXUTLineManager::OnDeletedDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2274) **call_expression** `RemoveAllLines()`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2275) **call_expression** `SAFE_RELEASE( m_pD3DXLine )`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2277) **return_statement** `return S_OK;`


### CDXUTLineManager::AddLine — [L2282–2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2282-L2315)

`HRESULT CDXUTLineManager::AddLine( int* pnLineID, D3DXVECTOR2* pVertexList, DWORD dwVertexListCount, D3DCOLOR Color, float fWidth, float fScaleRatio, bool bAntiAlias )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2284) **binary_expression** `dwVertexListCount == 0`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2284) **binary_expression** `pVertexList == NULL`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2284) **binary_expression** `pVertexList == NULL \|\| dwVertexListCount == 0`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2284) **if_statement** `if( pVertexList == NULL \|\| dwVertexListCount == 0 )`
- [L2285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2285) **return_statement** `return E_INVALIDARG;`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2287) **init_declarator** `* pLineNode = new LINE_NODE`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2287) **new_expression** `new LINE_NODE`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2288) **binary_expression** `pLineNode == NULL`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2288) **if_statement** `if( pLineNode == NULL )`
- [L2289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2289) **return_statement** `return E_OUTOFMEMORY;`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2290) **call_expression** `ZeroMemory( pLineNode, sizeof(LINE_NODE) )`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2290) **sizeof_expression** `sizeof(LINE_NODE)`
- [L2292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2292) **assignment_expression** `pLineNode->nLineID = m_LinesList.GetSize()`
- [L2292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2292) **call_expression** `m_LinesList.GetSize()`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2293) **assignment_expression** `pLineNode->Color = Color`
- [L2294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2294) **assignment_expression** `pLineNode->fWidth = fWidth`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2295) **assignment_expression** `pLineNode->bAntiAlias = bAntiAlias`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2296) **assignment_expression** `pLineNode->dwVertexListCount = dwVertexListCount`
- [L2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2298) **if_statement** `if( pnLineID )`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2299) **assignment_expression** `*pnLineID = pLineNode->nLineID`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2301) **assignment_expression** `pLineNode->pVertexList = new D3DXVECTOR2[dwVertexListCount]`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2301) **new_expression** `new D3DXVECTOR2[dwVertexListCount]`
- [L2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2302) **binary_expression** `pLineNode->pVertexList == NULL`
- [L2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2302) **if_statement** `if( pLineNode->pVertexList == NULL )`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2304) **delete_expression** `delete pLineNode`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2305) **return_statement** `return E_OUTOFMEMORY;`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2307) **binary_expression** `i<dwVertexListCount`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2307) **for_statement** `for( DWORD i=0; i<dwVertexListCount; i++ )`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2307) **init_declarator** `i=0`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2307) **update_expression** `i++`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2309) **assignment_expression** `pLineNode->pVertexList[i] = pVertexList[i] * fScaleRatio`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2309) **binary_expression** `pVertexList[i] * fScaleRatio`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2312) **call_expression** `m_LinesList.Add( pLineNode )`
- [L2314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2314) **return_statement** `return S_OK;`


### CDXUTLineManager::AddRect — [L2319–2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2319-L2371)

`HRESULT CDXUTLineManager::AddRect( int* pnLineID, RECT rc, D3DCOLOR Color, float fWidth, float fScaleRatio, bool bAntiAlias )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2321) **binary_expression** `fWidth > 2.0f`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2321) **if_statement** `if( fWidth > 2.0f )`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2325) **assignment_expression** `vertexList[0].x = (float)rc.left`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2325) **cast_expression** `(float)rc.left`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2326) **assignment_expression** `vertexList[0].y = (float)rc.top - (fWidth/2.0f)`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2326) **binary_expression** `(float)rc.top - (fWidth/2.0f)`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2326) **binary_expression** `fWidth/2.0f`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2326) **cast_expression** `(float)rc.top`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2328) **assignment_expression** `vertexList[1].x = (float)rc.left`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2328) **cast_expression** `(float)rc.left`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2329) **assignment_expression** `vertexList[1].y = (float)rc.bottom + (fWidth/2.0f)`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2329) **binary_expression** `(float)rc.bottom + (fWidth/2.0f)`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2329) **binary_expression** `fWidth/2.0f`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2329) **cast_expression** `(float)rc.bottom`
- [L2331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2331) **assignment_expression** `vertexList[2].x = (float)rc.left`
- [L2331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2331) **cast_expression** `(float)rc.left`
- [L2332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2332) **assignment_expression** `vertexList[2].y = (float)rc.bottom - 0.5f`
- [L2332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2332) **binary_expression** `(float)rc.bottom - 0.5f`
- [L2332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2332) **cast_expression** `(float)rc.bottom`
- [L2334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2334) **assignment_expression** `vertexList[3].x = (float)rc.right`
- [L2334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2334) **cast_expression** `(float)rc.right`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2335) **assignment_expression** `vertexList[3].y = (float)rc.bottom - 0.5f`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2335) **binary_expression** `(float)rc.bottom - 0.5f`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2335) **cast_expression** `(float)rc.bottom`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2337) **assignment_expression** `vertexList[4].x = (float)rc.right`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2337) **cast_expression** `(float)rc.right`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2338) **assignment_expression** `vertexList[4].y = (float)rc.bottom + (fWidth/2.0f)`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2338) **binary_expression** `(float)rc.bottom + (fWidth/2.0f)`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2338) **binary_expression** `fWidth/2.0f`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2338) **cast_expression** `(float)rc.bottom`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2340) **assignment_expression** `vertexList[5].x = (float)rc.right`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2340) **cast_expression** `(float)rc.right`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2341) **assignment_expression** `vertexList[5].y = (float)rc.top - (fWidth/2.0f)`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2341) **binary_expression** `(float)rc.top - (fWidth/2.0f)`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2341) **binary_expression** `fWidth/2.0f`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2341) **cast_expression** `(float)rc.top`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2343) **assignment_expression** `vertexList[6].x = (float)rc.right`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2343) **cast_expression** `(float)rc.right`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2344) **assignment_expression** `vertexList[6].y = (float)rc.top`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2344) **cast_expression** `(float)rc.top`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2346) **assignment_expression** `vertexList[7].x = (float)rc.left`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2346) **cast_expression** `(float)rc.left`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2347) **assignment_expression** `vertexList[7].y = (float)rc.top`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2347) **cast_expression** `(float)rc.top`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2349) **call_expression** `AddLine( pnLineID, vertexList, 8, Color, fWidth, fScaleRatio, bAntiAlias )`
- [L2349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2349) **return_statement** `return AddLine( pnLineID, vertexList, 8, Color, fWidth, fScaleRatio, bAntiAlias );`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2354) **assignment_expression** `vertexList[0].x = (float)rc.left`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2354) **cast_expression** `(float)rc.left`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2355) **assignment_expression** `vertexList[0].y = (float)rc.top`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2355) **cast_expression** `(float)rc.top`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2357) **assignment_expression** `vertexList[1].x = (float)rc.left`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2357) **cast_expression** `(float)rc.left`
- [L2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2358) **assignment_expression** `vertexList[1].y = (float)rc.bottom`
- [L2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2358) **cast_expression** `(float)rc.bottom`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2360) **assignment_expression** `vertexList[2].x = (float)rc.right`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2360) **cast_expression** `(float)rc.right`
- [L2361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2361) **assignment_expression** `vertexList[2].y = (float)rc.bottom`
- [L2361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2361) **cast_expression** `(float)rc.bottom`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2363) **assignment_expression** `vertexList[3].x = (float)rc.right`
- [L2363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2363) **cast_expression** `(float)rc.right`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2364) **assignment_expression** `vertexList[3].y = (float)rc.top`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2364) **cast_expression** `(float)rc.top`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2366) **assignment_expression** `vertexList[4].x = (float)rc.left`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2366) **cast_expression** `(float)rc.left`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2367) **assignment_expression** `vertexList[4].y = (float)rc.top`
- [L2367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2367) **cast_expression** `(float)rc.top`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2369) **call_expression** `AddLine( pnLineID, vertexList, 5, Color, fWidth, fScaleRatio, bAntiAlias )`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2369) **return_statement** `return AddLine( pnLineID, vertexList, 5, Color, fWidth, fScaleRatio, bAntiAlias );`


### CDXUTLineManager::RemoveLine — [L2376–2390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2376-L2390)

`HRESULT CDXUTLineManager::RemoveLine( int nLineID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2378) **binary_expression** `i<m_LinesList.GetSize()`
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2378) **call_expression** `m_LinesList.GetSize()`
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2378) **for_statement** `for( int i=0; i<m_LinesList.GetSize(); i++ )`
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2378) **init_declarator** `i=0`
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2378) **update_expression** `i++`
- [L2380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2380) **call_expression** `m_LinesList.GetAt(i)`
- [L2380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2380) **init_declarator** `* pLineNode = m_LinesList.GetAt(i)`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2381) **binary_expression** `pLineNode && pLineNode->nLineID == nLineID`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2381) **binary_expression** `pLineNode->nLineID == nLineID`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2381) **if_statement** `if( pLineNode && pLineNode->nLineID == nLineID )`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2383) **call_expression** `SAFE_DELETE_ARRAY( pLineNode->pVertexList )`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2384) **delete_expression** `delete pLineNode`
- [L2385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2385) **call_expression** `m_LinesList.SetAt(i, NULL)`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2389) **return_statement** `return S_OK;`


### CDXUTLineManager::RemoveAllLines — [L2394–2408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2394-L2408)

`HRESULT CDXUTLineManager::RemoveAllLines()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2396) **binary_expression** `i<m_LinesList.GetSize()`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2396) **call_expression** `m_LinesList.GetSize()`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2396) **for_statement** `for( int i=0; i<m_LinesList.GetSize(); i++ )`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2396) **init_declarator** `i=0`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2396) **update_expression** `i++`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2398) **call_expression** `m_LinesList.GetAt(i)`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2398) **init_declarator** `* pLineNode = m_LinesList.GetAt(i)`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2399) **if_statement** `if( pLineNode )`
- [L2401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2401) **call_expression** `SAFE_DELETE_ARRAY( pLineNode->pVertexList )`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2402) **delete_expression** `delete pLineNode`
- [L2405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2405) **call_expression** `m_LinesList.RemoveAll()`
- [L2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2407) **return_statement** `return S_OK;`


### CDXUTTextHelper::CDXUTTextHelper — [L2412–2420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2412-L2420)

`CDXUTTextHelper::CDXUTTextHelper( ID3DXFont* pFont, ID3DXSprite* pSprite, int nLineHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2414) **assignment_expression** `m_pFont = pFont`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2415) **assignment_expression** `m_pSprite = pSprite`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2416) **assignment_expression** `m_clr = D3DXCOLOR(1,1,1,1)`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2416) **call_expression** `D3DXCOLOR(1,1,1,1)`
- [L2417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2417) **assignment_expression** `m_pt.x = 0`
- [L2418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2418) **assignment_expression** `m_pt.y = 0`
- [L2419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2419) **assignment_expression** `m_nLineHeight = nLineHeight`


### CDXUTTextHelper::DrawFormattedTextLine — [L2424–2435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2424-L2435)

`HRESULT CDXUTTextHelper::DrawFormattedTextLine( const WCHAR* strMsg, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2429) **call_expression** `va_start(args, strMsg)`
- [L2430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2430) **call_expression** `StringCchVPrintfW( strBuffer, 512, strMsg, args )`
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2431) **assignment_expression** `strBuffer[511] = L"<string>"`
- [L2432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2432) **call_expression** `va_end(args)`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2434) **call_expression** `DrawTextLine( strBuffer )`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2434) **return_statement** `return DrawTextLine( strBuffer );`


### CDXUTTextHelper::DrawTextLine — [L2439–2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2439-L2454)

`HRESULT CDXUTTextHelper::DrawTextLine( const WCHAR* strMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2441) **binary_expression** `NULL == m_pFont`
- [L2441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2441) **if_statement** `if( NULL == m_pFont )`
- [L2442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2442) **call_expression** `DXUT_ERR_MSGBOX( L"<string>", E_INVALIDARG )`
- [L2442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2442) **return_statement** `return DXUT_ERR_MSGBOX( L"<string>", E_INVALIDARG );`
- [L2446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2446) **call_expression** `SetRect( &rc, m_pt.x, m_pt.y, 0, 0 )`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2447) **assignment_expression** `hr = m_pFont->DrawTextW( m_pSprite, strMsg, -1, &rc, DT_NOCLIP, m_clr )`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2447) **call_expression** `m_pFont->DrawTextW( m_pSprite, strMsg, -1, &rc, DT_NOCLIP, m_clr )`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2448) **call_expression** `FAILED(hr)`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2448) **if_statement** `if( FAILED(hr) )`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2449) **call_expression** `DXTRACE_ERR_MSGBOX( "<string>", hr )`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2449) **return_statement** `return DXTRACE_ERR_MSGBOX( "<string>", hr );`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2451) **assignment_expression** `m_pt.y += m_nLineHeight`
- [L2453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2453) **return_statement** `return S_OK;`


### CDXUTTextHelper::DrawFormattedTextLine — [L2457–2468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2457-L2468)

`HRESULT CDXUTTextHelper::DrawFormattedTextLine( RECT &rc, DWORD dwFlags, const WCHAR* strMsg, ... )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2462) **call_expression** `va_start(args, strMsg)`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2463) **call_expression** `StringCchVPrintfW( strBuffer, 512, strMsg, args )`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2464) **assignment_expression** `strBuffer[511] = L"<string>"`
- [L2465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2465) **call_expression** `va_end(args)`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2467) **call_expression** `DrawTextLine( rc, dwFlags, strBuffer )`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2467) **return_statement** `return DrawTextLine( rc, dwFlags, strBuffer );`


### CDXUTTextHelper::DrawTextLine — [L2471–2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2471-L2484)

`HRESULT CDXUTTextHelper::DrawTextLine( RECT &rc, DWORD dwFlags, const WCHAR* strMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2473) **binary_expression** `NULL == m_pFont`
- [L2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2473) **if_statement** `if( NULL == m_pFont )`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2474) **call_expression** `DXUT_ERR_MSGBOX( L"<string>", E_INVALIDARG )`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2474) **return_statement** `return DXUT_ERR_MSGBOX( L"<string>", E_INVALIDARG );`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2477) **assignment_expression** `hr = m_pFont->DrawTextW( m_pSprite, strMsg, -1, &rc, dwFlags, m_clr )`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2477) **call_expression** `m_pFont->DrawTextW( m_pSprite, strMsg, -1, &rc, dwFlags, m_clr )`
- [L2478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2478) **call_expression** `FAILED(hr)`
- [L2478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2478) **if_statement** `if( FAILED(hr) )`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2479) **call_expression** `DXTRACE_ERR_MSGBOX( "<string>", hr )`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2479) **return_statement** `return DXTRACE_ERR_MSGBOX( "<string>", hr );`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2481) **assignment_expression** `m_pt.y += m_nLineHeight`
- [L2483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2483) **return_statement** `return S_OK;`


### CDXUTTextHelper::Begin — [L2488–2492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2488-L2492)

`void CDXUTTextHelper::Begin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2490) **if_statement** `if( m_pSprite )`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2491) **binary_expression** `D3DXSPRITE_ALPHABLEND \| D3DXSPRITE_SORT_TEXTURE`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2491) **call_expression** `m_pSprite->Begin( D3DXSPRITE_ALPHABLEND \| D3DXSPRITE_SORT_TEXTURE )`


### CDXUTTextHelper::End — [L2493–2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2493-L2497)

`void CDXUTTextHelper::End()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2495) **if_statement** `if( m_pSprite )`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2496) **call_expression** `m_pSprite->End()`


### CDXUTDirectionWidget::CDXUTDirectionWidget — [L2507–2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2507-L2517)

`CDXUTDirectionWidget::CDXUTDirectionWidget()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2509) **assignment_expression** `m_fRadius = 1.0f`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2510) **assignment_expression** `m_vDefaultDir = D3DXVECTOR3(0,1,0)`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2510) **call_expression** `D3DXVECTOR3(0,1,0)`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2511) **assignment_expression** `m_vCurrentDir = m_vDefaultDir`
- [L2512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2512) **assignment_expression** `m_nRotateMask = MOUSE_RIGHT_BUTTON`
- [L2514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2514) **call_expression** `D3DXMatrixIdentity( &m_mView )`
- [L2515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2515) **call_expression** `D3DXMatrixIdentity( &m_mRot )`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2516) **call_expression** `D3DXMatrixIdentity( &m_mRotSnapshot )`


### CDXUTDirectionWidget::StaticOnCreateDevice — [L2521–2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2521-L2556)

`HRESULT CDXUTDirectionWidget::StaticOnCreateDevice( IDirect3DDevice9* pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2526) **assignment_expression** `s_pd3dDevice = pd3dDevice`
- [L2529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2529) **call_expression** `DXUTFindDXSDKMediaFileCch( str, MAX_PATH, L"<string>" )`
- [L2529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2529) **call_expression** `V_RETURN( DXUTFindDXSDKMediaFileCch( str, MAX_PATH, L"<string>" ) )`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2533) **call_expression** `D3DXCreateEffectFromFileW( s_pd3dDevice, str, NULL, NULL, D3DXFX_NOT_CLONEABLE, NULL, &s_pEffect, NULL )`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2533) **call_expression** `V_RETURN( D3DXCreateEffectFromFileW( s_pd3dDevice, str, NULL, NULL, D3DXFX_NOT_CLONEABLE, NULL, &s_pEffect, NULL ) )`
- [L2539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2539) **call_expression** `DXUTFindDXSDKMediaFileCch( str, MAX_PATH, L"<string>" )`
- [L2539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2539) **call_expression** `V_RETURN( DXUTFindDXSDKMediaFileCch( str, MAX_PATH, L"<string>" ) )`
- [L2541–2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2541-L2542) **call_expression** `D3DXLoadMeshFromXW( str, D3DXMESH_MANAGED, s_pd3dDevice, NULL, NULL, NULL, NULL, &s_pMesh)`
- [L2541–2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2541-L2542) **call_expression** `V_RETURN( D3DXLoadMeshFromXW( str, D3DXMESH_MANAGED, s_pd3dDevice, NULL, NULL, NULL, NULL, &s_pMesh) )`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2548) **binary_expression** `s_pMesh->GetNumFaces() * 3`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2548) **call_expression** `s_pMesh->GetNumFaces()`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2548) **init_declarator** `* rgdwAdjacency = new DWORD[s_pMesh->GetNumFaces() * 3]`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2548) **new_expression** `new DWORD[s_pMesh->GetNumFaces() * 3]`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2549) **binary_expression** `rgdwAdjacency == NULL`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2549) **if_statement** `if( rgdwAdjacency == NULL )`
- [L2550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L2550) **return_statement** `return E_OUTOFMEMORY;`
