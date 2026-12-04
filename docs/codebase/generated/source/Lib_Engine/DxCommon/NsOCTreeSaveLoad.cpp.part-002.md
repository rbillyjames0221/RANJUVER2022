# RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp — part 2

[Back to file index](NsOCTreeSaveLoad.cpp.md)

- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L927) **call_expression** `DxTexEffMan::GetInstance()`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L927) **call_expression** `DxTexEffMan::GetInstance().AdaptToDxFrame( dwTypeID, pd3dDevice, NULL )`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L928) **call_expression** `pTexEffBase->LoadPSF( pd3dDevice, SFile )`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L929) **assignment_expression** `pTexEffBase->m_pNext = m_pTexEffList`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L930) **assignment_expression** `m_pTexEffList = pTexEffBase`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L933) **binary_expression** `dwVer==0x0101`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L933) **if_statement** `if( dwVer==0x0101 )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L935) **binary_expression** `SFile >> m_dwFlag`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L936) **binary_expression** `SFile >> m_szTexName`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L939) **binary_expression** `SFile >> dwSize`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L944) **binary_expression** `i<dwSize`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L944) **for_statement** `for( DWORD i=0; i<dwSize; ++i )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L944) **init_declarator** `i=0`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L944) **update_expression** `++i`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L946) **binary_expression** `SFile >> dwTypeID`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L948) **assignment_expression** `pTexEffBase = DxTexEffMan::GetInstance().AdaptToDxFrame( dwTypeID, pd3dDevice, NULL )`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L948) **call_expression** `DxTexEffMan::GetInstance()`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L948) **call_expression** `DxTexEffMan::GetInstance().AdaptToDxFrame( dwTypeID, pd3dDevice, NULL )`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L949) **call_expression** `pTexEffBase->LoadPSF( pd3dDevice, SFile )`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L950) **assignment_expression** `pTexEffBase->m_pNext = m_pTexEffList`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L951) **assignment_expression** `m_pTexEffList = pTexEffBase`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L954) **binary_expression** `dwVer==0x0100`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L954) **if_statement** `if( dwVer==0x0100 )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L956) **binary_expression** `SFile >> m_szTexName`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L960) **call_expression** `CDebugSet::ErrorVersion( "<string>", SFile.GetFileName(), dwVer )`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L960) **call_expression** `SFile.GetFileName()`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L961) **call_expression** `SFile.GetfTell()`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L961) **init_declarator** `dwCur = SFile.GetfTell()`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L962) **binary_expression** `dwCur+dwBufferSize`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L962) **call_expression** `SFile.SetOffSet( dwCur+dwBufferSize )`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L967) **binary_expression** `SFile >> bExist`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L968) **if_statement** `if ( bExist )`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L970) **assignment_expression** `m_pAABBOctree = new DxAABBOctree`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L970) **new_expression** `new DxAABBOctree`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L971) **call_expression** `m_pAABBOctree->Load( pd3dDevice, SFile, bDynamicLoad, bPiece )`


### DxSingleTexMesh::Load_VER100 — [L978–989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L978-L989)

`void DxSingleTexMesh::Load_VER100 ( const LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L980) **call_expression** `CleanUp()`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L984) **assignment_expression** `m_pAABBOctree = new DxAABBOctree`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L984) **new_expression** `new DxAABBOctree`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L985) **call_expression** `m_pAABBOctree->Load_VER100 ( pd3dDevice, SFile, szName )`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L987) **assignment_expression** `m_szTexName = szName.c_str()`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L987) **call_expression** `szName.c_str()`


### DxSingleTexMesh::Load_EP9 — [L991–1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L991-L1011)

`void DxSingleTexMesh::Load_EP9 ( const LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, const BOOL bDynamicLoad, BOOL bPiece )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L996) **binary_expression** `SFile >> dwSize`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1002) **binary_expression** `i<dwSize`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1002) **for_statement** `for( DWORD i=0; i<dwSize; ++i )`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1002) **init_declarator** `i=0`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1002) **update_expression** `++i`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1004) **binary_expression** `SFile >> dwTypeID`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1006) **assignment_expression** `pTexEffBase = DxTexEffMan::GetInstance().AdaptToDxFrame( dwTypeID, pd3dDevice, NULL )`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1006) **call_expression** `DxTexEffMan::GetInstance()`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1006) **call_expression** `DxTexEffMan::GetInstance().AdaptToDxFrame( dwTypeID, pd3dDevice, NULL )`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1007) **call_expression** `pTexEffBase->LoadPSF( pd3dDevice, SFile )`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1008) **assignment_expression** `pTexEffBase->m_pNext = m_pTexEffList`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1009) **assignment_expression** `m_pTexEffList = pTexEffBase`


### OneTimeSceneInit — [L1020–1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1020-L1022)

`void OneTimeSceneInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CleanUp — [L1024–1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1024-L1026)

`void CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IsDynamicLoad — [L1028–1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1028-L1031)

`BOOL IsDynamicLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1030) **return_statement** `return g_bDynamicLoad;`


### EnableDynamicLoad — [L1033–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1033-L1036)

`void EnableDynamicLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1035) **assignment_expression** `g_bDynamicLoad = TRUE`


### IsFaceFront — [L1038–1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1038-L1049)

`BOOL IsFaceFront ( BYTE* pSrc, const D3DXPLANE& sPlane, const UINT nSIZE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1042) **binary_expression** `i<3`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1042) **for_statement** `for ( DWORD i=0; i<3; ++i )`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1042) **init_declarator** `i=0`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1042) **update_expression** `++i`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1044) **assignment_expression** `pVecter = (D3DXVECTOR3*)( pSrc + nSIZE*i )`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1044) **binary_expression** `nSIZE*i`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1044) **binary_expression** `pSrc + nSIZE*i`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1044) **cast_expression** `(D3DXVECTOR3*)( pSrc + nSIZE*i )`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1045) **assignment_expression** `fResult = D3DXPlaneDotCoord ( &sPlane, pVecter )`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1045) **call_expression** `D3DXPlaneDotCoord ( &sPlane, pVecter )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1046) **binary_expression** `fResult >= 0.f`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1046) **if_statement** `if ( fResult >= 0.f )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1046) **return_statement** `return TRUE;`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1048) **return_statement** `return FALSE;`


### DivideFace — [L1051–1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1051-L1095)

