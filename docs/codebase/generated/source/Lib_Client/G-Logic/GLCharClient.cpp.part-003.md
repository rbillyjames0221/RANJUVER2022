# RanSource/Lib_Client/G-Logic/GLCharClient.cpp — part 3

[Back to file index](GLCharClient.cpp.md)

- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1629) **assignment_expression** `m_vMax = m_vPos + m_vMaxOrg`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1629) **binary_expression** `m_vPos + m_vMaxOrg`
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1630) **assignment_expression** `m_vMin = m_vPos + m_vMinOrg`
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1630) **binary_expression** `m_vPos + m_vMinOrg`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1632) **return_statement** `return S_OK;`


### GLCharClient::GetDirection — [L1635–1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1635-L1638)

`float GLCharClient::GetDirection ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1637) **call_expression** `DXGetThetaYFromDirection ( m_vDir, m_vDirOrig )`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1637) **return_statement** `return DXGetThetaYFromDirection ( m_vDir, m_vDirOrig );`


### GLCharClient::Render — [L1640–1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1640-L1906)

`HRESULT GLCharClient::Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv, BOOL bRendAABB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1643) **call_expression** `IsVisibleDetect()`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1643) **if_statement** `if ( !IsVisibleDetect() )`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1643) **return_statement** `return S_FALSE;`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1643) **unary_expression** `!IsVisibleDetect()`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1647) **if_statement** `if ( m_bINVISIBLE )`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1649) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1649) **call_expression** `DxEffcharDataMan::GetInstance().PutPassiveEffect ( m_pSkinChar, GLCONST_CHAR::strHALFALPHA_EFFECT.c_str(), &m_vDir )`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1649) **call_expression** `GLCONST_CHAR::strHALFALPHA_EFFECT.c_str()`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1653) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1653) **call_expression** `DxEffcharDataMan::GetInstance().OutEffect ( m_pSkinChar, GLCONST_CHAR::strHALFALPHA_EFFECT.c_str() )`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1653) **call_expression** `GLCONST_CHAR::strHALFALPHA_EFFECT.c_str()`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1658) **call_expression** `COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1658) **if_statement** `if ( !COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin ) )`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1658) **return_statement** `return S_OK;`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1658) **unary_expression** `!COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1660) **if_statement** `if ( m_pSkinChar )`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1663) **binary_expression** `m_bVehicle \|\| m_bPassenger`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1663) **if_statement** `if ( m_bVehicle \|\| m_bPassenger )`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1665) **call_expression** `GLGaeaClient::GetInstance()`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1665) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1665) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetNaviMesh()`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1665) **init_declarator** `* pNavi = GLGaeaClient::GetInstance().GetActiveMap()->GetNaviMesh()`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1666) **if_statement** `if ( pNavi )`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1668) **init_declarator** `bCoA(FALSE)`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1669) **init_declarator** `dwCoA(0)`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1670) **init_declarator** `vCoA(0,0,0)`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1673) **binary_expression** `m_vPos.y+5.0f`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1673) **binary_expression** `m_vPos.y-5.0f`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1673) **call_expression** `D3DXVECTOR3(m_vPos.x,m_vPos.y+5.0f,m_vPos.z)`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1673) **call_expression** `D3DXVECTOR3(m_vPos.x,m_vPos.y-5.0f,m_vPos.z)`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1673) **call_expression** `pNavi->IsCollision ( D3DXVECTOR3(m_vPos.x,m_vPos.y+5.0f,m_vPos.z), D3DXVECTOR3(m_vPos.x,m_vPos.y-5.0f,m_vPos.z), vCoA, dwCoA, bCoA )`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1674) **if_statement** `if ( bCoA )`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1676) **binary_expression** `m_vDir * 2.0f`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1676) **binary_expression** `m_vPos + m_vDir * 2.0f`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1676) **init_declarator** `vPosFront = m_vPos + m_vDir * 2.0f`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1677) **binary_expression** `vPosFront - m_vPos`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1677) **init_declarator** `vDirFront = ( vPosFront - m_vPos )`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1678) **assignment_expression** `vDirFront.y = 0.0f`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1679) **call_expression** `D3DXVec3Normalize ( &vDirFront, &vDirFront )`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1681) **binary_expression** `m_vDir * 2.0f`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1681) **binary_expression** `m_vPos - m_vDir * 2.0f`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1681) **init_declarator** `vPosBack = m_vPos - m_vDir * 2.0f`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1682) **binary_expression** `vPosBack - m_vPos`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1682) **init_declarator** `vDirBack = ( vPosBack - m_vPos )`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1683) **assignment_expression** `vDirBack.y = 0.0f`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1684) **call_expression** `D3DXVec3Normalize ( &vDirBack, &vDirBack )`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1686) **binary_expression** `vDirFront * 2.0f`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1686) **binary_expression** `vPosFront + vDirFront * 2.0f`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1686) **init_declarator** `vPosB = vPosFront + vDirFront * 2.0f`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1687) **binary_expression** `vDirBack * 2.0f`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1687) **binary_expression** `vPosBack + vDirBack * 2.0f`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1687) **init_declarator** `vPosC = vPosBack + vDirBack * 2.0f`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1689) **init_declarator** `bCoB(FALSE)`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1690) **init_declarator** `dwCoB(0)`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1691) **init_declarator** `vCoB(0,0,0)`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1693) **init_declarator** `bCoC(FALSE)`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1694) **init_declarator** `dwCoC(0)`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1695) **init_declarator** `vCoC(0,0,0)`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1697) **binary_expression** `vPosB.y+5.0f`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1697) **binary_expression** `vPosB.y-5.0f`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1697) **call_expression** `D3DXVECTOR3(vPosB.x,vPosB.y+5.0f,vPosB.z)`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1697) **call_expression** `D3DXVECTOR3(vPosB.x,vPosB.y-5.0f,vPosB.z)`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1697) **call_expression** `pNavi->IsCollision ( D3DXVECTOR3(vPosB.x,vPosB.y+5.0f,vPosB.z), D3DXVECTOR3(vPosB.x,vPosB.y-5.0f,vPosB.z), vCoB, dwCoB, bCoB )`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1698) **if_statement** `if ( !bCoB )`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1698) **unary_expression** `!bCoB`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1700) **init_declarator** `fNewdxLength = 1.0f`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1701) **binary_expression** `0.0f < fNewdxLength`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1701) **while_statement** `while ( 0.0f < fNewdxLength )`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1703) **assignment_expression** `vPosB = vPosFront + vDirFront * fNewdxLength`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1703) **binary_expression** `vDirFront * fNewdxLength`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1703) **binary_expression** `vPosFront + vDirFront * fNewdxLength`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1704) **binary_expression** `vPosB.y+5.0f`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1704) **binary_expression** `vPosB.y-5.0f`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1704) **call_expression** `D3DXVECTOR3(vPosB.x,vPosB.y+5.0f,vPosB.z)`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1704) **call_expression** `D3DXVECTOR3(vPosB.x,vPosB.y-5.0f,vPosB.z)`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1704) **call_expression** `pNavi->IsCollision ( D3DXVECTOR3(vPosB.x,vPosB.y+5.0f,vPosB.z), D3DXVECTOR3(vPosB.x,vPosB.y-5.0f,vPosB.z), vCoB, dwCoB, bCoB )`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1705) **break_statement** `break;`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1705) **if_statement** `if ( bCoB )`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1706) **assignment_expression** `fNewdxLength -= 0.2f`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1710) **binary_expression** `vPosC.y+5.0f`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1710) **binary_expression** `vPosC.y-5.0f`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1710) **call_expression** `D3DXVECTOR3(vPosC.x,vPosC.y+5.0f,vPosC.z)`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1710) **call_expression** `D3DXVECTOR3(vPosC.x,vPosC.y-5.0f,vPosC.z)`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1710) **call_expression** `pNavi->IsCollision ( D3DXVECTOR3(vPosC.x,vPosC.y+5.0f,vPosC.z), D3DXVECTOR3(vPosC.x,vPosC.y-5.0f,vPosC.z), vCoC, dwCoC, bCoC )`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1711) **if_statement** `if ( !bCoC )`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1711) **unary_expression** `!bCoC`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1713) **init_declarator** `fNewdxLength = 1.0f`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1714) **binary_expression** `0.0f < fNewdxLength`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1714) **while_statement** `while ( 0.0f < fNewdxLength )`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1716) **assignment_expression** `vPosC = vPosBack + vDirBack * fNewdxLength`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1716) **binary_expression** `vDirBack * fNewdxLength`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1716) **binary_expression** `vPosBack + vDirBack * fNewdxLength`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1717) **binary_expression** `vPosC.y+5.0f`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1717) **binary_expression** `vPosC.y-5.0f`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1717) **call_expression** `D3DXVECTOR3(vPosC.x,vPosC.y+5.0f,vPosC.z)`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1717) **call_expression** `D3DXVECTOR3(vPosC.x,vPosC.y-5.0f,vPosC.z)`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1717) **call_expression** `pNavi->IsCollision ( D3DXVECTOR3(vPosC.x,vPosC.y+5.0f,vPosC.z), D3DXVECTOR3(vPosC.x,vPosC.y-5.0f,vPosC.z), vCoC, dwCoC, bCoC )`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1718) **break_statement** `break;`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1718) **if_statement** `if ( bCoC )`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1719) **assignment_expression** `fNewdxLength -= 0.2f`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1723) **binary_expression** `bCoB && bCoC`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1723) **if_statement** `if ( bCoB && bCoC )`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1725) **binary_expression** `pNavi->LineOfSightTest ( dwCoA, vCoA, dwCoB, vCoB ) && pNavi->LineOfSightTest ( dwCoA, vCoA, dwCoC, vCoC )`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1725) **call_expression** `pNavi->LineOfSightTest ( dwCoA, vCoA, dwCoB, vCoB )`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1725) **call_expression** `pNavi->LineOfSightTest ( dwCoA, vCoA, dwCoC, vCoC )`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1725) **if_statement** `if ( pNavi->LineOfSightTest ( dwCoA, vCoA, dwCoB, vCoB ) && pNavi->LineOfSightTest ( dwCoA, vCoA, dwCoC, vCoC ) )`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1727) **binary_expression** `vCoB - vCoC`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1727) **init_declarator** `vDIR = vCoB - vCoC`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1728) **call_expression** `D3DXVec3Length ( &vDIR )`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1728) **init_declarator** `fLength = D3DXVec3Length ( &vDIR )`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1729) **assignment_expression** `fLength = 0.001f`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1729) **binary_expression** `fLength == 0`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1729) **if_statement** `if ( fLength == 0 )`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1730) **binary_expression** `vDIR.y / fLength`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1730) **call_expression** `asin ( vDIR.y / fLength )`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1730) **cast_expression** `(float) asin ( vDIR.y / fLength )`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1730) **init_declarator** `fThetaX = (float) asin ( vDIR.y / fLength )`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1732) **call_expression** `D3DXMatrixRotationX ( &matX, fThetaX )`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1733) **assignment_expression** `m_matTrans = matX * m_matTrans`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1733) **binary_expression** `matX * m_matTrans`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1740) **call_expression** `m_pSkinChar->SetScaleAdjust( m_CharData.m_fScaleRange )`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1744) **if_statement** `if ( m_pSkinChar->m_pVehicle )`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1745) **assignment_expression** `hr = m_pSkinChar->RenderVehicle( pd3dDevice, m_matTrans )`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1745) **call_expression** `m_pSkinChar->RenderVehicle( pd3dDevice, m_matTrans )`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1746) **if_statement** `if ( m_bPassenger )`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1748) **binary_expression** `m_sVehicle.m_dwDriverID == GLGaeaClient::GetInstance().GetCharacter()->m_dwGaeaID`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1748) **call_expression** `GLGaeaClient::GetInstance()`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1748) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1748) **if_statement** `if ( m_sVehicle.m_dwDriverID == GLGaeaClient::GetInstance().GetCharacter()->m_dwGaeaID )`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1750) **call_expression** `GLGaeaClient::GetInstance()`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1750) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1750) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1751) **if_statement** `if ( !pLand )`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1751) **return_statement** `return S_FALSE;`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1751) **unary_expression** `!pLand`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1753) **call_expression** `GLGaeaClient::GetInstance()`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1753) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1753) **init_declarator** `* pChar = GLGaeaClient::GetInstance().GetCharacter()`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1754) **if_statement** `if ( !pChar )`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1754) **return_statement** `return S_FALSE;`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1754) **unary_expression** `!pChar`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1756) **call_expression** `pChar->GetSkinCharF()`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1756) **if_statement** `if ( !pChar->GetSkinCharF()->m_pVehicle )`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1756) **return_statement** `return S_FALSE;`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1756) **unary_expression** `!pChar->GetSkinCharF()->m_pVehicle`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1757) **call_expression** `pChar->GetSkinCharF()`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1757) **call_expression** `pChar->GetSkinCharF()->m_pVehicle->GetSkeleton()`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1757) **call_expression** `pChar->GetSkinCharF()->m_pVehicle->GetSkeleton()->FindBone ( pChar->GetSkinCharF()->m_pVehicle->m_strCharBack.c_str() )`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1757) **call_expression** `pChar->GetSkinCharF()->m_pVehicle->m_strCharBack.c_str()`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1757) **init_declarator** `*pBoneCur = pChar->GetSkinCharF()->m_pVehicle->GetSkeleton()->FindBone ( pChar->GetSkinCharF()->m_pVehicle->m_strCharBack.c_str() )`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1758) **call_expression** `pChar->GetSkinCharF()`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1758) **init_declarator** `vLocalTrans = pChar->GetSkinCharF()->m_pVehicle->m_affCharBack.m_pAffineParts->vTrans`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1759) **call_expression** `pChar->GetSkinCharF()`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1759) **init_declarator** `vLocalRotate = pChar->GetSkinCharF()->m_pVehicle->m_affCharBack.m_pAffineParts->vRotate`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1760) **call_expression** `pChar->GetSkinCharF()`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1760) **init_declarator** `vLocalScale = pChar->GetSkinCharF()->m_pVehicle->m_affCharBack.m_pAffineParts->vScale`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1762) **if_statement** `if ( pBoneCur )`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1764) **assignment_expression** `vLocalTrans.x -=0.5f`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1767) **call_expression** `D3DXMatrixIdentity( &matBone )`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1768) **call_expression** `D3DXMatrixIdentity( &matScale )`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1770) **assignment_expression** `matBone = pBoneCur->matCombined`
- [L1771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1771) **call_expression** `D3DXMatrixScaling ( &matScale, vLocalScale.x, vLocalScale.y, vLocalScale.z )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1772) **call_expression** `D3DXMatrixRotationYawPitchRoll( &matRotate, D3DXToRadian( vLocalRotate.y ),D3DXToRadian( vLocalRotate.x ),D3DXToRadian( vLocalRotate.z ) )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1772) **call_expression** `D3DXToRadian( vLocalRotate.x )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1772) **call_expression** `D3DXToRadian( vLocalRotate.y )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1772) **call_expression** `D3DXToRadian( vLocalRotate.z )`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1773) **call_expression** `D3DXMatrixTranslation( &matTrans, vLocalTrans.x, vLocalTrans.y, vLocalTrans.z )`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1776) **call_expression** `D3DXMatrixMultiply( &matCombine1, &matScale, &matRotate )`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1777) **call_expression** `D3DXMatrixMultiply( &matCombine2, &matCombine1, &matTrans )`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1778) **call_expression** `D3DXMatrixMultiply( &matCombine3, &matCombine2, &matBone )`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1779) **call_expression** `m_pSkinChar->Render( pd3dDevice, matCombine3 )`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1784) **call_expression** `GLGaeaClient::GetInstance()`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1784) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1784) **init_declarator** `pLand = GLGaeaClient::GetInstance().GetActiveMap()`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1785) **if_statement** `if ( !pLand )`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1785) **return_statement** `return S_FALSE;`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1785) **unary_expression** `!pLand`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1788) **call_expression** `pLand->GetChar ( m_sVehicle.m_dwDriverID )`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1788) **init_declarator** `pChar = pLand->GetChar ( m_sVehicle.m_dwDriverID )`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1789) **if_statement** `if ( !pChar )`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1789) **return_statement** `return S_FALSE;`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1789) **unary_expression** `!pChar`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1791) **call_expression** `pChar->GetSkinCharF()`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1791) **if_statement** `if ( !pChar->GetSkinCharF()->m_pVehicle )`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1791) **return_statement** `return S_FALSE;`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1791) **unary_expression** `!pChar->GetSkinCharF()->m_pVehicle`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1793) **call_expression** `pChar->GetSkinCharF()`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1793) **call_expression** `pChar->GetSkinCharF()->m_pVehicle->GetSkeleton()`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1793) **call_expression** `pChar->GetSkinCharF()->m_pVehicle->GetSkeleton()->FindBone ( pChar->GetSkinCharF()->m_pVehicle->m_strCharBack.c_str() )`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1793) **call_expression** `pChar->GetSkinCharF()->m_pVehicle->m_strCharBack.c_str()`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1793) **init_declarator** `*pBoneCur = pChar->GetSkinCharF()->m_pVehicle->GetSkeleton()->FindBone ( pChar->GetSkinCharF()->m_pVehicle->m_strCharBack.c_str() )`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1794) **call_expression** `pChar->GetSkinCharF()`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1794) **init_declarator** `vLocalTrans = pChar->GetSkinCharF()->m_pVehicle->m_affCharBack.m_pAffineParts->vTrans`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1795) **call_expression** `pChar->GetSkinCharF()`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1795) **init_declarator** `vLocalRotate = pChar->GetSkinCharF()->m_pVehicle->m_affCharBack.m_pAffineParts->vRotate`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1796) **call_expression** `pChar->GetSkinCharF()`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1796) **init_declarator** `vLocalScale = pChar->GetSkinCharF()->m_pVehicle->m_affCharBack.m_pAffineParts->vScale`
- [L1798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1798) **if_statement** `if ( pBoneCur )`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1800) **assignment_expression** `vLocalTrans.x -=0.5f`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1803) **call_expression** `D3DXMatrixIdentity( &matBone )`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1804) **call_expression** `D3DXMatrixIdentity( &matScale )`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1806) **assignment_expression** `matBone = pBoneCur->matCombined`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1807) **call_expression** `D3DXMatrixScaling ( &matScale, vLocalScale.x, vLocalScale.y, vLocalScale.z )`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1808) **call_expression** `D3DXMatrixRotationYawPitchRoll( &matRotate, D3DXToRadian( vLocalRotate.y ),D3DXToRadian( vLocalRotate.x ),D3DXToRadian( vLocalRotate.z ) )`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1808) **call_expression** `D3DXToRadian( vLocalRotate.x )`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1808) **call_expression** `D3DXToRadian( vLocalRotate.y )`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1808) **call_expression** `D3DXToRadian( vLocalRotate.z )`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1809) **call_expression** `D3DXMatrixTranslation( &matTrans, vLocalTrans.x, vLocalTrans.y, vLocalTrans.z )`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1812) **call_expression** `D3DXMatrixMultiply( &matCombine1, &matScale, &matRotate )`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1813) **call_expression** `D3DXMatrixMultiply( &matCombine2, &matCombine1, &matTrans )`
- [L1814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1814) **call_expression** `D3DXMatrixMultiply( &matCombine3, &matCombine2, &matBone )`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1815) **call_expression** `m_pSkinChar->Render( pd3dDevice, matCombine3 )`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1820) **assignment_expression** `hr = m_pSkinChar->Render ( pd3dDevice, m_matTrans )`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1820) **call_expression** `m_pSkinChar->Render ( pd3dDevice, m_matTrans )`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1822) **call_expression** `FAILED(hr)`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1822) **if_statement** `if ( FAILED(hr) )`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1822) **return_statement** `return hr;`
- [L1901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1901) **call_expression** `EDITMESHS::RENDERSPHERE ( pd3dDevice, m_vServerPos, 2.0f )`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1905) **return_statement** `return S_OK;`


### GLCharClient::SetACTION — [L1908–1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1908-L1911)

`void GLCharClient::SetACTION( EMACTIONTYPE Action )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1910) **call_expression** `TurnAction( Action )`