`void DivideFace ( BYTE* pSrc, BYTE* pLeft, BYTE* pRight, DWORD dwFace, DWORD& dwLeft, DWORD& dwRight, const D3DXPLANE& sPlane, const UINT nSIZE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1055) **binary_expression** `i<dwFace`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1055) **for_statement** `for ( DWORD i=0; i<dwFace; ++i )`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1055) **init_declarator** `i=0`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1055) **update_expression** `++i`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1058) **binary_expression** `nSIZE*i`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1058) **binary_expression** `nSIZE*i*3`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1058) **call_expression** `IsFaceFront ( &pSrc[nSIZE*i*3], sPlane, nSIZE )`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1058) **if_statement** `if ( IsFaceFront ( &pSrc[nSIZE*i*3], sPlane, nSIZE ) )`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1060) **assignment_expression** `pDest = (D3DXVECTOR3*)( pLeft + nSIZE*(dwLeft*3+0) )`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1060) **binary_expression** `dwLeft*3`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1060) **binary_expression** `dwLeft*3+0`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1060) **binary_expression** `nSIZE*(dwLeft*3+0)`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1060) **binary_expression** `pLeft + nSIZE*(dwLeft*3+0)`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1060) **cast_expression** `(D3DXVECTOR3*)( pLeft + nSIZE*(dwLeft*3+0) )`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1061) **assignment_expression** `pVecter = (D3DXVECTOR3*)( pSrc + nSIZE*(i*3+0) )`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1061) **binary_expression** `i*3`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1061) **binary_expression** `i*3+0`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1061) **binary_expression** `nSIZE*(i*3+0)`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1061) **binary_expression** `pSrc + nSIZE*(i*3+0)`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1061) **cast_expression** `(D3DXVECTOR3*)( pSrc + nSIZE*(i*3+0) )`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1062) **assignment_expression** `*pDest = *pVecter`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1064) **assignment_expression** `pDest = (D3DXVECTOR3*)( pLeft + nSIZE*(dwLeft*3+1) )`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1064) **binary_expression** `dwLeft*3`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1064) **binary_expression** `dwLeft*3+1`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1064) **binary_expression** `nSIZE*(dwLeft*3+1)`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1064) **binary_expression** `pLeft + nSIZE*(dwLeft*3+1)`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1064) **cast_expression** `(D3DXVECTOR3*)( pLeft + nSIZE*(dwLeft*3+1) )`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1065) **assignment_expression** `pVecter = (D3DXVECTOR3*)( pSrc + nSIZE*(i*3+1) )`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1065) **binary_expression** `i*3`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1065) **binary_expression** `i*3+1`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1065) **binary_expression** `nSIZE*(i*3+1)`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1065) **binary_expression** `pSrc + nSIZE*(i*3+1)`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1065) **cast_expression** `(D3DXVECTOR3*)( pSrc + nSIZE*(i*3+1) )`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1066) **assignment_expression** `*pDest = *pVecter`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1068) **assignment_expression** `pDest = (D3DXVECTOR3*)( pLeft + nSIZE*(dwLeft*3+2) )`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1068) **binary_expression** `dwLeft*3`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1068) **binary_expression** `dwLeft*3+2`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1068) **binary_expression** `nSIZE*(dwLeft*3+2)`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1068) **binary_expression** `pLeft + nSIZE*(dwLeft*3+2)`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1068) **cast_expression** `(D3DXVECTOR3*)( pLeft + nSIZE*(dwLeft*3+2) )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1069) **assignment_expression** `pVecter = (D3DXVECTOR3*)( pSrc + nSIZE*(i*3+2) )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1069) **binary_expression** `i*3`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1069) **binary_expression** `i*3+2`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1069) **binary_expression** `nSIZE*(i*3+2)`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1069) **binary_expression** `pSrc + nSIZE*(i*3+2)`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1069) **cast_expression** `(D3DXVECTOR3*)( pSrc + nSIZE*(i*3+2) )`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1070) **assignment_expression** `*pDest = *pVecter`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1072) **binary_expression** `(nSIZE*3)*dwLeft`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1072) **binary_expression** `(nSIZE*3)*i`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1072) **binary_expression** `nSIZE*3`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1072) **binary_expression** `pLeft + (nSIZE*3)*dwLeft`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1072) **binary_expression** `pSrc + (nSIZE*3)*i`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1072) **call_expression** `memcpy ( pLeft + (nSIZE*3)*dwLeft, pSrc + (nSIZE*3)*i, nSIZE*3 )`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1074) **update_expression** `++dwLeft`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1078) **assignment_expression** `pDest = (D3DXVECTOR3*)( pRight + nSIZE*(dwRight*3+0) )`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1078) **binary_expression** `dwRight*3`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1078) **binary_expression** `dwRight*3+0`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1078) **binary_expression** `nSIZE*(dwRight*3+0)`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1078) **binary_expression** `pRight + nSIZE*(dwRight*3+0)`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1078) **cast_expression** `(D3DXVECTOR3*)( pRight + nSIZE*(dwRight*3+0) )`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1079) **assignment_expression** `pVecter = (D3DXVECTOR3*)( pSrc + nSIZE*(i*3+0) )`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1079) **binary_expression** `i*3`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1079) **binary_expression** `i*3+0`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1079) **binary_expression** `nSIZE*(i*3+0)`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1079) **binary_expression** `pSrc + nSIZE*(i*3+0)`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1079) **cast_expression** `(D3DXVECTOR3*)( pSrc + nSIZE*(i*3+0) )`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1080) **assignment_expression** `*pDest = *pVecter`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1082) **assignment_expression** `pDest = (D3DXVECTOR3*)( pRight + nSIZE*(dwRight*3+1) )`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1082) **binary_expression** `dwRight*3`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1082) **binary_expression** `dwRight*3+1`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1082) **binary_expression** `nSIZE*(dwRight*3+1)`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1082) **binary_expression** `pRight + nSIZE*(dwRight*3+1)`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1082) **cast_expression** `(D3DXVECTOR3*)( pRight + nSIZE*(dwRight*3+1) )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1083) **assignment_expression** `pVecter = (D3DXVECTOR3*)( pSrc + nSIZE*(i*3+1) )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1083) **binary_expression** `i*3`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1083) **binary_expression** `i*3+1`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1083) **binary_expression** `nSIZE*(i*3+1)`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1083) **binary_expression** `pSrc + nSIZE*(i*3+1)`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1083) **cast_expression** `(D3DXVECTOR3*)( pSrc + nSIZE*(i*3+1) )`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1084) **assignment_expression** `*pDest = *pVecter`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1086) **assignment_expression** `pDest = (D3DXVECTOR3*)( pRight + nSIZE*(dwRight*3+2) )`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1086) **binary_expression** `dwRight*3`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1086) **binary_expression** `dwRight*3+2`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1086) **binary_expression** `nSIZE*(dwRight*3+2)`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1086) **binary_expression** `pRight + nSIZE*(dwRight*3+2)`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1086) **cast_expression** `(D3DXVECTOR3*)( pRight + nSIZE*(dwRight*3+2) )`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1087) **assignment_expression** `pVecter = (D3DXVECTOR3*)( pSrc + nSIZE*(i*3+2) )`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1087) **binary_expression** `i*3`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1087) **binary_expression** `i*3+2`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1087) **binary_expression** `nSIZE*(i*3+2)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1087) **binary_expression** `pSrc + nSIZE*(i*3+2)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1087) **cast_expression** `(D3DXVECTOR3*)( pSrc + nSIZE*(i*3+2) )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1088) **assignment_expression** `*pDest = *pVecter`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1090) **binary_expression** `(nSIZE*3)*dwRight`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1090) **binary_expression** `(nSIZE*3)*i`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1090) **binary_expression** `nSIZE*3`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1090) **binary_expression** `pRight + (nSIZE*3)*dwRight`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1090) **binary_expression** `pSrc + (nSIZE*3)*i`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1090) **call_expression** `memcpy ( pRight + (nSIZE*3)*dwRight, pSrc + (nSIZE*3)*i, nSIZE*3 )`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1092) **update_expression** `++dwRight`


### MakeOctree1 — [L1100–1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1100-L1237)

`void MakeOctree1 ( POBJOCTREE& pTree, const UINT nSIZE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1103) **binary_expression** `pTree->vMax.x - pTree->vMin.x`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1103) **init_declarator** `fDisX = pTree->vMax.x - pTree->vMin.x`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1104) **binary_expression** `pTree->vMax.y - pTree->vMin.y`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1104) **init_declarator** `fDisY = pTree->vMax.y - pTree->vMin.y`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1105) **binary_expression** `pTree->vMax.z - pTree->vMin.z`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1105) **init_declarator** `fDisZ = pTree->vMax.z - pTree->vMin.z`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **binary_expression** `(fDisX<DISMAX) && (fDisY<DISMAX)`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **binary_expression** `(fDisX<DISMAX) && (fDisY<DISMAX) && (fDisZ<DISMAX)`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **binary_expression** `(fDisX<DISMAX) && (fDisY<DISMAX) && (fDisZ<DISMAX) && (pTree->dwFace<FACEMAX)`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **binary_expression** `fDisX<DISMAX`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **binary_expression** `fDisY<DISMAX`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **binary_expression** `fDisZ<DISMAX`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **binary_expression** `pTree->dwFace<FACEMAX`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1107) **if_statement** `if ( (fDisX<DISMAX) && (fDisY<DISMAX) && (fDisZ<DISMAX) && (pTree->dwFace<FACEMAX) )`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1109) **return_statement** `return;`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1113) **init_declarator** `dwLeftFace = 0`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1114) **init_declarator** `dwRightFace = 0`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1115) **binary_expression** `nSIZE*pTree->dwFace`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1115) **binary_expression** `nSIZE*pTree->dwFace*3`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1115) **init_declarator** `* pLeftVertex = new BYTE[nSIZE*pTree->dwFace*3]`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1115) **new_expression** `new BYTE[nSIZE*pTree->dwFace*3]`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1116) **binary_expression** `nSIZE*pTree->dwFace`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1116) **binary_expression** `nSIZE*pTree->dwFace*3`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1116) **init_declarator** `* pRightVertex = new BYTE[nSIZE*pTree->dwFace*3]`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1116) **new_expression** `new BYTE[nSIZE*pTree->dwFace*3]`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1119) **init_declarator** `vCenter = pTree->vMin`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1120) **assignment_expression** `vCenter.x += (fDisX*0.5f)`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1120) **binary_expression** `fDisX*0.5f`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1121) **assignment_expression** `vCenter.y += (fDisY*0.5f)`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1121) **binary_expression** `fDisY*0.5f`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1122) **assignment_expression** `vCenter.z += (fDisZ*0.5f)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1122) **binary_expression** `fDisZ*0.5f`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1123) **binary_expression** `(fDisX>fDisY) && (fDisX>fDisZ)`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1123) **binary_expression** `fDisX>fDisY`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1123) **binary_expression** `fDisX>fDisZ`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1123) **if_statement** `if ( (fDisX>fDisY) && (fDisX>fDisZ) ) // X 길다.`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1125) **init_declarator** `v0 = vCenter`
- [L1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1126) **init_declarator** `v1 = vCenter`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1127) **init_declarator** `v2 = vCenter`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1128) **assignment_expression** `v1.z += 1.f`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1129) **assignment_expression** `v2.y += 1.f`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1130) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1132) **binary_expression** `fDisZ>fDisY`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1132) **if_statement** `if (fDisZ>fDisY) // Z 길다.`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1134) **init_declarator** `v0 = vCenter`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1135) **init_declarator** `v1 = vCenter`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1136) **init_declarator** `v2 = vCenter`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1137) **assignment_expression** `v1.x += 1.f`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1138) **assignment_expression** `v2.y += 1.f`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1139) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1143) **init_declarator** `v0 = vCenter`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1144) **init_declarator** `v1 = vCenter`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1145) **init_declarator** `v2 = vCenter`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1146) **assignment_expression** `v1.x += 1.f`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1147) **assignment_expression** `v2.z += 1.f`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1148) **call_expression** `D3DXPlaneFromPoints ( &sPlane, &v0, &v1, &v2 )`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1151) **call_expression** `DivideFace ( pTree->pVertex, pLeftVertex, pRightVertex, pTree->dwFace, dwLeftFace, dwRightFace, sPlane, nSIZE )`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1154) **binary_expression** `!dwLeftFace \|\| !dwRightFace`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1154) **if_statement** `if( !dwLeftFace \|\| !dwRightFace )`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1154) **unary_expression** `!dwLeftFace`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1154) **unary_expression** `!dwRightFace`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1156) **binary_expression** `pTree->dwFace>=FACEMAX`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1156) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK )`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1156) **if_statement** `if( pTree->dwFace>=FACEMAX )`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1159) **call_expression** `SAFE_DELETE_ARRAY ( pLeftVertex )`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1160) **call_expression** `SAFE_DELETE_ARRAY ( pRightVertex )`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1161) **return_statement** `return;`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1165) **call_expression** `SAFE_DELETE_ARRAY ( pTree->pVertex )`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1166) **assignment_expression** `pTree->dwFace = 0`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1169) **if_statement** `if ( dwLeftFace )`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1171) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1171) **init_declarator** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1171) **unary_expression** `-FLT_MAX`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1172) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1172) **init_declarator** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1173) **binary_expression** `dwLeftFace*3`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1173) **binary_expression** `i<dwLeftFace*3`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1173) **for_statement** `for ( DWORD i=0; i<dwLeftFace*3; ++i )`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1173) **init_declarator** `i=0`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1173) **update_expression** `++i`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1175) **binary_expression** `nSIZE*i`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1175) **binary_expression** `pLeftVertex + nSIZE*i`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1175) **cast_expression** `(D3DXVECTOR3*)( pLeftVertex + nSIZE*i )`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1175) **init_declarator** `*pVecter = (D3DXVECTOR3*)( pLeftVertex + nSIZE*i )`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1177) **assignment_expression** `vMax.x = pVecter->x`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1177) **binary_expression** `vMax.x < pVecter->x`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1177) **if_statement** `if ( vMax.x < pVecter->x )`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1178) **assignment_expression** `vMax.y = pVecter->y`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1178) **binary_expression** `vMax.y < pVecter->y`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1178) **if_statement** `if ( vMax.y < pVecter->y )`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1179) **assignment_expression** `vMax.z = pVecter->z`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1179) **binary_expression** `vMax.z < pVecter->z`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1179) **if_statement** `if ( vMax.z < pVecter->z )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1181) **assignment_expression** `vMin.x = pVecter->x`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1181) **binary_expression** `vMin.x > pVecter->x`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1181) **if_statement** `if ( vMin.x > pVecter->x )`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1182) **assignment_expression** `vMin.y = pVecter->y`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1182) **binary_expression** `vMin.y > pVecter->y`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1182) **if_statement** `if ( vMin.y > pVecter->y )`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1183) **assignment_expression** `vMin.z = pVecter->z`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1183) **binary_expression** `vMin.z > pVecter->z`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1183) **if_statement** `if ( vMin.z > pVecter->z )`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1187) **assignment_expression** `vMax += D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1187) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1188) **assignment_expression** `vMin -= D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1188) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1190) **assignment_expression** `pTree->pLeftChild = new OBJOCTree`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1190) **new_expression** `new OBJOCTree`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1191) **assignment_expression** `pTree->pLeftChild->vMax = vMax`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1192) **assignment_expression** `pTree->pLeftChild->vMin = vMin`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1193) **assignment_expression** `pTree->pLeftChild->pVertex = pLeftVertex`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1194) **assignment_expression** `pTree->pLeftChild->dwFace = dwLeftFace`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1196) **call_expression** `MakeOctree1 ( pTree->pLeftChild, nSIZE )`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1200) **call_expression** `SAFE_DELETE_ARRAY ( pLeftVertex )`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1204) **if_statement** `if ( dwRightFace )`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1206) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1206) **init_declarator** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1206) **unary_expression** `-FLT_MAX`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1207) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1207) **init_declarator** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1208) **binary_expression** `dwRightFace*3`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1208) **binary_expression** `i<dwRightFace*3`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1208) **for_statement** `for ( DWORD i=0; i<dwRightFace*3; ++i )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1208) **init_declarator** `i=0`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1208) **update_expression** `++i`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1210) **binary_expression** `nSIZE*i`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1210) **binary_expression** `pRightVertex + nSIZE*i`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1210) **cast_expression** `(D3DXVECTOR3*)( pRightVertex + nSIZE*i )`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1210) **init_declarator** `*pVecter = (D3DXVECTOR3*)( pRightVertex + nSIZE*i )`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1212) **assignment_expression** `vMax.x = pVecter->x`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1212) **binary_expression** `vMax.x < pVecter->x`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1212) **if_statement** `if ( vMax.x < pVecter->x )`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1213) **assignment_expression** `vMax.y = pVecter->y`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1213) **binary_expression** `vMax.y < pVecter->y`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1213) **if_statement** `if ( vMax.y < pVecter->y )`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1214) **assignment_expression** `vMax.z = pVecter->z`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1214) **binary_expression** `vMax.z < pVecter->z`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1214) **if_statement** `if ( vMax.z < pVecter->z )`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1216) **assignment_expression** `vMin.x = pVecter->x`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1216) **binary_expression** `vMin.x > pVecter->x`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1216) **if_statement** `if ( vMin.x > pVecter->x )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1217) **assignment_expression** `vMin.y = pVecter->y`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1217) **binary_expression** `vMin.y > pVecter->y`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1217) **if_statement** `if ( vMin.y > pVecter->y )`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1218) **assignment_expression** `vMin.z = pVecter->z`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1218) **binary_expression** `vMin.z > pVecter->z`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1218) **if_statement** `if ( vMin.z > pVecter->z )`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1222) **assignment_expression** `vMax += D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1222) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1223) **assignment_expression** `vMin -= D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1223) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1225) **assignment_expression** `pTree->pRightChild = new OBJOCTree`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1225) **new_expression** `new OBJOCTree`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1226) **assignment_expression** `pTree->pRightChild->vMax = vMax`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1227) **assignment_expression** `pTree->pRightChild->vMin = vMin`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1228) **assignment_expression** `pTree->pRightChild->pVertex = pRightVertex`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1229) **assignment_expression** `pTree->pRightChild->dwFace = dwRightFace`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1231) **call_expression** `MakeOctree1 ( pTree->pRightChild, nSIZE )`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1235) **call_expression** `SAFE_DELETE_ARRAY ( pRightVertex )`