### GLCharClient::RenderShadow — [L1913–1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1913-L1946)

`HRESULT GLCharClient::RenderShadow ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1916) **call_expression** `IsVisibleDetect()`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1916) **if_statement** `if ( !IsVisibleDetect() )`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1916) **return_statement** `return S_FALSE;`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1916) **unary_expression** `!IsVisibleDetect()`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1917) **call_expression** `IsACTION(GLAT_DIE)`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1917) **if_statement** `if ( IsACTION(GLAT_DIE) )`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1917) **return_statement** `return S_FALSE;`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1918) **call_expression** `COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1918) **if_statement** `if ( !COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin ) )`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1918) **return_statement** `return S_OK;`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1918) **unary_expression** `!COLLISION::IsCollisionVolume ( cv, m_vMax, m_vMin )`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1922) **if_statement** `if ( m_pSkinChar )`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1924) **binary_expression** `m_pSkinChar->m_pVehicle && m_bVehicle`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1924) **if_statement** `if ( m_pSkinChar->m_pVehicle && m_bVehicle )`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1926) **call_expression** `FAILED(hr)`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1926) **if_statement** `if ( FAILED(hr) )`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1926) **return_statement** `return hr;`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1927) **call_expression** `m_pSkinChar->m_pVehicle->GetSkeleton()`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1927) **call_expression** `m_pSkinChar->m_pVehicle->GetSkeleton()->FindBone( m_pSkinChar->m_pVehicle->m_strCharFront.c_str() )`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1927) **call_expression** `m_pSkinChar->m_pVehicle->m_strCharFront.c_str()`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1927) **init_declarator** `*pBoneCur = m_pSkinChar->m_pVehicle->GetSkeleton()->FindBone( m_pSkinChar->m_pVehicle->m_strCharFront.c_str() )`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1928) **if_statement** `if ( pBoneCur )`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1930) **init_declarator** `vRotation_Front = m_pSkinChar->m_pVehicle->m_affCharFront.m_pAffineParts->vRotate`
- [L1931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1931) **init_declarator** `vPosition_Front = m_pSkinChar->m_pVehicle->m_affCharFront.m_pAffineParts->vRotate`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1932) **assignment_expression** `vPosition_Front.x -=0.5f`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1934) **call_expression** `D3DXMatrixCompX( matCompute, vPosition_Front, D3DXVECTOR3( D3DXToRadian( vRotation_Front.y ),D3DXToRadian( vRotation_Front.x ),D3DXToRadian( vRotation_Front.z )), D3DXVECTOR3( 1.0f,1.0f,1.0f ) )`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1934) **call_expression** `D3DXToRadian( vRotation_Front.x )`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1934) **call_expression** `D3DXToRadian( vRotation_Front.y )`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1934) **call_expression** `D3DXToRadian( vRotation_Front.z )`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1934) **call_expression** `D3DXVECTOR3( 1.0f,1.0f,1.0f )`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1934) **call_expression** `D3DXVECTOR3( D3DXToRadian( vRotation_Front.y ),D3DXToRadian( vRotation_Front.x ),D3DXToRadian( vRotation_Front.z ))`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1935) **call_expression** `D3DXMatrixMultiply( &matLocalRot, &matCompute, &pBoneCur->matCombined )`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1936) **assignment_expression** `hr = DxShadowMap::GetInstance().RenderShadowCharMob ( m_pSkinChar, matLocalRot, pd3dDevice )`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1936) **call_expression** `DxShadowMap::GetInstance()`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1936) **call_expression** `DxShadowMap::GetInstance().RenderShadowCharMob ( m_pSkinChar, matLocalRot, pd3dDevice )`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1937) **call_expression** `FAILED(hr)`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1937) **if_statement** `if ( FAILED(hr) )`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1937) **return_statement** `return hr;`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1940) **assignment_expression** `hr = DxShadowMap::GetInstance().RenderShadowCharMob ( m_pSkinChar, m_matTrans, pd3dDevice )`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1940) **call_expression** `DxShadowMap::GetInstance()`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1940) **call_expression** `DxShadowMap::GetInstance().RenderShadowCharMob ( m_pSkinChar, m_matTrans, pd3dDevice )`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1941) **call_expression** `FAILED(hr)`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1941) **if_statement** `if ( FAILED(hr) )`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1941) **return_statement** `return hr;`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1945) **return_statement** `return S_OK;`