### MakeOctree — [L1239–1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1239-L1272)

`void MakeOctree ( POBJOCTREE& pTree, BYTE* pVertex, const DWORD dwFace, float fDisMAX, DWORD dwFaceMAX, const UINT nSIZE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1241) **assignment_expression** `DISMAX = fDisMAX`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1242) **assignment_expression** `FACEMAX = dwFaceMAX`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1244) **call_expression** `D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1244) **init_declarator** `vMax = D3DXVECTOR3 ( -FLT_MAX, -FLT_MAX, -FLT_MAX )`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1244) **unary_expression** `-FLT_MAX`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1245) **call_expression** `D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1245) **init_declarator** `vMin = D3DXVECTOR3 ( FLT_MAX, FLT_MAX, FLT_MAX )`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1247) **binary_expression** `dwFace*3`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1247) **binary_expression** `i<dwFace*3`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1247) **for_statement** `for ( DWORD i=0; i<dwFace*3; ++i )`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1247) **init_declarator** `i=0`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1247) **update_expression** `++i`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1249) **binary_expression** `nSIZE*i`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1249) **binary_expression** `pVertex + nSIZE*i`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1249) **cast_expression** `(D3DXVECTOR3*)( pVertex + nSIZE*i )`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1249) **init_declarator** `*pVecter = (D3DXVECTOR3*)( pVertex + nSIZE*i )`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1251) **assignment_expression** `vMax.x = pVecter->x`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1251) **binary_expression** `vMax.x < pVecter->x`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1251) **if_statement** `if ( vMax.x < pVecter->x )`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1252) **assignment_expression** `vMax.y = pVecter->y`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1252) **binary_expression** `vMax.y < pVecter->y`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1252) **if_statement** `if ( vMax.y < pVecter->y )`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1253) **assignment_expression** `vMax.z = pVecter->z`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1253) **binary_expression** `vMax.z < pVecter->z`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1253) **if_statement** `if ( vMax.z < pVecter->z )`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1255) **assignment_expression** `vMin.x = pVecter->x`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1255) **binary_expression** `vMin.x > pVecter->x`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1255) **if_statement** `if ( vMin.x > pVecter->x )`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1256) **assignment_expression** `vMin.y = pVecter->y`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1256) **binary_expression** `vMin.y > pVecter->y`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1256) **if_statement** `if ( vMin.y > pVecter->y )`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1257) **assignment_expression** `vMin.z = pVecter->z`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1257) **binary_expression** `vMin.z > pVecter->z`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1257) **if_statement** `if ( vMin.z > pVecter->z )`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1261) **assignment_expression** `vMax += D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1261) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1262) **assignment_expression** `vMin -= D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1262) **call_expression** `D3DXVECTOR3( 0.0001f, 0.0001f, 0.0001f )`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1264) **assignment_expression** `pTree = new OBJOCTree`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1264) **new_expression** `new OBJOCTree`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1265) **assignment_expression** `pTree->vMax = vMax`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1266) **assignment_expression** `pTree->vMin = vMin`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1267) **assignment_expression** `pTree->pVertex = new BYTE[nSIZE*dwFace*3]`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1267) **binary_expression** `nSIZE*dwFace`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1267) **binary_expression** `nSIZE*dwFace*3`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1267) **new_expression** `new BYTE[nSIZE*dwFace*3]`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1268) **binary_expression** `nSIZE*dwFace`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1268) **binary_expression** `nSIZE*dwFace*3`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1268) **call_expression** `memcpy ( pTree->pVertex, pVertex, nSIZE*dwFace*3 )`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1269) **assignment_expression** `pTree->dwFace = dwFace`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1271) **call_expression** `MakeOctree1 ( pTree, nSIZE )`


### MakeOcMesh — [L1277–1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1277-L1310)

`void MakeOcMesh ( const LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree, const DWORD dwFVF )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1279) **if_statement** `if ( pTree->pVertex )`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1281) **call_expression** `SAFE_RELEASE ( pTree->pOcMesh )`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1282) **binary_expression** `pTree->dwFace*3`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1282) **call_expression** `D3DXCreateMeshFVF ( pTree->dwFace, pTree->dwFace*3, D3DXMESH_MANAGED, dwFVF, pd3dDevice, &pTree->pOcMesh )`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1283) **if_statement** `if ( !pTree->pOcMesh )`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1283) **return_statement** `return;`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1283) **unary_expression** `!pTree->pOcMesh`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1285) **if_statement** `if ( !pTree->pVertex )`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1285) **return_statement** `return;`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1285) **unary_expression** `!pTree->pVertex`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1287) **call_expression** `D3DXGetFVFVertexSize ( dwFVF )`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1287) **init_declarator** `nSIZE = D3DXGetFVFVertexSize ( dwFVF )`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1290) **call_expression** `pTree->pOcMesh->LockVertexBuffer ( 0L, (VOID**)&pBuffer )`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1290) **cast_expression** `(VOID**)&pBuffer`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1291) **binary_expression** `nSIZE*pTree->dwFace`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1291) **binary_expression** `nSIZE*pTree->dwFace*3`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1291) **call_expression** `memcpy ( pBuffer, pTree->pVertex, nSIZE*pTree->dwFace*3 )`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1292) **call_expression** `pTree->pOcMesh->UnlockVertexBuffer()`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1295) **call_expression** `pTree->pOcMesh->LockIndexBuffer ( 0L, (VOID**)&pIndices )`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1295) **cast_expression** `(VOID**)&pIndices`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1296) **binary_expression** `i<pTree->dwFace*3`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1296) **binary_expression** `pTree->dwFace*3`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1296) **for_statement** `for ( DWORD i=0; i<pTree->dwFace*3; ++i )`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1296) **init_declarator** `i=0`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1296) **update_expression** `++i`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1298) **assignment_expression** `pIndices[i] = (WORD)i`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1298) **cast_expression** `(WORD)i`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1300) **call_expression** `pTree->pOcMesh->UnlockIndexBuffer()`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1302) **call_expression** `SAFE_DELETE_ARRAY ( pTree->pVertex )`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1305) **return_statement** `return;`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1308) **call_expression** `MakeOcMesh ( pd3dDevice, pTree->pLeftChild, dwFVF )`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1308) **if_statement** `if ( pTree->pLeftChild )`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1309) **call_expression** `MakeOcMesh ( pd3dDevice, pTree->pRightChild, dwFVF )`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1309) **if_statement** `if ( pTree->pRightChild )`


### MakeOptimizeMesh — [L1315–1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1315-L1326)

`void MakeOptimizeMesh ( const LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1317) **if_statement** `if ( pTree->pOcMesh )`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1320) **call_expression** `NSOPTIMIZEMESH::MakeOptimizeMesh( pd3dDevice, pTree->pOcMesh )`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1321) **return_statement** `return;`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1324) **call_expression** `MakeOptimizeMesh ( pd3dDevice, pTree->pLeftChild )`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1324) **if_statement** `if ( pTree->pLeftChild )`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1325) **call_expression** `MakeOptimizeMesh ( pd3dDevice, pTree->pRightChild )`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1325) **if_statement** `if ( pTree->pRightChild )`


### MakeCollisionData2 — [L1330–1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1330-L1368)

`void MakeCollisionData2 ( LPD3DXMESH pMesh, PDXAABBNODE& pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1332) **call_expression** `pMesh->GetNumFaces()`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1332) **init_declarator** `dwFaceNUM = pMesh->GetNumFaces()`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1334) **init_declarator** `*pLockIndices=NULL`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1335) **init_declarator** `pbLockPoints = NULL`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1336) **call_expression** `pMesh->LockIndexBuffer( 0L, (VOID**)&pLockIndices )`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1336) **cast_expression** `(VOID**)&pLockIndices`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1337) **call_expression** `pMesh->LockVertexBuffer( 0L, (VOID**)&pbLockPoints )`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1337) **cast_expression** `(VOID**)&pbLockPoints`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1340) **assignment_expression** `pFaces = new WORD[dwFaceNUM]`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1340) **new_expression** `new WORD[dwFaceNUM]`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1341) **binary_expression** `pFaces == NULL`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1341) **if_statement** `if ( pFaces == NULL )`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1341) **return_statement** `return;`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1343) **binary_expression** `i<dwFaceNUM`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1343) **for_statement** `for ( WORD i=0; i<dwFaceNUM; i++ )`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1343) **init_declarator** `i=0`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1343) **update_expression** `i++`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1344) **assignment_expression** `pFaces[i] = i`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1347) **call_expression** `D3DXMatrixIdentity ( &matComb )`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1350) **call_expression** `COLLISION::GetSizeNode ( matComb, pLockIndices, pbLockPoints, pMesh->GetFVF(), pFaces, dwFaceNUM, vMax, vMin )`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1350) **call_expression** `pMesh->GetFVF()`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1352) **init_declarator** `*pNode = new DxAABBNode`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1352) **new_expression** `new DxAABBNode`
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1353) **assignment_expression** `pNode->fMaxX = vMax.x`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1354) **assignment_expression** `pNode->fMaxY = vMax.y`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1355) **assignment_expression** `pNode->fMaxZ = vMax.z`
- [L1356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1356) **assignment_expression** `pNode->fMinX = vMin.x`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1357) **assignment_expression** `pNode->fMinY = vMin.y`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1358) **assignment_expression** `pNode->fMinZ = vMin.z`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1360) **call_expression** `COLLISION::MakeAABBNode ( pNode, matComb, pLockIndices, pbLockPoints, pMesh->GetFVF(), pFaces, dwFaceNUM, vMax, vMin )`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1360) **call_expression** `pMesh->GetFVF()`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1362) **assignment_expression** `pTree = pNode`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1364) **call_expression** `pMesh->UnlockIndexBuffer()`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1365) **call_expression** `pMesh->UnlockVertexBuffer()`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1367) **call_expression** `SAFE_DELETE_ARRAY( pFaces )`


### MakeCollisionData — [L1370–1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1370-L1382)

`void MakeCollisionData ( const LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1372) **if_statement** `if( !pTree )`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1372) **return_statement** `return;`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1372) **unary_expression** `!pTree`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1374) **if_statement** `if ( pTree->pOcMesh )`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1376) **call_expression** `MakeCollisionData2 ( pTree->pOcMesh, pTree->pCollsionTREE )`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1377) **return_statement** `return;`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1380) **call_expression** `MakeCollisionData ( pd3dDevice, pTree->pLeftChild )`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1380) **if_statement** `if ( pTree->pLeftChild )`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1381) **call_expression** `MakeCollisionData ( pd3dDevice, pTree->pRightChild )`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1381) **if_statement** `if ( pTree->pRightChild )`


### MakeVBIBAndDelMesh — [L1386–1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1386-L1426)

`void MakeVBIBAndDelMesh( const LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1388) **if_statement** `if( !pTree )`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1388) **return_statement** `return;`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1388) **unary_expression** `!pTree`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1392) **if_statement** `if( pTree->pOcMesh )`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1395) **call_expression** `pTree->pOcMesh->GetFVF()`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1395) **init_declarator** `dwFVF = pTree->pOcMesh->GetFVF()`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1396) **call_expression** `pTree->pOcMesh->GetNumVertices()`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1396) **init_declarator** `dwVert = pTree->pOcMesh->GetNumVertices()`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1397) **call_expression** `pTree->pOcMesh->GetNumFaces()`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1397) **init_declarator** `dwFaces = pTree->pOcMesh->GetNumFaces()`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1400) **call_expression** `pTree->CreateBASE( pd3dDevice, dwVert, dwFaces )`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1404) **call_expression** `pTree->pOcMesh->LockVertexBuffer( 0L, (VOID**)&pVertices )`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1404) **cast_expression** `(VOID**)&pVertices`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1405) **call_expression** `pTree->CreateVertSrc( pVertices, dwFVF, dwVert )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1406) **call_expression** `pTree->CreateNormalColor( pVertices, dwFVF, dwVert )`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1409) **call_expression** `pTree->CopyVertSrcToVB( pVertices, pTree->m_pVertSrc, pTree->m_pVB, dwVert )`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1410) **call_expression** `pTree->pOcMesh->UnlockVertexBuffer()`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1414) **call_expression** `pTree->pOcMesh->LockIndexBuffer( 0L, (VOID**)&pIndexSRC )`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1414) **cast_expression** `(VOID**)&pIndexSRC`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1415) **call_expression** `pTree->CopyMeshToIB( pIndexSRC, pTree->m_pIB, dwFaces )`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1416) **call_expression** `pTree->pOcMesh->UnlockIndexBuffer()`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1419) **call_expression** `SAFE_RELEASE( pTree->pOcMesh )`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1421) **return_statement** `return;`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1424) **call_expression** `MakeVBIBAndDelMesh( pd3dDevice, pTree->pLeftChild )`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1424) **if_statement** `if( pTree->pLeftChild )`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1425) **call_expression** `MakeVBIBAndDelMesh( pd3dDevice, pTree->pRightChild )`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1425) **if_statement** `if( pTree->pRightChild )`


### DeleteNormalColor — [L1428–1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1428-L1436)

`void DeleteNormalColor( OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1430) **if_statement** `if( !pTree )`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1430) **return_statement** `return;`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1430) **unary_expression** `!pTree`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1432) **call_expression** `SAFE_DELETE_ARRAY( pTree->m_pColor )`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1434) **call_expression** `DeleteNormalColor( pTree->pLeftChild )`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1434) **if_statement** `if( pTree->pLeftChild )`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1435) **call_expression** `DeleteNormalColor( pTree->pRightChild )`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1435) **if_statement** `if( pTree->pRightChild )`


### CovertPieceSetting — [L1438–1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1438-L1446)

`void CovertPieceSetting( LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1440) **if_statement** `if( !pTree )`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1440) **return_statement** `return;`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1440) **unary_expression** `!pTree`
- [L1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1442) **call_expression** `pTree->CovertPieceSetting( pd3dDevice )`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1444) **call_expression** `CovertPieceSetting( pd3dDevice, pTree->pLeftChild )`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1444) **if_statement** `if( pTree->pLeftChild )`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1445) **call_expression** `CovertPieceSetting( pd3dDevice, pTree->pRightChild )`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1445) **if_statement** `if( pTree->pRightChild )`


### MakeLoadCheckOK — [L1449–1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1449-L1455)

`void MakeLoadCheckOK( OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1451) **assignment_expression** `pTree->m_bLoad = TRUE`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1453) **call_expression** `MakeLoadCheckOK( pTree->pLeftChild )`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1453) **if_statement** `if ( pTree->pLeftChild )`
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1454) **call_expression** `MakeLoadCheckOK( pTree->pRightChild )`
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1454) **if_statement** `if ( pTree->pRightChild )`