### GLCharClient::RestoreDeviceObjects — [L1948–1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1948-L1952)

`HRESULT GLCharClient::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1950) **call_expression** `m_pSkinChar->RestoreDeviceObjects ( pd3dDevice )`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1951) **return_statement** `return S_OK;`


### GLCharClient::InvalidateDeviceObjects — [L1954–1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1954-L1958)

`HRESULT GLCharClient::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1956) **call_expression** `m_pSkinChar->InvalidateDeviceObjects ()`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1957) **return_statement** `return S_OK;`


### GLCharClient::GET_ITEM_ELMT — [L1960–1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1960-L1979)

`EMELEMENT GLCharClient::GET_ITEM_ELMT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1962) **call_expression** `GetCurRHand()`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1962) **init_declarator** `emRHand = GetCurRHand()`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1963) **call_expression** `GetCurLHand()`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1963) **init_declarator** `emLHand = GetCurLHand()`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1965) **call_expression** `GET_SLOT_ITEMDATA(emRHand)`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1965) **init_declarator** `* pRHandItem = GET_SLOT_ITEMDATA(emRHand)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1966) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1966) **init_declarator** `* pLHandItem = GET_SLOT_ITEMDATA(emLHand)`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1969) **binary_expression** `pRHandItem && pRHandItem->sSuitOp.sBLOW.emTYPE!=EMBLOW_NONE`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1969) **binary_expression** `pRHandItem->sSuitOp.sBLOW.emTYPE!=EMBLOW_NONE`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1969) **if_statement** `if ( pRHandItem && pRHandItem->sSuitOp.sBLOW.emTYPE!=EMBLOW_NONE )`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1971) **assignment_expression** `emELEMENT = STATE_TO_ELEMENT ( pRHandItem->sSuitOp.sBLOW.emTYPE )`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1971) **call_expression** `STATE_TO_ELEMENT ( pRHandItem->sSuitOp.sBLOW.emTYPE )`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1973) **binary_expression** `pLHandItem && pLHandItem->sSuitOp.sBLOW.emTYPE!=EMBLOW_NONE`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1973) **binary_expression** `pLHandItem->sSuitOp.sBLOW.emTYPE!=EMBLOW_NONE`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1973) **if_statement** `if ( pLHandItem && pLHandItem->sSuitOp.sBLOW.emTYPE!=EMBLOW_NONE )`
- [L1975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1975) **assignment_expression** `emELEMENT = STATE_TO_ELEMENT ( pLHandItem->sSuitOp.sBLOW.emTYPE )`
- [L1975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1975) **call_expression** `STATE_TO_ELEMENT ( pLHandItem->sSuitOp.sBLOW.emTYPE )`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1978) **return_statement** `return emELEMENT;`


### GLCharClient::ReceiveDamage — [L1981–2011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1981-L2011)

`void GLCharClient::ReceiveDamage ( WORD wDamage, DWORD dwDamageFlag, STARGETID sACTOR )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1983) **binary_expression** `dwDamageFlag & DAMAGE_TYPE_SHOCK`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1983) **call_expression** `TurnAction ( GLAT_SHOCK )`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1983) **if_statement** `if ( dwDamageFlag & DAMAGE_TYPE_SHOCK )`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1985) **call_expression** `GetPosBodyHeight()`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1985) **init_declarator** `vPos = GetPosBodyHeight()`
- [L1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1986) **call_expression** `CInnerInterface::GetInstance()`
- [L1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1986) **call_expression** `CInnerInterface::GetInstance().SetDamage( vPos, wDamage, dwDamageFlag, UI_ATTACK )`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1988) **binary_expression** `dwDamageFlag & DAMAGE_TYPE_CRUSHING_BLOW`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1988) **if_statement** `if ( dwDamageFlag & DAMAGE_TYPE_CRUSHING_BLOW )`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1991) **binary_expression** `sACTOR.vPos - m_vPos`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1991) **init_declarator** `vDIR = sACTOR.vPos - m_vPos`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1993) **init_declarator** `vDIR_ORG(1,0,0)`
- [L1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1994) **call_expression** `DXGetThetaYFromDirection ( vDIR, vDIR_ORG )`
- [L1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1994) **init_declarator** `fdir_y = DXGetThetaYFromDirection ( vDIR, vDIR_ORG )`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1997) **call_expression** `D3DXMatrixRotationY ( &matTrans, fdir_y )`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1998) **assignment_expression** `matTrans._41 = m_vPos.x`
- [L1999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1999) **assignment_expression** `matTrans._42 = m_vPos.y + 10.0f`
- [L1999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L1999) **binary_expression** `m_vPos.y + 10.0f`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2000) **assignment_expression** `matTrans._43 = m_vPos.z`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2003) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2003) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::strCRUSHING_BLOW_EFFECT.c_str(), matTrans, &sACTOR )`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2003) **call_expression** `GLCONST_CHAR::strCRUSHING_BLOW_EFFECT.c_str()`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2006) **call_expression** `m_CharData.sHP.DECREASE(wDamage)`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2010) **call_expression** `SKT_EFF_HOLDOUT ( sACTOR, dwDamageFlag )`


### GLCharClient::ReceiveAVoid — [L2013–2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2013-L2020)

`void GLCharClient::ReceiveAVoid ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2015) **call_expression** `IsCollisionVolume()`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2015) **if_statement** `if ( IsCollisionVolume() )`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2017) **call_expression** `GetPosBodyHeight()`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2017) **init_declarator** `vPos = GetPosBodyHeight()`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2018) **call_expression** `CInnerInterface::GetInstance()`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2018) **call_expression** `CInnerInterface::GetInstance().SetDamage( vPos, 0, DAMAGE_TYPE_NONE, UI_ATTACK )`


### GLCharClient::ReceiveSwing — [L2022–2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2022-L2025)

`void GLCharClient::ReceiveSwing ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2024) **call_expression** `m_pSkinChar->DOSHOCKMIX()`


### GLCharClient::MsgMoveState — [L2027–2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2027-L2059)

`HRESULT GLCharClient::MsgMoveState ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2029) **call_expression** `reinterpret_cast<GLMSG::SNETPC_MOVESTATE_BRD*> ( nmg )`
- [L2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2029) **init_declarator** `*pNetMsg = reinterpret_cast<GLMSG::SNETPC_MOVESTATE_BRD*> ( nmg )`
- [L2031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2031) **call_expression** `IsSTATE ( EM_ACT_RUN )`
- [L2031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2031) **init_declarator** `bRun = IsSTATE ( EM_ACT_RUN )`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2032) **binary_expression** `pNetMsg->dwActState&EM_ACT_RUN`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2032) **init_declarator** `bToRun = pNetMsg->dwActState&EM_ACT_RUN`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2034) **binary_expression** `bRun != bToRun`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2034) **if_statement** `if ( bRun != bToRun )`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2037) **call_expression** `SetSTATE(EM_ACT_RUN)`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2037) **if_statement** `if ( bToRun )`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2038) **call_expression** `ReSetSTATE(EM_ACT_RUN)`
- [L2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2040) **call_expression** `GetMoveVelo ()`
- [L2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2040) **call_expression** `m_actorMove.SetMaxSpeed ( GetMoveVelo () )`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2043) **binary_expression** `pNetMsg->dwActState & EM_REQ_VISIBLENONE`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2043) **call_expression** `SetSTATE ( EM_REQ_VISIBLENONE )`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2043) **if_statement** `if ( pNetMsg->dwActState & EM_REQ_VISIBLENONE )`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2044) **call_expression** `ReSetSTATE ( EM_REQ_VISIBLENONE )`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2046) **binary_expression** `pNetMsg->dwActState & EM_REQ_VISIBLEOFF`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2046) **call_expression** `SetSTATE ( EM_REQ_VISIBLEOFF )`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2046) **if_statement** `if ( pNetMsg->dwActState & EM_REQ_VISIBLEOFF )`
- [L2047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2047) **call_expression** `ReSetSTATE ( EM_REQ_VISIBLEOFF )`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2049) **binary_expression** `pNetMsg->dwActState & EM_ACT_PEACEMODE`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2049) **call_expression** `SetSTATE ( EM_ACT_PEACEMODE )`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2049) **if_statement** `if ( pNetMsg->dwActState & EM_ACT_PEACEMODE )`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2050) **call_expression** `ReSetSTATE ( EM_ACT_PEACEMODE )`
- [L2053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2053) **binary_expression** `pNetMsg->dwActState & EM_ACT_VEHICLE_BOOSTER`
- [L2053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2053) **if_statement** `if ( pNetMsg->dwActState & EM_ACT_VEHICLE_BOOSTER )`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2054) **call_expression** `SetSTATE ( EM_ACT_VEHICLE_BOOSTER )`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2056) **call_expression** `ReSetSTATE ( EM_ACT_VEHICLE_BOOSTER )`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2058) **return_statement** `return S_OK;`


### GLCharClient::MsgGoto — [L2061–2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2061-L2084)

`HRESULT GLCharClient::MsgGoto ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2063) **if_statement** `if ( m_bPassenger )`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2063) **return_statement** `return S_FALSE;`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2064) **call_expression** `reinterpret_cast<GLMSG::SNETPC_GOTO_BRD*> ( nmg )`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2064) **init_declarator** `*pNetMsg = reinterpret_cast<GLMSG::SNETPC_GOTO_BRD*> ( nmg )`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2066) **binary_expression** `pNetMsg->dwActState&EM_ACT_RUN`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2066) **call_expression** `SetSTATE ( EM_ACT_RUN )`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2066) **if_statement** `if ( pNetMsg->dwActState&EM_ACT_RUN )`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2067) **call_expression** `ReSetSTATE ( EM_ACT_RUN )`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2069) **assignment_expression** `m_sTargetID.vPos = pNetMsg->vTarPos`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2070) **call_expression** `TurnAction ( GLAT_MOVE )`
- [L2072–2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2072-L2076) **call_expression** `m_actorMove.GotoLocation ( m_sTargetID.vPos+D3DXVECTOR3(0,+10,0), m_sTargetID.vPos+D3DXVECTOR3(0,-10,0) )`
- [L2072–2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2072-L2076) **init_declarator** `bSucceed = m_actorMove.GotoLocation ( m_sTargetID.vPos+D3DXVECTOR3(0,+10,0), m_sTargetID.vPos+D3DXVECTOR3(0,-10,0) )`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2074) **binary_expression** `m_sTargetID.vPos+D3DXVECTOR3(0,+10,0)`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2074) **call_expression** `D3DXVECTOR3(0,+10,0)`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2075) **binary_expression** `m_sTargetID.vPos+D3DXVECTOR3(0,-10,0)`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2075) **call_expression** `D3DXVECTOR3(0,-10,0)`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2078) **if_statement** `if ( bSucceed )`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2080) **call_expression** `GetMoveVelo()`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2080) **call_expression** `m_actorMove.SetMaxSpeed ( GetMoveVelo() )`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2083) **return_statement** `return S_OK;`


### GLCharClient::MsgProcess — [L2086–3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2086-L3126)