### InsertColorList — [L1460–1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1460-L1468)

`void InsertColorList( OBJOCTree* pTree, LOADINGDATALIST &listColorData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1462) **if_statement** `if( !pTree )`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1462) **return_statement** `return;`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1462) **unary_expression** `!pTree`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1464) **call_expression** `pTree->InsertColorList( listColorData )`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1466) **call_expression** `InsertColorList( pTree->pLeftChild, listColorData )`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1467) **call_expression** `InsertColorList( pTree->pRightChild, listColorData )`


### RenderOctree — [L1473–1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1473-L1488)

`void RenderOctree ( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1475) **if_statement** `if ( !pTree )`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1475) **return_statement** `return;`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1475) **unary_expression** `!pTree`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1477) **call_expression** `COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin )`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1477) **if_statement** `if ( !COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin ) )`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1477) **return_statement** `return;`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1477) **unary_expression** `!COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin )`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1479) **call_expression** `pTree->IsLoad()`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1479) **if_statement** `if ( pTree->IsLoad() )`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1482) **call_expression** `pTree->DrawEff( pd3dDevice )`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1483) **return_statement** `return;`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1486) **call_expression** `RenderOctree ( pd3dDevice, sCV, pTree->pLeftChild )`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1486) **if_statement** `if ( pTree->pLeftChild )`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1487) **call_expression** `RenderOctree ( pd3dDevice, sCV, pTree->pRightChild )`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1487) **if_statement** `if ( pTree->pRightChild )`


### RenderOctree_FlowUV — [L1490–1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1490-L1505)

`void RenderOctree_FlowUV( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, OBJOCTree* pTree, DxTexEffFlowUV* pEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1492) **if_statement** `if ( !pTree )`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1492) **return_statement** `return;`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1492) **unary_expression** `!pTree`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1494) **call_expression** `COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1494) **if_statement** `if ( !COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin ) )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1494) **return_statement** `return;`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1494) **unary_expression** `!COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin )`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1496) **call_expression** `pTree->IsLoad()`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1496) **if_statement** `if ( pTree->IsLoad() )`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1498) **call_expression** `pd3dDevice->SetIndices ( pTree->m_pIB )`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1499) **call_expression** `pEff->Render( pd3dDevice, pTree->m_dwVert, pTree->m_dwFace, pTree->m_pVertSrc )`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1500) **return_statement** `return;`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1503) **call_expression** `RenderOctree_FlowUV( pd3dDevice, sCV, pTree->pLeftChild, pEff )`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1503) **if_statement** `if ( pTree->pLeftChild )`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1504) **call_expression** `RenderOctree_FlowUV( pd3dDevice, sCV, pTree->pRightChild, pEff )`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1504) **if_statement** `if ( pTree->pRightChild )`


### RenderOctree_Rotate — [L1507–1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1507-L1522)

`void RenderOctree_Rotate( const LPDIRECT3DDEVICEQ pd3dDevice, const CLIPVOLUME &sCV, OBJOCTree* pTree, DxTexEffRotate* pEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1509) **if_statement** `if ( !pTree )`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1509) **return_statement** `return;`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1509) **unary_expression** `!pTree`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1511) **call_expression** `COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin )`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1511) **if_statement** `if ( !COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin ) )`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1511) **return_statement** `return;`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1511) **unary_expression** `!COLLISION::IsCollisionVolume ( sCV, pTree->vMax, pTree->vMin )`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1513) **call_expression** `pTree->IsLoad()`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1513) **if_statement** `if ( pTree->IsLoad() )`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1515) **call_expression** `pd3dDevice->SetIndices ( pTree->m_pIB )`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1516) **call_expression** `pEff->Render( pd3dDevice, pTree->m_dwVert, pTree->m_dwFace, pTree->m_pVertSrc )`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1517) **return_statement** `return;`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1520) **call_expression** `RenderOctree_Rotate( pd3dDevice, sCV, pTree->pLeftChild, pEff )`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1520) **if_statement** `if ( pTree->pLeftChild )`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1521) **call_expression** `RenderOctree_Rotate( pd3dDevice, sCV, pTree->pRightChild, pEff )`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1521) **if_statement** `if ( pTree->pRightChild )`


### RenderList — [L1524–1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1524-L1536)

`void RenderList ( const LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1526) **if_statement** `if ( !pTree )`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1526) **return_statement** `return;`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1526) **unary_expression** `!pTree`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1528) **call_expression** `pTree->IsLoad()`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1528) **if_statement** `if ( pTree->IsLoad() )`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1530) **call_expression** `pTree->DrawEff( pd3dDevice )`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1531) **return_statement** `return;`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1534) **call_expression** `RenderList( pd3dDevice, pTree->pLeftChild )`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1534) **if_statement** `if ( pTree->pLeftChild )`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1535) **call_expression** `RenderList( pd3dDevice, pTree->pRightChild )`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1535) **if_statement** `if ( pTree->pRightChild )`


### RenderList_FlowUV — [L1538–1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1538-L1551)

`void RenderList_FlowUV( const LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree, DxTexEffFlowUV* pEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1540) **if_statement** `if ( !pTree )`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1540) **return_statement** `return;`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1540) **unary_expression** `!pTree`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1542) **call_expression** `pTree->IsLoad()`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1542) **if_statement** `if ( pTree->IsLoad() )`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1544) **call_expression** `pd3dDevice->SetIndices ( pTree->m_pIB )`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1545) **call_expression** `pEff->Render( pd3dDevice, pTree->m_dwVert, pTree->m_dwFace, pTree->m_pVertSrc )`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1546) **return_statement** `return;`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1549) **call_expression** `RenderList_FlowUV( pd3dDevice, pTree->pLeftChild, pEff )`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1549) **if_statement** `if ( pTree->pLeftChild )`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1550) **call_expression** `RenderList_FlowUV( pd3dDevice, pTree->pRightChild, pEff )`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1550) **if_statement** `if ( pTree->pRightChild )`


### RenderList_Rotate — [L1553–1566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1553-L1566)

`void RenderList_Rotate( const LPDIRECT3DDEVICEQ pd3dDevice, OBJOCTree* pTree, DxTexEffRotate* pEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1555) **if_statement** `if ( !pTree )`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1555) **return_statement** `return;`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1555) **unary_expression** `!pTree`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1557) **call_expression** `pTree->IsLoad()`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1557) **if_statement** `if ( pTree->IsLoad() )`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1559) **call_expression** `pd3dDevice->SetIndices ( pTree->m_pIB )`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1560) **call_expression** `pEff->Render( pd3dDevice, pTree->m_dwVert, pTree->m_dwFace, pTree->m_pVertSrc )`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1561) **return_statement** `return;`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1564) **call_expression** `RenderList_Rotate( pd3dDevice, pTree->pLeftChild, pEff )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1564) **if_statement** `if ( pTree->pLeftChild )`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1565) **call_expression** `RenderList_Rotate( pd3dDevice, pTree->pRightChild, pEff )`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1565) **if_statement** `if ( pTree->pRightChild )`


### IsCollision — [L1571–1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1571-L1632)

`void IsCollision ( DxAABBNode *pAABBCur, OBJOCTree* pTree, const D3DXVECTOR3 &vStart, D3DXVECTOR3 &vEnd, D3DXVECTOR3 &vCollision, D3DXVECTOR3 &vNormal, BOOL& bColl, const BOOL bFrontColl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1574) **init_declarator** `vNewP1=vStart`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1574) **init_declarator** `vNewP2=vEnd`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1576) **call_expression** `pAABBCur->IsCollision(vNewP1,vNewP2)`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1576) **if_statement** `if ( pAABBCur->IsCollision(vNewP1,vNewP2) )`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1578) **binary_expression** `pAABBCur->dwFace != AABB_NONINDEX`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1578) **if_statement** `if ( pAABBCur->dwFace != AABB_NONINDEX)`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1585) **assignment_expression** `pbDataVB = (PBYTE)pTree->m_pVertSrc`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1585) **cast_expression** `(PBYTE)pTree->m_pVertSrc`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1586) **call_expression** `FAILED( pTree->m_pIB->Lock( 0, 0, (VOID**)&pwIndexB, D3DLOCK_READONLY ) )`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1586) **call_expression** `pTree->m_pIB->Lock( 0, 0, (VOID**)&pwIndexB, D3DLOCK_READONLY )`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1586) **cast_expression** `(VOID**)&pwIndexB`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1586) **if_statement** `if( FAILED( pTree->m_pIB->Lock( 0, 0, (VOID**)&pwIndexB, D3DLOCK_READONLY ) ) )`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1589) **return_statement** `return;`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1592) **init_declarator** `fvfsize = sizeof(VERTEXNORCOLORTEX)`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1592) **sizeof_expression** `sizeof(VERTEXNORCOLORTEX)`
- [L1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1593) **binary_expression** `pAABBCur->dwFace*3`
- [L1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1593) **binary_expression** `pwIndexB + pAABBCur->dwFace*3`
- [L1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1593) **init_declarator** `pwIndex = pwIndexB + pAABBCur->dwFace*3`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1594) **binary_expression** `fvfsize*(*(pwIndex))`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1594) **binary_expression** `pbDataVB+fvfsize*(*(pwIndex))`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1594) **cast_expression** `(D3DXVECTOR3*) (pbDataVB+fvfsize*(*(pwIndex)))`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1594) **init_declarator** `pvT0 = (D3DXVECTOR3*) (pbDataVB+fvfsize*(*(pwIndex)))`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1595) **binary_expression** `fvfsize*(*(pwIndex+1))`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1595) **binary_expression** `pbDataVB+fvfsize*(*(pwIndex+1))`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1595) **binary_expression** `pwIndex+1`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1595) **cast_expression** `(D3DXVECTOR3*) (pbDataVB+fvfsize*(*(pwIndex+1)))`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1595) **init_declarator** `pvT1 = (D3DXVECTOR3*) (pbDataVB+fvfsize*(*(pwIndex+1)))`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1596) **binary_expression** `fvfsize*(*(pwIndex+2))`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1596) **binary_expression** `pbDataVB+fvfsize*(*(pwIndex+2))`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1596) **binary_expression** `pwIndex+2`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1596) **cast_expression** `(D3DXVECTOR3*) (pbDataVB+fvfsize*(*(pwIndex+2)))`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1596) **init_declarator** `pvT2 = (D3DXVECTOR3*) (pbDataVB+fvfsize*(*(pwIndex+2)))`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1601) **assignment_expression** `vNewP1=vStart`
- [L1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1602) **call_expression** `COLLISION::IsLineTriangleCollision( pvT0, pvT1, pvT2, &vNewP1, &vNewP2, &vNewCollision, &vNewNormal, bFrontColl )`
- [L1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1602) **if_statement** `if ( COLLISION::IsLineTriangleCollision( pvT0, pvT1, pvT2, &vNewP1, &vNewP2, &vNewCollision, &vNewNormal, bFrontColl ) )`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1604) **assignment_expression** `bColl = TRUE`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1607) **assignment_expression** `vDxVect = vStart - vNewCollision`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1607) **binary_expression** `vStart - vNewCollision`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1608) **call_expression** `D3DXVec3LengthSq ( &vDxVect )`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1608) **init_declarator** `fNewLength = D3DXVec3LengthSq ( &vDxVect )`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1610) **binary_expression** `fNewLength < g_fCOLL_LENGTH`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1610) **if_statement** `if ( fNewLength < g_fCOLL_LENGTH )`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1612) **assignment_expression** `g_fCOLL_LENGTH = fNewLength`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1613) **assignment_expression** `vCollision = vNewCollision`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1614) **assignment_expression** `vNormal = vNewNormal`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1616) **assignment_expression** `vEnd = vCollision`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1621) **call_expression** `pTree->m_pIB->Unlock()`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1625) **if_statement** `if ( pAABBCur->pLeftChild )`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1626) **call_expression** `IsCollision ( pAABBCur->pLeftChild, pTree, vStart, vEnd, vCollision, vNormal, bColl, bFrontColl )`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1628) **if_statement** `if ( pAABBCur->pRightChild )`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1629) **call_expression** `IsCollision ( pAABBCur->pRightChild, pTree, vStart, vEnd, vCollision, vNormal, bColl, bFrontColl )`


### CollisionLine2 — [L1634–1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1634-L1648)

`void CollisionLine2( OBJOCTree* pTree, const D3DXVECTOR3 &vStart, D3DXVECTOR3 &vEnd, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, BOOL& bColl, const BOOL bFrontColl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1637) **if_statement** `if ( !pTree )`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1637) **return_statement** `return;`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1637) **unary_expression** `!pTree`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1639) **call_expression** `COLLISION::IsCollisionLineToAABB( vStart, vEnd, pTree->vMax, pTree->vMin )`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1639) **if_statement** `if ( !COLLISION::IsCollisionLineToAABB( vStart, vEnd, pTree->vMax, pTree->vMin ) )`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1639) **return_statement** `return;`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1639) **unary_expression** `!COLLISION::IsCollisionLineToAABB( vStart, vEnd, pTree->vMax, pTree->vMin )`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1641) **if_statement** `if ( pTree->pCollsionTREE )`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1643) **call_expression** `IsCollision( pTree->pCollsionTREE, pTree, vStart, vEnd, vColl, vNor, bColl, bFrontColl )`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1646) **call_expression** `CollisionLine2( pTree->pLeftChild, vStart, vEnd, vColl, vNor, bColl, bFrontColl )`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1646) **if_statement** `if ( pTree->pLeftChild )`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1647) **call_expression** `CollisionLine2( pTree->pRightChild, vStart, vEnd, vColl, vNor, bColl, bFrontColl )`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1647) **if_statement** `if ( pTree->pRightChild )`


### CollisionLine — [L1650–1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1650-L1655)

`void CollisionLine ( OBJOCTree* pTree, const D3DXVECTOR3 &vStart, D3DXVECTOR3 &vEnd, D3DXVECTOR3 &vColl, D3DXVECTOR3 &vNor, BOOL& bColl, const BOOL bFrontColl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1653) **assignment_expression** `g_fCOLL_LENGTH = FLT_MAX`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1654) **call_expression** `CollisionLine2 ( pTree, vStart, vEnd, vColl, vNor, bColl, bFrontColl )`


### SaveOctree — [L1660–1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1660-L1675)

`void SaveOctree ( CSerialFile& SFile, OBJOCTree* pTree, BOOL bPiece )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1662) **if_statement** `if ( pTree )`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1664) **binary_expression** `SFile << (BOOL)TRUE`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1664) **cast_expression** `(BOOL)TRUE`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1665) **call_expression** `pTree->Save ( SFile, bPiece )`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1669) **binary_expression** `SFile << (BOOL)FALSE`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1669) **cast_expression** `(BOOL)FALSE`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1670) **return_statement** `return;`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1673) **call_expression** `SaveOctree ( SFile, pTree->pLeftChild, bPiece )`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1674) **call_expression** `SaveOctree ( SFile, pTree->pRightChild, bPiece )`


### LoadOctree — [L1677–1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1677-L1694)