`void GLCharClient::MsgProcess ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2088) **switch_statement** `switch ( nmg->nType )`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2090) **break_statement** `break;`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2090) **call_expression** `MsgMoveState ( nmg )`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2090) **case_statement** `case NET_MSG_GCTRL_MOVESTATE_BRD`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2091) **break_statement** `break;`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2091) **call_expression** `MsgGoto ( nmg )`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2091) **case_statement** `case NET_MSG_GCTRL_GOTO_BRD`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2093) **case_statement** `case NET_MSG_GCTRL_JUMP_POS_BRD`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2095) **cast_expression** `(GLMSG::SNETPC_JUMP_POS_BRD *) nmg`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2095) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_JUMP_POS_BRD *) nmg`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2096) **assignment_expression** `m_vPos = pNetMsg->vPOS`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2097) **call_expression** `SetPosition ( m_vPos )`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2098) **if_statement** `if ( pNetMsg->bPassenger )`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2099) **assignment_expression** `m_vDir = pNetMsg->vDir`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2101) **break_statement** `break;`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2103) **case_statement** `case NET_MSG_GCTRL_PASSENGER_BRD`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2105) **cast_expression** `(GLMSG::SNET_PASSENGER_BRD*) nmg`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2105) **init_declarator** `* pNetMsg = (GLMSG::SNET_PASSENGER_BRD*) nmg`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2107) **if_statement** `if ( pNetMsg->bActive )`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2110) **assignment_expression** `m_bPassenger = TRUE`
- [L2111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2111) **assignment_expression** `m_sVehicle.m_dwDriverID = pNetMsg->dwDriverID`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2112) **call_expression** `SetSTATE(EM_ACT_PEACEMODE)`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2113) **call_expression** `UpdateSuit( )`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2114) **call_expression** `ReSelectAnimation()`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2115) **call_expression** `UPDATE_ITEM ()`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2120) **assignment_expression** `m_bPassenger = FALSE`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2121) **call_expression** `GetCurRHand()`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2121) **init_declarator** `emRHand = GetCurRHand()`
- [L2122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2122) **call_expression** `GetCurLHand()`
- [L2122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2122) **init_declarator** `emLHand = GetCurLHand()`
- [L2124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2124) **init_declarator** `* pRHAND = NULL`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2125) **init_declarator** `* pLHAND = NULL`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2127) **binary_expression** `m_CharData.m_PutOnItems[emRHand].sNativeID!=NATIVEID_NULL()`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2127) **call_expression** `NATIVEID_NULL()`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2127) **if_statement** `if ( m_CharData.m_PutOnItems[emRHand].sNativeID!=NATIVEID_NULL() )`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2128) **assignment_expression** `pRHAND = GLItemMan::GetInstance().GetItem ( m_CharData.m_PutOnItems[emRHand].sNativeID )`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2128) **call_expression** `GLItemMan::GetInstance()`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2128) **call_expression** `GLItemMan::GetInstance().GetItem ( m_CharData.m_PutOnItems[emRHand].sNativeID )`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2130) **binary_expression** `m_CharData.m_PutOnItems[emLHand].sNativeID!=NATIVEID_NULL()`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2130) **call_expression** `NATIVEID_NULL()`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2130) **if_statement** `if ( m_CharData.m_PutOnItems[emLHand].sNativeID!=NATIVEID_NULL() )`
- [L2131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2131) **assignment_expression** `pLHAND = GLItemMan::GetInstance().GetItem ( m_CharData.m_PutOnItems[emLHand].sNativeID )`
- [L2131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2131) **call_expression** `GLItemMan::GetInstance()`
- [L2131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2131) **call_expression** `GLItemMan::GetInstance().GetItem ( m_CharData.m_PutOnItems[emLHand].sNativeID )`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2133) **assignment_expression** `m_emANISUBTYPE = CHECK_ANISUB ( pRHAND, pLHAND )`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2133) **call_expression** `CHECK_ANISUB ( pRHAND, pLHAND )`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2135) **call_expression** `UpdateSuit()`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2136) **call_expression** `ReSelectAnimation()`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2137) **call_expression** `UPDATE_ITEM()`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2140) **break_statement** `break;`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2142) **case_statement** `case NET_MSG_GCTRL_ATTACK_BRD`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2144) **cast_expression** `(GLMSG::SNETPC_ATTACK_BRD *) nmg`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2144) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_ATTACK_BRD *) nmg`
- [L2147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2147) **assignment_expression** `m_sTargetID.emCrow = pNetMsg->emTarCrow`
- [L2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2148) **assignment_expression** `m_sTargetID.dwID = pNetMsg->dwTarID`
- [L2149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2149) **assignment_expression** `m_dwANISUBSELECT = pNetMsg->dwAniSel`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2150) **call_expression** `TurnAction ( GLAT_ATTACK )`
- [L2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2152) **break_statement** `break;`
- [L2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2154) **case_statement** `case NET_MSG_GCTRL_ATTACK_CANCEL_BRD`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2156) **call_expression** `IsACTION(GLAT_ATTACK)`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2156) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2156) **if_statement** `if ( IsACTION(GLAT_ATTACK) )`
- [L2158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2158) **break_statement** `break;`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2160) **case_statement** `case NET_MSG_GCTRL_ATTACK_AVOID_BRD`
- [L2162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2162) **cast_expression** `(GLMSG::SNETPC_ATTACK_AVOID_BRD *) nmg`
- [L2162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2162) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_ATTACK_AVOID_BRD *) nmg`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2164) **call_expression** `GLGaeaClient::GetInstance()`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2164) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( pNetMsg->emTarCrow, pNetMsg->dwTarID )`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2164) **init_declarator** `* pActor = GLGaeaClient::GetInstance().GetCopyActor ( pNetMsg->emTarCrow, pNetMsg->dwTarID )`
- [L2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2165) **call_expression** `pActor->ReceiveAVoid ()`
- [L2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2165) **if_statement** `if ( pActor )`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2167) **break_statement** `break;`
- [L2169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2169) **case_statement** `case NET_MSG_GCTRL_ATTACK_DAMAGE_BRD`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2171) **cast_expression** `(GLMSG::SNETPC_ATTACK_DAMAGE_BRD *) nmg`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2171) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_ATTACK_DAMAGE_BRD *) nmg`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2173) **call_expression** `GLGaeaClient::GetInstance()`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2173) **call_expression** `GLGaeaClient::GetInstance().GetCopyActor ( pNetMsg->emTarCrow, pNetMsg->dwTarID )`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2173) **init_declarator** `* pActor = GLGaeaClient::GetInstance().GetCopyActor ( pNetMsg->emTarCrow, pNetMsg->dwTarID )`
- [L2174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2174) **if_statement** `if ( pActor )`
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2177) **call_expression** `pActor->ReceiveDamage ( pNetMsg->nDamage, pNetMsg->dwDamageFlag, sACTOR )`
- [L2180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2180) **break_statement** `break;`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2182) **case_statement** `case NET_MSG_GCTRL_ACTION_BRD`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2184) **cast_expression** `(GLMSG::SNET_ACTION_BRD *)nmg`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2184) **init_declarator** `*pNetMsg = (GLMSG::SNET_ACTION_BRD *)nmg`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2185) **call_expression** `TurnAction ( pNetMsg->emAction )`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2187) **break_statement** `break;`
- [L2189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2189) **case_statement** `case NET_MSG_GCTRL_PUTON_RELEASE_BRD`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2191) **cast_expression** `(GLMSG::SNETPC_PUTON_RELEASE_BRD *)nmg`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2191) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_PUTON_RELEASE_BRD *)nmg`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2194) **assignment_expression** `m_CharData.m_PutOnItems[pNetMsg->emSlot] = SITEMCLIENT ( SNATIVEID(false) )`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2194) **call_expression** `SITEMCLIENT ( SNATIVEID(false) )`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2194) **call_expression** `SNATIVEID(false)`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2195) **call_expression** `UpdateSuit ()`
- [L2196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2196) **call_expression** `UPDATE_ITEM()`
- [L2198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2198) **call_expression** `ReSelectAnimation ()`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2201) **call_expression** `DisableSkillFact()`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2203) **break_statement** `break;`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2205) **case_statement** `case NET_MSG_GCTRL_PUTON_UPDATE_BRD`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2207) **cast_expression** `(GLMSG::SNETPC_PUTON_UPDATE_BRD *)nmg`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2207) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_PUTON_UPDATE_BRD *)nmg`
- [L2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2210) **binary_expression** `pNetMsg->emSlotRelease != SLOT_NSIZE_S_2`
- [L2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2210) **if_statement** `if ( pNetMsg->emSlotRelease != SLOT_NSIZE_S_2 )`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2211) **assignment_expression** `m_CharData.m_PutOnItems[pNetMsg->emSlotRelease] = SITEMCLIENT ( SNATIVEID(false) )`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2211) **call_expression** `SITEMCLIENT ( SNATIVEID(false) )`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2211) **call_expression** `SNATIVEID(false)`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2214) **assignment_expression** `m_CharData.m_PutOnItems[pNetMsg->emSlot] = pNetMsg->sItemClient`
- [L2215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2215) **call_expression** `UpdateSuit ()`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2216) **call_expression** `UPDATE_ITEM()`
- [L2218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2218) **call_expression** `ReSelectAnimation ()`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2221) **call_expression** `DisableSkillFact()`
- [L2223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2223) **break_statement** `break;`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2225) **case_statement** `case NET_MSG_GCTRL_PUTON_CHANGE_BRD`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2227) **cast_expression** `(GLMSG::SNETPC_PUTON_CHANGE_BRD *)nmg`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2227) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_PUTON_CHANGE_BRD *)nmg`
- [L2229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2229) **call_expression** `SetUseArmSub( pNetMsg->bUseArmSub )`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2231) **call_expression** `UpdateSuit ()`
- [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2232) **call_expression** `UPDATE_ITEM()`
- [L2234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2234) **call_expression** `ReSelectAnimation ()`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2237) **call_expression** `DisableSkillFact()`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2239) **break_statement** `break;`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2241) **case_statement** `case NET_MSG_GCTRL_REQ_LEVELUP_BRD`
- [L2244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2244) **call_expression** `D3DXMatrixTranslation ( &matEffect, m_vPos.x, m_vPos.y, m_vPos.z )`
- [L2247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2247) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L2247–2252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2247-L2252) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::strLEVELUP_EFFECT.c_str(), matEffect, &sTargetID )`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2249) **call_expression** `GLCONST_CHAR::strLEVELUP_EFFECT.c_str()`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2254) **break_statement** `break;`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2256) **case_statement** `case NET_MSG_GCTRL_REQ_SKILL_BRD`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2258) **cast_expression** `(GLMSG::SNETPC_REQ_SKILL_BRD *)nmg`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2258) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_SKILL_BRD *)nmg`
- [L2260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2260) **assignment_expression** `m_idACTIVESKILL = pNetMsg->skill_id`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2261) **assignment_expression** `m_wACTIVESKILL_LEVEL = pNetMsg->wLEVEL`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2262) **assignment_expression** `m_vTARPOS = pNetMsg->vTARPOS`
- [L2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2264) **assignment_expression** `m_wTARNUM = pNetMsg->wTARNUM`
- [L2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2265) **binary_expression** `m_wTARNUM > EMTARGET_NET`
- [L2265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2265) **if_statement** `if ( m_wTARNUM > EMTARGET_NET )`
- [L2267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2267) **break_statement** `break;`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2271) **binary_expression** `sizeof(STARID)*m_wTARNUM`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2271) **call_expression** `memcpy ( m_sTARIDS, pNetMsg->sTARIDS, sizeof(STARID)*m_wTARNUM )`
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2271) **sizeof_expression** `sizeof(STARID)`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2273) **call_expression** `TurnAction ( GLAT_SKILL )`
- [L2276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2276) **break_statement** `break;`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2278) **case_statement** `case NET_MSG_GCTRL_SKILL_CANCEL_BRD`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2280) **call_expression** `IsACTION(GLAT_SKILL)`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2280) **call_expression** `TurnAction ( GLAT_IDLE )`
- [L2280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2280) **if_statement** `if ( IsACTION(GLAT_SKILL) )`
- [L2282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2282) **break_statement** `break;`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2284) **case_statement** `case NET_MSG_GCTRL_SKILLFACT_BRD`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2286) **cast_expression** `(GLMSG::SNETPC_SKILLFACT_BRD *)nmg`
- [L2286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2286) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_SKILLFACT_BRD *)nmg`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2288) **call_expression** `m_CharData.sHP.VARIATION ( pNetMsg->nVAR_HP )`
- [L2291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2291) **binary_expression** `pNetMsg->nVAR_HP < 0`
- [L2291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2291) **if_statement** `if ( pNetMsg->nVAR_HP < 0 )`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2293) **binary_expression** `pNetMsg->dwDamageFlag & DAMAGE_TYPE_SHOCK`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2293) **call_expression** `TurnAction ( GLAT_SHOCK )`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2293) **if_statement** `if ( pNetMsg->dwDamageFlag & DAMAGE_TYPE_SHOCK )`
- [L2294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2294) **call_expression** `ReceiveSwing ()`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2296) **call_expression** `GetPosBodyHeight()`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2296) **init_declarator** `vPos = GetPosBodyHeight()`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2297) **call_expression** `CInnerInterface::GetInstance()`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2297) **call_expression** `CInnerInterface::GetInstance().SetDamage( vPos, static_cast<WORD>(-pNetMsg->nVAR_HP), pNetMsg->dwDamageFlag, UI_UNDERATTACK )`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2297) **call_expression** `static_cast<WORD>(-pNetMsg->nVAR_HP)`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2297) **unary_expression** `-pNetMsg->nVAR_HP`
- [L2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2300) **call_expression** `pNetMsg->sACTOR.GETCROW()`
- [L2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2300) **call_expression** `pNetMsg->sACTOR.GETID()`
- [L2300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2300) **init_declarator** `sACTOR(pNetMsg->sACTOR.GETCROW(),pNetMsg->sACTOR.GETID())`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2301) **assignment_expression** `sACTOR.vPos = GLGaeaClient::GetInstance().GetTargetPos ( sACTOR )`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2301) **call_expression** `GLGaeaClient::GetInstance()`
- [L2301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2301) **call_expression** `GLGaeaClient::GetInstance().GetTargetPos ( sACTOR )`
- [L2303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2303) **call_expression** `SKT_EFF_HOLDOUT ( sACTOR, pNetMsg->dwDamageFlag )`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2305) **binary_expression** `pNetMsg->dwDamageFlag & DAMAGE_TYPE_CRUSHING_BLOW`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2305) **if_statement** `if ( pNetMsg->dwDamageFlag & DAMAGE_TYPE_CRUSHING_BLOW )`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2309) **binary_expression** `sACTOR.vPos - m_vPos`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2309) **init_declarator** `vDIR = sACTOR.vPos - m_vPos`
- [L2311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2311) **init_declarator** `vDIR_ORG(1,0,0)`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2312) **call_expression** `DXGetThetaYFromDirection ( vDIR, vDIR_ORG )`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2312) **init_declarator** `fdir_y = DXGetThetaYFromDirection ( vDIR, vDIR_ORG )`
- [L2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2315) **call_expression** `D3DXMatrixRotationY ( &matTrans, fdir_y )`
- [L2316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2316) **assignment_expression** `matTrans._41 = m_vPos.x`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2317) **assignment_expression** `matTrans._42 = m_vPos.y + 10.0f`
- [L2317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2317) **binary_expression** `m_vPos.y + 10.0f`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2318) **assignment_expression** `matTrans._43 = m_vPos.z`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2321) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2321) **call_expression** `DxEffGroupPlayer::GetInstance().NewEffGroup ( GLCONST_CHAR::strCRUSHING_BLOW_EFFECT.c_str(), matTrans, &sACTOR )`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2321) **call_expression** `GLCONST_CHAR::strCRUSHING_BLOW_EFFECT.c_str()`
- [L2331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2331) **break_statement** `break;`
- [L2333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2333) **case_statement** `case NET_MSG_GCTRL_SKILLHOLD_BRD`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2335) **cast_expression** `(GLMSG::SNETPC_SKILLHOLD_BRD *)nmg`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2335) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_SKILLHOLD_BRD *)nmg`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2338) **binary_expression** `pNetMsg->skill_id != SNATIVEID(false)`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2338) **call_expression** `SNATIVEID(false)`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2338) **if_statement** `if ( pNetMsg->skill_id != SNATIVEID(false) )`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2340) **call_expression** `RECEIVE_SKILLFACT ( pNetMsg->skill_id, pNetMsg->wLEVEL, pNetMsg->wSELSLOT, pNetMsg->wCasterCrow, pNetMsg->dwCasterID )`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2341) **call_expression** `FACTEFF::NewSkillFactEffect ( STARGETID(CROW_PC,m_dwGaeaID,m_vPos), m_pSkinChar, pNetMsg->skill_id, m_matTrans, m_vDir )`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2341) **call_expression** `STARGETID(CROW_PC,m_dwGaeaID,m_vPos)`
- [L2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2344) **break_statement** `break;`
- [L2346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2346) **case_statement** `case NET_MSG_GCTRL_SKILLHOLD_RS_BRD`
- [L2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2348) **cast_expression** `(GLMSG::SNETPC_SKILLHOLD_RS_BRD *)nmg`
- [L2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2348) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_SKILLHOLD_RS_BRD *)nmg`
- [L2352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2352) **binary_expression** `i<SKILLFACT_SIZE`
- [L2352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2352) **for_statement** `for ( int i=0; i<SKILLFACT_SIZE; ++i )`
- [L2352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2352) **init_declarator** `i=0`
- [L2352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2352) **update_expression** `++i`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2354) **if_statement** `if ( pNetMsg->bRESET[i] )`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2356) **call_expression** `FACTEFF::DeleteSkillFactEffect ( STARGETID(CROW_PC,m_dwGaeaID,m_vPos), m_pSkinChar, m_sSKILLFACT[i].sNATIVEID )`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2356) **call_expression** `STARGETID(CROW_PC,m_dwGaeaID,m_vPos)`
- [L2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2358) **call_expression** `DISABLESKEFF(i)`
- [L2362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2362) **break_statement** `break;`
- [L2364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2364) **case_statement** `case NET_MSG_GCTRL_STATEBLOW_BRD`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2366) **cast_expression** `(GLMSG::SNETPC_STATEBLOW_BRD *)nmg`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2366) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_STATEBLOW_BRD *)nmg`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2368) **binary_expression** `pNetMsg->emBLOW <= EMBLOW_SINGLE`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2368) **if_statement** `if ( pNetMsg->emBLOW <= EMBLOW_SINGLE )`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2369) **call_expression** `FACTEFF::DeleteBlowSingleEffect ( STARGETID(CROW_PC,m_dwGaeaID,m_vPos), m_pSkinChar, m_sSTATEBLOWS )`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2369) **call_expression** `STARGETID(CROW_PC,m_dwGaeaID,m_vPos)`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2371) **init_declarator** `*pSTATEBLOW = NULL`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2372) **assignment_expression** `pSTATEBLOW = &m_sSTATEBLOWS[0]`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2372) **binary_expression** `pNetMsg->emBLOW <= EMBLOW_SINGLE`
- [L2372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2372) **if_statement** `if ( pNetMsg->emBLOW <= EMBLOW_SINGLE )`
- [L2373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2373) **assignment_expression** `pSTATEBLOW = &m_sSTATEBLOWS[pNetMsg->emBLOW-EMBLOW_SINGLE]`
- [L2373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2373) **binary_expression** `pNetMsg->emBLOW-EMBLOW_SINGLE`
- [L2375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2375) **assignment_expression** `pSTATEBLOW->emBLOW = pNetMsg->emBLOW`
- [L2376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2376) **assignment_expression** `pSTATEBLOW->fAGE = pNetMsg->fAGE`
- [L2377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2377) **assignment_expression** `pSTATEBLOW->fSTATE_VAR1 = pNetMsg->fSTATE_VAR1`
- [L2378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2378) **assignment_expression** `pSTATEBLOW->fSTATE_VAR2 = pNetMsg->fSTATE_VAR2`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2381) **call_expression** `FACTEFF::NewBlowEffect ( STARGETID(CROW_PC,m_dwGaeaID,m_vPos), m_pSkinChar, pSTATEBLOW->emBLOW, m_matTrans, m_vDir )`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2381) **call_expression** `STARGETID(CROW_PC,m_dwGaeaID,m_vPos)`
- [L2383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2383) **break_statement** `break;`
- [L2385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2385) **case_statement** `case NET_MSG_GCTRL_CURESTATEBLOW_BRD`
- [L2387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2387) **cast_expression** `(GLMSG::SNETPC_CURESTATEBLOW_BRD *)nmg`
- [L2387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2387) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_CURESTATEBLOW_BRD *)nmg`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2389) **binary_expression** `i<EMBLOW_MULTI`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2389) **for_statement** `for ( int i=0; i<EMBLOW_MULTI; ++i )`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2389) **init_declarator** `i=0`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2389) **update_expression** `++i`
- [L2391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2391) **init_declarator** `emBLOW = m_sSTATEBLOWS[i].emBLOW`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2393) **binary_expression** `emBLOW==EMBLOW_NONE`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2393) **continue_statement** `continue;`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2393) **if_statement** `if ( emBLOW==EMBLOW_NONE )`
- [L2395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2395) **call_expression** `STATE_TO_DISORDER(emBLOW)`
- [L2395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2395) **init_declarator** `emDIS = STATE_TO_DISORDER(emBLOW)`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2396) **binary_expression** `pNetMsg->dwCUREFLAG&emDIS`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2396) **continue_statement** `continue;`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2396) **if_statement** `if ( !(pNetMsg->dwCUREFLAG&emDIS) )`
- [L2396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2396) **unary_expression** `!(pNetMsg->dwCUREFLAG&emDIS)`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2398) **call_expression** `DISABLEBLOW(i)`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2399) **call_expression** `FACTEFF::DeleteBlowEffect ( STARGETID(CROW_PC,m_dwGaeaID,m_vPos), m_pSkinChar, emBLOW )`
- [L2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2399) **call_expression** `STARGETID(CROW_PC,m_dwGaeaID,m_vPos)`
- [L2402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2402) **break_statement** `break;`
- [L2404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2404) **case_statement** `case NET_MSG_GCTRL_PUSHPULL_BRD`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2406) **cast_expression** `(GLMSG::SNET_PUSHPULL_BRD *)nmg`
- [L2406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2406) **init_declarator** `*pNetMsg = (GLMSG::SNET_PUSHPULL_BRD *)nmg`
- [L2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2407) **init_declarator** `&vMovePos = pNetMsg->vMovePos`
- [L2411–2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2411-L2415) **call_expression** `m_actorMove.GotoLocation ( D3DXVECTOR3(vMovePos.x,vMovePos.y+5,vMovePos.z), D3DXVECTOR3(vMovePos.x,vMovePos.y-5,vMovePos.z) )`
- [L2411–2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2411-L2415) **init_declarator** `bSucceed = m_actorMove.GotoLocation ( D3DXVECTOR3(vMovePos.x,vMovePos.y+5,vMovePos.z), D3DXVECTOR3(vMovePos.x,vMovePos.y-5,vMovePos.z) )`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2413) **binary_expression** `vMovePos.y+5`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2413) **call_expression** `D3DXVECTOR3(vMovePos.x,vMovePos.y+5,vMovePos.z)`
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2414) **binary_expression** `vMovePos.y-5`
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2414) **call_expression** `D3DXVECTOR3(vMovePos.x,vMovePos.y-5,vMovePos.z)`
- [L2417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2417) **if_statement** `if ( bSucceed )`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2421) **assignment_expression** `m_sTargetID.vPos = vMovePos`
- [L2424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2424) **assignment_expression** `m_wActionAnim = pNetMsg->wActionAnim`
- [L2426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2426) **if_statement** `if ( pNetMsg->bSkillDash )`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2429) **call_expression** `TurnAction ( GLAT_SKILLDASH )`
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2431) **if_statement** `if ( pNetMsg->bSkillMove )`
- [L2434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2434) **call_expression** `TurnAction ( GLAT_SKILLMOVE )`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2436) **call_expression** `TurnAction ( GLAT_PUSHPULL )`
- [L2442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2442) **call_expression** `m_actorMove.SetMaxSpeed ( pNetMsg->fSpeed )`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2445) **binary_expression** `pNetMsg->bSkillMove && vMovePos.x != FLT_MAX`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2445) **binary_expression** `pNetMsg->bSkillMove && vMovePos.x != FLT_MAX && vMovePos.y != FLT_MAX`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2445) **binary_expression** `pNetMsg->bSkillMove && vMovePos.x != FLT_MAX && vMovePos.y != FLT_MAX && vMovePos.z != FLT_MAX`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2445) **binary_expression** `vMovePos.x != FLT_MAX`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2445) **binary_expression** `vMovePos.y != FLT_MAX`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2445) **binary_expression** `vMovePos.z != FLT_MAX`
- [L2445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2445) **if_statement** `if ( pNetMsg->bSkillMove && vMovePos.x != FLT_MAX && vMovePos.y != FLT_MAX && vMovePos.z != FLT_MAX )`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2447) **binary_expression** `m_vPos - vMovePos`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2447) **init_declarator** `vNewDirection = m_vPos - vMovePos`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2448) **assignment_expression** `vNewDirection = vMovePos - m_vPos`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2448) **binary_expression** `vMovePos - m_vPos`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2448) **if_statement** `if ( pNetMsg->bReverseDir )`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2449) **call_expression** `DxIsMinVector(vNewDirection,0.2f)`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2449) **if_statement** `if ( !DxIsMinVector(vNewDirection,0.2f) )`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2449) **unary_expression** `!DxIsMinVector(vNewDirection,0.2f)`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2451) **call_expression** `D3DXVec3Normalize ( &vNewDirection, &vNewDirection )`
- [L2452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2452) **assignment_expression** `m_vDir = vNewDirection`
- [L2457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2457) **break_statement** `break;`
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2459) **case_statement** `case NET_MSG_GCTRL_LANDEFFECT`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2461) **cast_expression** `( GLMSG::SNETPC_LANDEFFECT* ) nmg`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2461) **init_declarator** `* pNetMsg = ( GLMSG::SNETPC_LANDEFFECT* ) nmg`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2462) **call_expression** `memcpy( m_sLandEffect, pNetMsg->sLandEffect, sizeof(m_sLandEffect) )`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2462) **sizeof_expression** `sizeof(m_sLandEffect)`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2464) **break_statement** `break;`
- [L2467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2467) **case_statement** `case NET_MSG_GCTRL_CONFRONT_END2_CLT_BRD`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2469) **cast_expression** `(GLMSG::SNETPC_CONFRONT_END2_CLT_BRD *)nmg`
- [L2469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2469) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_CONFRONT_END2_CLT_BRD *)nmg`
- [L2471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2471) **switch_statement** `switch ( pNetMsg->emEND )`
- [L2473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2473) **case_statement** `case EMCONFRONT_END_WIN`
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2474) **call_expression** `SetSTATE(EM_ACT_CONFT_WIN)`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2475) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2476) **break_statement** `break;`
- [L2478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2478) **case_statement** `case EMCONFRONT_END_LOSS`
- [L2479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2479) **call_expression** `ReSetSTATE(EM_ACT_CONFT_WIN)`
- [L2480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2480) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2481) **break_statement** `break;`
- [L2483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2483) **case_statement** `case EMCONFRONT_END_NOTWIN`
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2484) **call_expression** `ReSetSTATE(EM_ACT_CONFT_WIN)`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2485) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2486) **break_statement** `break;`
- [L2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2488) **case_statement** `case EMCONFRONT_END_TIME`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2489) **call_expression** `ReSetSTATE(EM_ACT_CONFT_WIN)`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2490) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2491) **break_statement** `break;`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2493) **case_statement** `case EMCONFRONT_END_DISWIN`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2494) **call_expression** `SetSTATE(EM_ACT_CONFT_WIN)`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2495) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2496) **break_statement** `break;`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2498) **case_statement** `case EMCONFRONT_END_DISLOSS`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2499) **call_expression** `ReSetSTATE(EM_ACT_CONFT_WIN)`
- [L2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2500) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2501) **break_statement** `break;`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2503) **case_statement** `case EMCONFRONT_END_PWIN`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2504) **call_expression** `SetSTATE(EM_ACT_CONFT_WIN)`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2505) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2506) **break_statement** `break;`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2508) **case_statement** `case EMCONFRONT_END_PLOSS`
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2509) **call_expression** `ReSetSTATE(EM_ACT_CONFT_WIN)`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2510) **call_expression** `TurnAction ( GLAT_CONFT_END )`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2511) **break_statement** `break;`
- [L2514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2514) **break_statement** `break;`
- [L2516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2516) **case_statement** `case NET_MSG_GCTRL_UPDATE_BRIGHT_BRD`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2518) **cast_expression** `(GLMSG::SNETPC_UPDATE_BRIGHT_BRD *)nmg`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2518) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_UPDATE_BRIGHT_BRD *)nmg`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2519) **assignment_expression** `m_CharData.nBright = pNetMsg->nBright`
- [L2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2521) **break_statement** `break;`
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2523) **case_statement** `case NET_MSG_GCTRL_UPDATE_STATE_BRD`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2525) **cast_expression** `(GLMSG::SNETPC_UPDATE_STATE_BRD *)nmg`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2525) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_UPDATE_STATE_BRD *)nmg`
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2526) **assignment_expression** `m_CharData.sHP = pNetMsg->sHP`
- [L2530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2530) **break_statement** `break;`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2532) **case_statement** `case NET_MSG_GCTRL_UPDATE_FLAGS`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2534) **cast_expression** `(GLMSG::SNETPC_UPDATE_FLAGS_BRD *)nmg`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2534) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_UPDATE_FLAGS_BRD *)nmg`
- [L2535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2535) **assignment_expression** `m_CharData.dwFLAGS = pNetMsg->dwFLAGS`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2537) **break_statement** `break;`
- [L2539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2539) **case_statement** `case NET_MSG_GCTRL_PARTY_BRD`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2541) **cast_expression** `(GLMSG::SNET_PARTY_BRD *)nmg`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2541) **init_declarator** `*pNetMsg = (GLMSG::SNET_PARTY_BRD *)nmg`
- [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2542) **assignment_expression** `m_CharData.dwParty = pNetMsg->dwPartyID`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2543) **assignment_expression** `m_CharData.dwPMasterID = pNetMsg->dwPMasterID`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2545) **break_statement** `break;`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2547) **case_statement** `case NET_MSG_GCTRL_UPDATE_PASSIVE_BRD`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2549) **cast_expression** `(GLMSG::SNETPC_UPDATE_PASSIVE_BRD *)nmg`
- [L2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2549) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_UPDATE_PASSIVE_BRD *)nmg`
- [L2550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2550) **assignment_expression** `m_CharData.sPASSIVE_SKILL = pNetMsg->sSKILL_DATA`
- [L2552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2552) **break_statement** `break;`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2554) **case_statement** `case NET_MSG_GCTRL_POSITIONCHK_BRD`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2556) **cast_expression** `(GLMSG::SNET_POSITIONCHK_BRD *)nmg`
- [L2556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2556) **init_declarator** `*pNetNsg = (GLMSG::SNET_POSITIONCHK_BRD *)nmg`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2557) **assignment_expression** `m_vServerPos = pNetNsg->vPOS`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2559) **break_statement** `break;`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2561) **case_statement** `case NET_MSG_GCTRL_PMARKET_OPEN_BRD`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2563) **cast_expression** `(GLMSG::SNETPC_PMARKET_OPEN_BRD *)nmg`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2563) **init_declarator** `*pNetNsg = (GLMSG::SNETPC_PMARKET_OPEN_BRD *)nmg`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2565) **call_expression** `m_sPMarket.SetTITLE ( pNetNsg->szPMarketTitle )`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2566) **call_expression** `m_sPMarket.DoMarketOpen()`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2568) **break_statement** `break;`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2570) **case_statement** `case NET_MSG_GCTRL_PMARKET_CLOSE_BRD`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2572) **cast_expression** `(GLMSG::SNETPC_PMARKET_CLOSE_BRD *)nmg`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2572) **init_declarator** `*pNetNsg = (GLMSG::SNETPC_PMARKET_CLOSE_BRD *)nmg`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2574) **call_expression** `m_sPMarket.DoMarketClose()`
- [L2576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2576) **break_statement** `break;`
- [L2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2578) **case_statement** `case NET_MSG_GCTRL_PMARKET_ITEM_UPDATE_BRD`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2580) **cast_expression** `(GLMSG::SNETPC_PMARKET_ITEM_UPDATE_BRD *) nmg`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2580) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_PMARKET_ITEM_UPDATE_BRD *) nmg`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2582) **call_expression** `m_sPMarket.GetItem ( pNetMsg->sSALEPOS )`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2582) **init_declarator** `*pSALEITEM = m_sPMarket.GetItem ( pNetMsg->sSALEPOS )`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2583) **if_statement** `if ( pSALEITEM )`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2585) **assignment_expression** `pSALEITEM->bSOLD = pNetMsg->bSOLD`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2586) **assignment_expression** `pSALEITEM->dwNUMBER = pNetMsg->dwNUMBER`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2587) **assignment_expression** `pSALEITEM->sITEMCUSTOM.wTurnNum = (WORD) pNetMsg->dwNUMBER`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2587) **cast_expression** `(WORD) pNetMsg->dwNUMBER`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2589) **call_expression** `m_sPMarket.GetInven()`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2589) **call_expression** `m_sPMarket.GetInven().GetItem(pNetMsg->sSALEPOS.wMainID,pNetMsg->sSALEPOS.wSubID)`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2589) **init_declarator** `*pINVENITEM = m_sPMarket.GetInven().GetItem(pNetMsg->sSALEPOS.wMainID,pNetMsg->sSALEPOS.wSubID)`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2590) **if_statement** `if ( pINVENITEM )`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2592) **assignment_expression** `pINVENITEM->sItemCustom.wTurnNum = (WORD) pNetMsg->dwNUMBER`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2592) **cast_expression** `(WORD) pNetMsg->dwNUMBER`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2596) **break_statement** `break;`
- [L2598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2598) **case_statement** `case NET_MSG_GCTRL_PMARKET_ITEM_INFO_BRD`
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2600) **cast_expression** `(GLMSG::SNETPC_PMARKET_ITEM_INFO_BRD *)nmg`
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2600) **init_declarator** `*pNetNsg = (GLMSG::SNETPC_PMARKET_ITEM_INFO_BRD *)nmg`
- [L2603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2603) **assignment_expression** `sINVENITEM.sItemCustom = pNetNsg->sITEMCUSTOM`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2604) **assignment_expression** `sINVENITEM.wPosX = pNetNsg->sINVENPOS.wMainID`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2605) **assignment_expression** `sINVENITEM.wPosY = pNetNsg->sINVENPOS.wSubID`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2606) **call_expression** `m_sPMarket.RegItem ( sINVENITEM, pNetNsg->llPRICE, pNetNsg->dwNUMBER, pNetNsg->sSALEPOS )`
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2607) **call_expression** `m_sPMarket.SetSaleState ( pNetNsg->sSALEPOS, pNetNsg->dwNUMBER, pNetNsg->bSOLD )`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2609) **break_statement** `break;`
- [L2611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2611) **case_statement** `case NET_MSG_GCTRL_CLUB_INFO_BRD`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2613) **cast_expression** `(GLMSG::SNET_CLUB_INFO_BRD *)nmg`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2613) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_INFO_BRD *)nmg`
- [L2615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2615) **assignment_expression** `m_CharData.dwGuild = pNetMsg->dwClubID`
- [L2616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2616) **assignment_expression** `m_CharData.dwGuildMarkVer = pNetMsg->dwMarkVer`
- [L2618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2618) **call_expression** `StringCchCopy ( m_CharData.szNick, CHAR_SZNAME, pNetMsg->szNickName )`
- [L2622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2622) **call_expression** `GLGaeaClient::GetInstance()`
- [L2622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2622) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L2622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2622) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->ReqClubMarkInfo ( m_CharData.dwGuild, m_CharData.dwGuildMarkVer )`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2624) **break_statement** `break;`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2626) **case_statement** `case NET_MSG_GCTRL_CLUB_INFO_MARK_BRD`
- [L2628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2628) **cast_expression** `(GLMSG::SNET_CLUB_INFO_MARK_BRD *)nmg`
- [L2628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2628) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_INFO_MARK_BRD *)nmg`
- [L2630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2630) **assignment_expression** `m_CharData.dwGuildMarkVer = pNetMsg->dwMarkVer`
- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2633) **call_expression** `GLGaeaClient::GetInstance()`
- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2633) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2633) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->ReqClubMarkInfo ( m_CharData.dwGuild, m_CharData.dwGuildMarkVer )`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2635) **break_statement** `break;`
- [L2637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2637) **case_statement** `case NET_MSG_GCTRL_CLUB_INFO_NICK_BRD`
- [L2639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2639) **cast_expression** `(GLMSG::SNET_CLUB_INFO_NICK_BRD *)nmg`
- [L2639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2639) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_INFO_NICK_BRD *)nmg`
- [L2640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2640) **call_expression** `StringCchCopy ( m_CharData.szNick, CHAR_SZNAME, pNetMsg->szNickName )`
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2642) **break_statement** `break;`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2644) **case_statement** `case NET_MSG_GCTRL_CLUB_DEL_BRD`
- [L2646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2646) **assignment_expression** `m_CharData.dwGuild = CLUB_NULL`
- [L2647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2647) **assignment_expression** `m_CharData.dwGuildMarkVer = 0`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2648) **call_expression** `StringCchCopy ( m_CharData.szNick, CHAR_SZNAME, "<string>" )`
- [L2650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2650) **break_statement** `break;`
- [L2651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2651) **case_statement** `case NET_MSG_GCTRL_CLUB_AUTHORITY_BRD`
- [L2653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2653) **cast_expression** `(GLMSG::SNET_CLUB_AUTHORITY_BRD *)nmg`
- [L2653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2653) **init_declarator** `*pNetMsg = (GLMSG::SNET_CLUB_AUTHORITY_BRD *)nmg`
- [L2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2654) **assignment_expression** `m_CharData.dwGuildMaster = pNetMsg->dwCharID`
- [L2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2656) **break_statement** `break;`
- [L2657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2657) **case_statement** `case NET_MSG_GCTRL_INVEN_HAIR_CHANGE_BRD`
- [L2659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.cpp#L2659) **cast_expression** `(GLMSG::SNETPC_INVEN_HAIR_CHANGE_BRD *)nmg`