`void LoadOctree ( const LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, POBJOCTREE& pTree, const BOOL bDynamicLoad, BOOL bPiece )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1679) **init_declarator** `bUse = TRUE`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1680) **binary_expression** `SFile >> bUse`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1682) **if_statement** `if ( bUse )`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1684) **assignment_expression** `pTree = new OBJOCTree`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1684) **new_expression** `new OBJOCTree`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1685) **call_expression** `pTree->Load( pd3dDevice, SFile, bDynamicLoad, bPiece )`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1689) **return_statement** `return;`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1692) **call_expression** `LoadOctree( pd3dDevice, SFile, pTree->pLeftChild, bDynamicLoad, bPiece )`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1693) **call_expression** `LoadOctree( pd3dDevice, SFile, pTree->pRightChild, bDynamicLoad, bPiece )`


### FirstLoad — [L1696–1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1696-L1706)

`void FirstLoad( const LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, OBJOCTree* pTree, const D3DXVECTOR3& vMax, const D3DXVECTOR3& vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1698) **if_statement** `if( !pTree )`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1698) **return_statement** `return;`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1698) **unary_expression** `!pTree`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1700) **call_expression** `COLLISION::IsCollisionAABBToAABB( vMax, vMin, pTree->vMax, pTree->vMin )`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1700) **if_statement** `if ( !COLLISION::IsCollisionAABBToAABB( vMax, vMin, pTree->vMax, pTree->vMin ) )`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1700) **return_statement** `return;`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1700) **unary_expression** `!COLLISION::IsCollisionAABBToAABB( vMax, vMin, pTree->vMax, pTree->vMin )`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1702) **call_expression** `pTree->DynamicLoad( pd3dDevice, SFile, FALSE )`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1704) **call_expression** `FirstLoad( pd3dDevice, SFile, pTree->pLeftChild, vMax, vMin )`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1705) **call_expression** `FirstLoad( pd3dDevice, SFile, pTree->pRightChild, vMax, vMin )`


### DynamicLoad — [L1708–1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1708-L1718)

`void DynamicLoad ( const LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, OBJOCTree* pTree, const CLIPVOLUME &sCV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1710) **if_statement** `if( !pTree )`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1710) **return_statement** `return;`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1710) **unary_expression** `!pTree`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1712) **call_expression** `COLLISION::IsCollisionVolume( sCV, pTree->vMax, pTree->vMin )`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1712) **if_statement** `if ( !COLLISION::IsCollisionVolume( sCV, pTree->vMax, pTree->vMin ) )`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1712) **return_statement** `return;`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1712) **unary_expression** `!COLLISION::IsCollisionVolume( sCV, pTree->vMax, pTree->vMin )`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1714) **call_expression** `pTree->DynamicLoad( pd3dDevice, SFile, FALSE )`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1716) **call_expression** `DynamicLoad ( pd3dDevice, SFile, pTree->pLeftChild, sCV )`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1717) **call_expression** `DynamicLoad ( pd3dDevice, SFile, pTree->pRightChild, sCV )`


### ThreadLoad — [L1720–1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1720-L1730)

`void ThreadLoad ( OBJOCTree* pTree, const CLIPVOLUME &sCV, LOADINGDATALIST &listLoadingData, CRITICAL_SECTION &CSLockLoading )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1722) **if_statement** `if( !pTree )`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1722) **return_statement** `return;`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1722) **unary_expression** `!pTree`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1724) **call_expression** `COLLISION::IsCollisionVolume( sCV, pTree->vMax, pTree->vMin )`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1724) **if_statement** `if ( !COLLISION::IsCollisionVolume( sCV, pTree->vMax, pTree->vMin ) )`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1724) **return_statement** `return;`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1724) **unary_expression** `!COLLISION::IsCollisionVolume( sCV, pTree->vMax, pTree->vMin )`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1726) **call_expression** `pTree->ThreadLoad( listLoadingData, CSLockLoading )`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1728) **call_expression** `ThreadLoad( pTree->pLeftChild, sCV, listLoadingData, CSLockLoading )`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1729) **call_expression** `ThreadLoad( pTree->pRightChild, sCV, listLoadingData, CSLockLoading )`


### LoadOctreeVER_100 — [L1732–1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1732-L1749)

`void LoadOctreeVER_100 ( const LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, POBJOCTREE& pTree )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1734) **init_declarator** `bUse = TRUE`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1735) **binary_expression** `SFile >> bUse`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1737) **if_statement** `if ( bUse )`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1739) **assignment_expression** `pTree = new OBJOCTree`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1739) **new_expression** `new OBJOCTree`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1740) **call_expression** `pTree->Load_VER100 ( pd3dDevice, SFile )`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1744) **return_statement** `return;`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1747) **call_expression** `LoadOctreeVER_100 ( pd3dDevice, SFile, pTree->pLeftChild )`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1748) **call_expression** `LoadOctreeVER_100 ( pd3dDevice, SFile, pTree->pRightChild )`


## Global, member initializer and inline expression evidence
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L718) **init_declarator** `DxAABBOctree::VERSION = 0x0100`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L786) **init_declarator** `DxSingleTexMesh::VERSION = 0x0102`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1018) **init_declarator** `g_bDynamicLoad = FALSE`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1097) **init_declarator** `DISMAX = 0.f`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1098) **init_declarator** `FACEMAX = 0`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1570) **init_declarator** `g_fCOLL_LENGTH = FLT_MAX`


## Call-name cross-reference candidates
- [`AdaptToDxFrame`](../../../symbols/69.md#sym-6992f3a9dc72d196c937f018edfee4142436b173): [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L852), [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L906), [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L927), [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L948), [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1006)
- [`BeginBlock`](../../../symbols/14.md#sym-14752cf98c654bceb6740996dae1b8f65fdfdefc): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L46), [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L724), [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L792)
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L100), [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L664), [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L739), [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L769), [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L825), [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L980)
- [`CollisionLine2`](../../../symbols/7d.md#sym-7d6f4db6a4e0567be61a1b455ea9da131588d334): [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1646), [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1647), [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1654)
- [`CopyMeshToIB`](../../../symbols/69.md#sym-6991d5e323127834567bd353ca4d6780b4bc04ac): [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1415)
- [`CopyVertSrcToVB`](../../../symbols/c6.md#sym-c67b32780631f3d16b103abd2932a437094448ac): [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L653), [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L707), [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1409)
- [`CovertPieceSetting`](../../../symbols/f1.md#sym-f1219c8be3c22a59252265102eb388add93a5812): [L1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1442), [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1444), [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1445)
- [`CreateBASE`](../../../symbols/b4.md#sym-b4387e49895aed89e9da1c999ccbb01ece397dc0): [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L593), [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L689), [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1400)
- [`CreateIndexBuffer`](../../../symbols/f1.md#sym-f10ec244bf9fc514d0f06ee6e0de2c0a7a61e4e3): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L248), [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L421)
- [`CreateNormalColor`](../../../symbols/2a.md#sym-2aaad6728d556b4896ee3619b0320023266f4d29): [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L648), [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L704), [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1406)
- [`CreateVertSrc`](../../../symbols/53.md#sym-53bd2c0586444262d46e4cb369e65a77b9b280eb): [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L645), [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L701), [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1405)
- [`CreateVertexBuffer`](../../../symbols/d3.md#sym-d3441ab8cfd63095889fe30cde36e690222b393a): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L235), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L408)
- [`D3DXCreateMeshFVF`](../../../symbols/8e.md#sym-8e3dc3503fc1024be3943a4996dc02423652db8f): [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1282)
- [`D3DXGetFVFVertexSize`](../../../symbols/7a.md#sym-7a8a42a979403037b46cb6a34febe7cd06d8dc1e): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L64), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L224), [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L381), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L383), [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L390), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L394), [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L584), [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L682), [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1287)
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1347)
- [`D3DXPlaneDotCoord`](../../../symbols/49.md#sym-49e0ceff5fb65215adaf06b7af51fd2b0017038b): [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp#L1045)
