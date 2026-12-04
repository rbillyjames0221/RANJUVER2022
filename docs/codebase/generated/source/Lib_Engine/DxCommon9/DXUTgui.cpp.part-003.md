# RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp — part 3

[Back to file index](DXUTgui.cpp.md)

### CDXUTDialog::SetBackgroundColors — [L1647–1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1647-L1653)

`void CDXUTDialog::SetBackgroundColors( D3DCOLOR colorTopLeft, D3DCOLOR colorTopRight, D3DCOLOR colorBottomLeft, D3DCOLOR colorBottomRight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1649) **assignment_expression** `m_colorTopLeft = colorTopLeft`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1650) **assignment_expression** `m_colorTopRight = colorTopRight`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1651) **assignment_expression** `m_colorBottomLeft = colorBottomLeft`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1652) **assignment_expression** `m_colorBottomRight = colorBottomRight`


### CDXUTDialog::SetNextDialog — [L1657–1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1657-L1664)

`void CDXUTDialog::SetNextDialog( CDXUTDialog* pNextDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1659) **binary_expression** `pNextDialog == NULL`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1659) **if_statement** `if( pNextDialog == NULL )`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1660) **assignment_expression** `pNextDialog = this`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1662) **assignment_expression** `m_pNextDialog = pNextDialog`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1663) **assignment_expression** `m_pNextDialog->m_pPrevDialog = this`


### CDXUTDialog::ClearFocus — [L1668–1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1668-L1677)

`void CDXUTDialog::ClearFocus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1670) **if_statement** `if( s_pControlFocus )`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1672) **call_expression** `s_pControlFocus->OnFocusOut()`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1673) **assignment_expression** `s_pControlFocus = NULL`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1676) **call_expression** `ReleaseCapture()`


### CDXUTDialog::FocusDefaultControl — [L1681–1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1681-L1698)

`void CDXUTDialog::FocusDefaultControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1684) **binary_expression** `i < m_Controls.GetSize()`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1684) **call_expression** `m_Controls.GetSize()`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1684) **for_statement** `for( int i=0; i < m_Controls.GetSize(); i++ )`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1684) **init_declarator** `i=0`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1684) **update_expression** `i++`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1686) **call_expression** `m_Controls.GetAt( i )`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1686) **init_declarator** `* pControl = m_Controls.GetAt( i )`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1687) **if_statement** `if( pControl->m_bIsDefault )`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1690) **call_expression** `ClearFocus()`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1693) **assignment_expression** `s_pControlFocus = pControl`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1694) **call_expression** `s_pControlFocus->OnFocusIn()`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1695) **return_statement** `return;`


### CDXUTDialog::OnCycleFocus — [L1703–1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1703-L1733)

`bool CDXUTDialog::OnCycleFocus( bool bForward )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1707) **binary_expression** `s_pControlFocus == NULL`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1707) **binary_expression** `s_pControlFocus == NULL \|\| s_pControlFocus->m_pDialog != this`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1707) **binary_expression** `s_pControlFocus->m_pDialog != this`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1707) **if_statement** `if( s_pControlFocus == NULL \|\| s_pControlFocus->m_pDialog != this )`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1708) **return_statement** `return false;`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1710) **init_declarator** `* pControl = s_pControlFocus`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1711) **binary_expression** `i < 0xffff`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1711) **for_statement** `for( int i=0; i < 0xffff; i++ )`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1711) **init_declarator** `i=0`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1711) **update_expression** `i++`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1713) **assignment_expression** `pControl = (bForward) ? GetNextControl( pControl ) : GetPrevControl( pControl )`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1713) **call_expression** `GetNextControl( pControl )`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1713) **call_expression** `GetPrevControl( pControl )`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1713) **conditional_expression** `(bForward) ? GetNextControl( pControl ) : GetPrevControl( pControl )`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1716) **binary_expression** `pControl == s_pControlFocus`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1716) **if_statement** `if( pControl == s_pControlFocus )`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1717) **return_statement** `return true;`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1721) **binary_expression** `pControl->m_pDialog->m_bKeyboardInput && pControl->CanHaveFocus()`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1721) **call_expression** `pControl->CanHaveFocus()`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1721) **if_statement** `if( pControl->m_pDialog->m_bKeyboardInput && pControl->CanHaveFocus() )`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1723) **call_expression** `s_pControlFocus->OnFocusOut()`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1724) **assignment_expression** `s_pControlFocus = pControl`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1725) **call_expression** `s_pControlFocus->OnFocusIn()`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1726) **return_statement** `return true;`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1731) **call_expression** `DXTRACE_ERR( "<string>", E_FAIL )`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1732) **return_statement** `return false;`


### CDXUTDialogResourceManager::CreateFont — [L1737–1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1737-L1750)

`HRESULT CDXUTDialogResourceManager::CreateFont( UINT iFont )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1739) **init_declarator** `hr = S_OK`
- [L1741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1741) **call_expression** `m_FontCache.GetAt( iFont )`
- [L1741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1741) **init_declarator** `* pFontNode = m_FontCache.GetAt( iFont )`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1743) **call_expression** `SAFE_RELEASE( pFontNode->pFont )`
- [L1745–1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1745-L1747) **call_expression** `D3DXCreateFontW ( m_pd3dDevice, pFontNode->nHeight, 0, pFontNode->nWeight, 1, FALSE, DEFAULT_CHARSET, OUT_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH \| FF_DONTCARE, pFontNode->strFace, &pFontNode->pFont )`
- [L1745–1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1745-L1747) **call_expression** `V_RETURN( D3DXCreateFontW ( m_pd3dDevice, pFontNode->nHeight, 0, pFontNode->nWeight, 1, FALSE, DEFAULT_CHARSET, OUT_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH \| FF_DONTCARE, pFontNode->strFace, &pFontNode->pFont ) )`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1746) **binary_expression** `DEFAULT_PITCH \| FF_DONTCARE`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1749) **return_statement** `return S_OK;`


### CDXUTDialogResourceManager::CreateTexture — [L1753–1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1753-L1787)

`HRESULT CDXUTDialogResourceManager::CreateTexture( UINT iTexture )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1755) **init_declarator** `hr = S_OK`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1757) **call_expression** `m_TextureCache.GetAt( iTexture )`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1757) **init_declarator** `* pTextureNode = m_TextureCache.GetAt( iTexture )`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1760) **binary_expression** `pTextureNode->strFilename[0] == 0`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1760) **if_statement** `if( pTextureNode->strFilename[0] == 0 )`
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1761) **return_statement** `return S_OK;`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1764) **init_declarator** `strPath[MAX_PATH] = {0}`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1765) **assignment_expression** `hr = DXUTFindDXSDKMediaFileCch( strPath, MAX_PATH, pTextureNode->strFilename )`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1765) **call_expression** `DXUTFindDXSDKMediaFileCch( strPath, MAX_PATH, pTextureNode->strFilename )`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1766) **call_expression** `FAILED(hr)`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1766) **if_statement** `if( FAILED(hr) )`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1768) **call_expression** `DXTRACE_ERR( "<string>", hr )`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1768) **return_statement** `return DXTRACE_ERR( "<string>", hr );`
- [L1773–1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1773-L1776) **assignment_expression** `hr = D3DXCreateTextureFromFileExW( m_pd3dDevice, strPath, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, 0, D3DFMT_UNKNOWN, D3DPOOL_MANAGED, D3DX_DEFAULT, D3DX_DEFAULT, 0, &info, NULL, &pTextureNode->pTexture )`
- [L1773–1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1773-L1776) **call_expression** `D3DXCreateTextureFromFileExW( m_pd3dDevice, strPath, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, 0, D3DFMT_UNKNOWN, D3DPOOL_MANAGED, D3DX_DEFAULT, D3DX_DEFAULT, 0, &info, NULL, &pTextureNode->pTexture )`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1777) **call_expression** `FAILED(hr)`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1777) **if_statement** `if( FAILED(hr) )`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1779) **call_expression** `DXTRACE_ERR( "<string>", hr )`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1779) **return_statement** `return DXTRACE_ERR( "<string>", hr );`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1783) **assignment_expression** `pTextureNode->dwWidth = info.Width`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1784) **assignment_expression** `pTextureNode->dwHeight = info.Height`
- [L1786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1786) **return_statement** `return S_OK;`


### CDXUTDialog::InitDefaultElements — [L1791–2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1791-L2125)

`void CDXUTDialog::InitDefaultElements()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1793) **call_expression** `SetTexture( 0, L"<string>" )`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1794) **call_expression** `SetFont( 0, L"<string>", 14, FW_NORMAL )`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1802) **call_expression** `m_CapElement.SetFont( 0 )`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1803) **call_expression** `SetRect( &rcTexture, 17, 269, 241, 287 )`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1804) **call_expression** `m_CapElement.SetTexture( 0, &rcTexture )`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1805) **assignment_expression** `m_CapElement.TextureColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1805) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1806) **assignment_expression** `m_CapElement.FontColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1806) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1807) **binary_expression** `DT_LEFT \| DT_VCENTER`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1807) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1807) **call_expression** `m_CapElement.SetFont( 0, D3DCOLOR_ARGB(255, 255, 255, 255), DT_LEFT \| DT_VCENTER )`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1809) **call_expression** `m_CapElement.TextureColor.Blend( DXUT_STATE_NORMAL, 10.0f )`
- [L1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1810) **call_expression** `m_CapElement.FontColor.Blend( DXUT_STATE_NORMAL, 10.0f )`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1815) **call_expression** `Element.SetFont( 0 )`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1816) **assignment_expression** `Element.FontColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB( 200, 200, 200, 200 )`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1816) **call_expression** `D3DCOLOR_ARGB( 200, 200, 200, 200 )`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1819) **call_expression** `SetDefaultElement( DXUT_CONTROL_STATIC, 0, &Element )`
- [L1825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1825) **call_expression** `SetRect( &rcTexture, 0, 0, 136, 54 )`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1826) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1827) **call_expression** `Element.SetFont( 0 )`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1828) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1828) **call_expression** `D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1829) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_PRESSED ] = D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1829) **call_expression** `D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1830) **assignment_expression** `Element.FontColor.States[ DXUT_STATE_MOUSEOVER ] = D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1830) **call_expression** `D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1833) **call_expression** `SetDefaultElement( DXUT_CONTROL_BUTTON, 0, &Element )`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1839) **call_expression** `SetRect( &rcTexture, 136, 0, 272, 54 )`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1840) **call_expression** `D3DCOLOR_ARGB(0, 255, 255, 255)`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1840) **call_expression** `Element.SetTexture( 0, &rcTexture, D3DCOLOR_ARGB(0, 255, 255, 255) )`
- [L1841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1841) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_MOUSEOVER ] = D3DCOLOR_ARGB(160, 255, 255, 255)`
- [L1841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1841) **call_expression** `D3DCOLOR_ARGB(160, 255, 255, 255)`
- [L1842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1842) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_PRESSED ] = D3DCOLOR_ARGB(60, 0, 0, 0)`
- [L1842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1842) **call_expression** `D3DCOLOR_ARGB(60, 0, 0, 0)`
- [L1843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1843) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_FOCUS ] = D3DCOLOR_ARGB(30, 255, 255, 255)`
- [L1843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1843) **call_expression** `D3DCOLOR_ARGB(30, 255, 255, 255)`
- [L1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1847) **call_expression** `SetDefaultElement( DXUT_CONTROL_BUTTON, 1, &Element )`
- [L1853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1853) **call_expression** `SetRect( &rcTexture, 0, 54, 27, 81 )`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1854) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1855) **binary_expression** `DT_LEFT \| DT_VCENTER`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1855) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1855) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB(255, 255, 255, 255), DT_LEFT \| DT_VCENTER )`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1856) **assignment_expression** `Element.FontColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB( 200, 200, 200, 200 )`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1856) **call_expression** `D3DCOLOR_ARGB( 200, 200, 200, 200 )`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1857) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1857) **call_expression** `D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1858) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_FOCUS ] = D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1858) **call_expression** `D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1859) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_PRESSED ] = D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1859) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1862) **call_expression** `SetDefaultElement( DXUT_CONTROL_CHECKBOX, 0, &Element )`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1868) **call_expression** `SetRect( &rcTexture, 27, 54, 54, 81 )`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1869) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1872) **call_expression** `SetDefaultElement( DXUT_CONTROL_CHECKBOX, 1, &Element )`
- [L1878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1878) **call_expression** `SetRect( &rcTexture, 54, 54, 81, 81 )`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1879) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1880) **binary_expression** `DT_LEFT \| DT_VCENTER`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1880) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1880) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB(255, 255, 255, 255), DT_LEFT \| DT_VCENTER )`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1881) **assignment_expression** `Element.FontColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB( 200, 200, 200, 200 )`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1881) **call_expression** `D3DCOLOR_ARGB( 200, 200, 200, 200 )`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1882) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1882) **call_expression** `D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1883) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_FOCUS ] = D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1883) **call_expression** `D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1884) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_PRESSED ] = D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1884) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1887) **call_expression** `SetDefaultElement( DXUT_CONTROL_RADIOBUTTON, 0, &Element )`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1893) **call_expression** `SetRect( &rcTexture, 81, 54, 108, 81 )`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1894) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1897) **call_expression** `SetDefaultElement( DXUT_CONTROL_RADIOBUTTON, 1, &Element )`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1903) **call_expression** `SetRect( &rcTexture, 7, 81, 247, 123 )`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1904) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1905) **call_expression** `Element.SetFont( 0 )`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1906) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(150, 200, 200, 200)`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1906) **call_expression** `D3DCOLOR_ARGB(150, 200, 200, 200)`
- [L1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1907) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_FOCUS ] = D3DCOLOR_ARGB(170, 230, 230, 230)`
- [L1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1907) **call_expression** `D3DCOLOR_ARGB(170, 230, 230, 230)`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1908) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB(70, 200, 200, 200)`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1908) **call_expression** `D3DCOLOR_ARGB(70, 200, 200, 200)`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1909) **assignment_expression** `Element.FontColor.States[ DXUT_STATE_MOUSEOVER ] = D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1909) **call_expression** `D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1910) **assignment_expression** `Element.FontColor.States[ DXUT_STATE_PRESSED ] = D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1910) **call_expression** `D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1911) **assignment_expression** `Element.FontColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB(200, 200, 200, 200)`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1911) **call_expression** `D3DCOLOR_ARGB(200, 200, 200, 200)`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1915) **call_expression** `SetDefaultElement( DXUT_CONTROL_COMBOBOX, 0, &Element )`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1921) **call_expression** `SetRect( &rcTexture, 272, 0, 325, 49 )`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1922) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1923) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1923) **call_expression** `D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1924) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_PRESSED ] = D3DCOLOR_ARGB(255, 150, 150, 150)`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1924) **call_expression** `D3DCOLOR_ARGB(255, 150, 150, 150)`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1925) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_FOCUS ] = D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1925) **call_expression** `D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1926) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB(70, 255, 255, 255)`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1926) **call_expression** `D3DCOLOR_ARGB(70, 255, 255, 255)`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1929) **call_expression** `SetDefaultElement( DXUT_CONTROL_COMBOBOX, 1, &Element )`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1935) **call_expression** `SetRect( &rcTexture, 7, 123, 241, 265 )`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1936) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1937) **binary_expression** `DT_LEFT \| DT_TOP`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1937) **call_expression** `D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1937) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB(255, 0, 0, 0), DT_LEFT \| DT_TOP )`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1940) **call_expression** `SetDefaultElement( DXUT_CONTROL_COMBOBOX, 2, &Element )`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1946) **call_expression** `SetRect( &rcTexture, 7, 266, 241, 289 )`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1947) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1948) **binary_expression** `DT_LEFT \| DT_TOP`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1948) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1948) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB(255, 255, 255, 255), DT_LEFT \| DT_TOP )`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1951) **call_expression** `SetDefaultElement( DXUT_CONTROL_COMBOBOX, 3, &Element )`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1957) **call_expression** `SetRect( &rcTexture, 1, 290, 280, 331 )`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1958) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1959) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_NORMAL ] = D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1959) **call_expression** `D3DCOLOR_ARGB(150, 255, 255, 255)`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1960) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_FOCUS ] = D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1960) **call_expression** `D3DCOLOR_ARGB(200, 255, 255, 255)`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1961) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB(70, 255, 255, 255)`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1961) **call_expression** `D3DCOLOR_ARGB(70, 255, 255, 255)`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1964) **call_expression** `SetDefaultElement( DXUT_CONTROL_SLIDER, 0, &Element )`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1969) **call_expression** `SetRect( &rcTexture, 248, 55, 289, 96 )`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1970) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1973) **call_expression** `SetDefaultElement( DXUT_CONTROL_SLIDER, 1, &Element )`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1978) **call_expression** `SetRect( &rcTexture, 243, 144, 265, 155 )`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1979) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1980) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB(255, 200, 200, 200)`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1980) **call_expression** `D3DCOLOR_ARGB(255, 200, 200, 200)`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1984) **call_expression** `SetDefaultElement( DXUT_CONTROL_SCROLLBAR, 0, &Element )`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1989) **call_expression** `SetRect( &rcTexture, 243, 124, 265, 144 )`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1990) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1991) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB(255, 200, 200, 200)`
- [L1991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1991) **call_expression** `D3DCOLOR_ARGB(255, 200, 200, 200)`
- [L1995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L1995) **call_expression** `SetDefaultElement( DXUT_CONTROL_SCROLLBAR, 1, &Element )`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2000) **call_expression** `SetRect( &rcTexture, 243, 155, 265, 176 )`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2001) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2002) **assignment_expression** `Element.TextureColor.States[ DXUT_STATE_DISABLED ] = D3DCOLOR_ARGB(255, 200, 200, 200)`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2002) **call_expression** `D3DCOLOR_ARGB(255, 200, 200, 200)`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2006) **call_expression** `SetDefaultElement( DXUT_CONTROL_SCROLLBAR, 2, &Element )`
- [L2011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2011) **call_expression** `SetRect( &rcTexture, 266, 123, 286, 167 )`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2012) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2015) **call_expression** `SetDefaultElement( DXUT_CONTROL_SCROLLBAR, 3, &Element )`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2032) **binary_expression** `DT_LEFT \| DT_TOP`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2032) **call_expression** `D3DCOLOR_ARGB( 255, 0, 0, 0 )`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2032) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB( 255, 0, 0, 0 ), DT_LEFT \| DT_TOP )`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2035) **call_expression** `SetRect( &rcTexture, 14, 90, 241, 113 )`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2036) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2037) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 0, &Element )`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2038) **call_expression** `SetRect( &rcTexture, 8, 82, 14, 90 )`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2039) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2040) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 1, &Element )`
- [L2041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2041) **call_expression** `SetRect( &rcTexture, 14, 82, 241, 90 )`
- [L2042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2042) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2043) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 2, &Element )`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2044) **call_expression** `SetRect( &rcTexture, 241, 82, 246, 90 )`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2045) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2046) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 3, &Element )`
- [L2047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2047) **call_expression** `SetRect( &rcTexture, 8, 90, 14, 113 )`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2048) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2049) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 4, &Element )`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2050) **call_expression** `SetRect( &rcTexture, 241, 90, 246, 113 )`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2051) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2052) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 5, &Element )`
- [L2053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2053) **call_expression** `SetRect( &rcTexture, 8, 113, 14, 121 )`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2054) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2055) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 6, &Element )`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2056) **call_expression** `SetRect( &rcTexture, 14, 113, 241, 121 )`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2057) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2058) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 7, &Element )`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2059) **call_expression** `SetRect( &rcTexture, 241, 113, 246, 121 )`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2060) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2061) **call_expression** `SetDefaultElement( DXUT_CONTROL_EDITBOX, 8, &Element )`
- [L2068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2068) **binary_expression** `DT_LEFT \| DT_TOP`
- [L2068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2068) **call_expression** `D3DCOLOR_ARGB( 255, 0, 0, 0 )`
- [L2068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2068) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB( 255, 0, 0, 0 ), DT_LEFT \| DT_TOP )`
- [L2071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2071) **call_expression** `SetRect( &rcTexture, 14, 90, 241, 113 )`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2072) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2073) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 0, &Element )`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2074) **call_expression** `SetRect( &rcTexture, 8, 82, 14, 90 )`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2075) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2076) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 1, &Element )`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2077) **call_expression** `SetRect( &rcTexture, 14, 82, 241, 90 )`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2078) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2079) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 2, &Element )`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2080) **call_expression** `SetRect( &rcTexture, 241, 82, 246, 90 )`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2081) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2082) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 3, &Element )`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2083) **call_expression** `SetRect( &rcTexture, 8, 90, 14, 113 )`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2084) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2085) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 4, &Element )`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2086) **call_expression** `SetRect( &rcTexture, 241, 90, 246, 113 )`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2087) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2088) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 5, &Element )`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2089) **call_expression** `SetRect( &rcTexture, 8, 113, 14, 121 )`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2090) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2091) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 6, &Element )`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2092) **call_expression** `SetRect( &rcTexture, 14, 113, 241, 121 )`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2093) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2094) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 7, &Element )`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2095) **call_expression** `SetRect( &rcTexture, 241, 113, 246, 121 )`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2096) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2097) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 8, &Element )`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2099) **call_expression** `SetRect( &rcTexture, 0, 0, 136, 54 )`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2100) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2101) **binary_expression** `DT_CENTER \| DT_VCENTER`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2101) **call_expression** `D3DCOLOR_ARGB( 255, 0, 0, 0 )`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2101) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB( 255, 0, 0, 0 ), DT_CENTER \| DT_VCENTER )`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2102) **call_expression** `SetDefaultElement( DXUT_CONTROL_IMEEDITBOX, 9, &Element )`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2108) **call_expression** `SetRect( &rcTexture, 13, 124, 241, 265 )`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2109) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2110) **binary_expression** `DT_LEFT \| DT_TOP`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2110) **call_expression** `D3DCOLOR_ARGB(255, 0, 0, 0)`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2110) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB(255, 0, 0, 0), DT_LEFT \| DT_TOP )`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2113) **call_expression** `SetDefaultElement( DXUT_CONTROL_LISTBOX, 0, &Element )`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2119) **call_expression** `SetRect( &rcTexture, 17, 269, 241, 287 )`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2120) **call_expression** `Element.SetTexture( 0, &rcTexture )`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2121) **binary_expression** `DT_LEFT \| DT_TOP`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2121) **call_expression** `D3DCOLOR_ARGB(255, 255, 255, 255)`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2121) **call_expression** `Element.SetFont( 0, D3DCOLOR_ARGB(255, 255, 255, 255), DT_LEFT \| DT_TOP )`
- [L2124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2124) **call_expression** `SetDefaultElement( DXUT_CONTROL_LISTBOX, 1, &Element )`


### CDXUTControl::CDXUTControl — [L2134–2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2134-L2156)

`CDXUTControl::CDXUTControl( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2136) **assignment_expression** `m_Type = DXUT_CONTROL_BUTTON`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2137) **assignment_expression** `m_pDialog = pDialog`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2138) **assignment_expression** `m_ID = 0`
- [L2139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2139) **assignment_expression** `m_Index = 0`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2140) **assignment_expression** `m_pUserData = NULL`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2142) **assignment_expression** `m_bEnabled = true`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2143) **assignment_expression** `m_bVisible = true`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2144) **assignment_expression** `m_bMouseOver = false`
- [L2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2145) **assignment_expression** `m_bHasFocus = false`
- [L2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2146) **assignment_expression** `m_bIsDefault = false`
- [L2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2148) **assignment_expression** `m_pDialog = NULL`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2150) **assignment_expression** `m_x = 0`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2151) **assignment_expression** `m_y = 0`
- [L2152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2152) **assignment_expression** `m_width = 0`
- [L2153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2153) **assignment_expression** `m_height = 0`
- [L2155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2155) **call_expression** `ZeroMemory( &m_rcBoundingBox, sizeof( m_rcBoundingBox ) )`
- [L2155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2155) **sizeof_expression** `sizeof( m_rcBoundingBox )`


### CDXUTControl::~CDXUTControl — [L2159–2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2159-L2166)

`CDXUTControl::~CDXUTControl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2161) **binary_expression** `i < m_Elements.GetSize()`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2161) **call_expression** `m_Elements.GetSize()`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2161) **for_statement** `for( int i = 0; i < m_Elements.GetSize(); ++i )`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2161) **init_declarator** `i = 0`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2161) **update_expression** `++i`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2163) **delete_expression** `delete m_Elements[i]`
- [L2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2165) **call_expression** `m_Elements.RemoveAll()`


### CDXUTControl::SetTextColor — [L2170–2176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2170-L2176)

`void CDXUTControl::SetTextColor( D3DCOLOR Color )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2172) **call_expression** `m_Elements.GetAt( 0 )`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2172) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L2174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2174) **if_statement** `if( pElement )`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2175) **assignment_expression** `pElement->FontColor.States[DXUT_STATE_NORMAL] = Color`


### CDXUTControl::SetElement — [L2180–2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2180-L2207)

`HRESULT CDXUTControl::SetElement( UINT iElement, CDXUTElement* pElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2182) **init_declarator** `hr = S_OK`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2184) **binary_expression** `pElement == NULL`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2184) **if_statement** `if( pElement == NULL )`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2185) **return_statement** `return E_INVALIDARG;`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2188) **binary_expression** `i <= iElement`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2188) **call_expression** `m_Elements.GetSize()`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2188) **for_statement** `for( UINT i=m_Elements.GetSize(); i <= iElement; i++ )`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2188) **init_declarator** `i=m_Elements.GetSize()`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2188) **update_expression** `i++`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2190) **init_declarator** `* pNewElement = new CDXUTElement()`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2190) **new_expression** `new CDXUTElement()`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2191) **binary_expression** `pNewElement == NULL`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2191) **if_statement** `if( pNewElement == NULL )`
- [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2192) **return_statement** `return E_OUTOFMEMORY;`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2194) **assignment_expression** `hr = m_Elements.Add( pNewElement )`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2194) **call_expression** `m_Elements.Add( pNewElement )`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2195) **call_expression** `FAILED(hr)`
- [L2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2195) **if_statement** `if( FAILED(hr) )`
- [L2197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2197) **call_expression** `SAFE_DELETE( pNewElement )`
- [L2198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2198) **return_statement** `return hr;`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2203) **call_expression** `m_Elements.GetAt( iElement )`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2203) **init_declarator** `* pCurElement = m_Elements.GetAt( iElement )`
- [L2204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2204) **assignment_expression** `*pCurElement = *pElement`
- [L2206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2206) **return_statement** `return S_OK;`


### CDXUTControl::Refresh — [L2211–2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2211-L2221)

`void CDXUTControl::Refresh()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2213) **assignment_expression** `m_bMouseOver = false`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2214) **assignment_expression** `m_bHasFocus = false`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2216) **binary_expression** `i < m_Elements.GetSize()`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2216) **call_expression** `m_Elements.GetSize()`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2216) **for_statement** `for( int i=0; i < m_Elements.GetSize(); i++ )`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2216) **init_declarator** `i=0`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2216) **update_expression** `i++`
- [L2218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2218) **call_expression** `m_Elements.GetAt( i )`
- [L2218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2218) **init_declarator** `* pElement = m_Elements.GetAt( i )`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2219) **call_expression** `pElement->Refresh()`


### CDXUTControl::UpdateRects — [L2225–2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2225-L2228)

`void CDXUTControl::UpdateRects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2227) **binary_expression** `m_x + m_width`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2227) **binary_expression** `m_y + m_height`
- [L2227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2227) **call_expression** `SetRect( &m_rcBoundingBox, m_x, m_y, m_x + m_width, m_y + m_height )`


### CDXUTStatic::CDXUTStatic — [L2236–2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2236-L2250)

`CDXUTStatic::CDXUTStatic( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2238) **assignment_expression** `m_Type = DXUT_CONTROL_STATIC`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2239) **assignment_expression** `m_pDialog = pDialog`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2241) **call_expression** `ZeroMemory( &m_strText, sizeof(m_strText) )`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2241) **sizeof_expression** `sizeof(m_strText)`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2243) **binary_expression** `i < m_Elements.GetSize()`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2243) **call_expression** `m_Elements.GetSize()`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2243) **for_statement** `for( int i=0; i < m_Elements.GetSize(); i++ )`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2243) **init_declarator** `i=0`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2243) **update_expression** `i++`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2245) **call_expression** `m_Elements.GetAt( i )`
- [L2245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2245) **init_declarator** `* pElement = m_Elements.GetAt( i )`
- [L2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2246) **call_expression** `SAFE_DELETE( pElement )`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2249) **call_expression** `m_Elements.RemoveAll()`


### CDXUTStatic::Render — [L2254–2269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2254-L2269)

`void CDXUTStatic::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2256) **binary_expression** `m_bVisible == false`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2256) **if_statement** `if( m_bVisible == false )`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2257) **return_statement** `return;`
- [L2259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2259) **init_declarator** `iState = DXUT_STATE_NORMAL`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2261) **binary_expression** `m_bEnabled == false`
- [L2261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2261) **if_statement** `if( m_bEnabled == false )`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2262) **assignment_expression** `iState = DXUT_STATE_DISABLED`
- [L2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2264) **call_expression** `m_Elements.GetAt( 0 )`
- [L2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2264) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L2266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2266) **call_expression** `pElement->FontColor.Blend( iState, fElapsedTime )`
- [L2268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2268) **call_expression** `m_pDialog->DrawText( m_strText, pElement, &m_rcBoundingBox, true )`


### CDXUTStatic::GetTextCopy — [L2272–2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2272-L2284)

`HRESULT CDXUTStatic::GetTextCopy( LPWSTR strDest, UINT bufferCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2275) **binary_expression** `bufferCount == 0`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2275) **binary_expression** `strDest == NULL`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2275) **binary_expression** `strDest == NULL \|\| bufferCount == 0`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2275) **if_statement** `if( strDest == NULL \|\| bufferCount == 0 )`
- [L2277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2277) **return_statement** `return E_INVALIDARG;`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2281) **call_expression** `StringCchCopyW( strDest, bufferCount, m_strText )`
- [L2283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2283) **return_statement** `return S_OK;`


### CDXUTStatic::SetText — [L2288–2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2288-L2298)

`HRESULT CDXUTStatic::SetText( LPCWSTR strText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2290) **binary_expression** `strText == NULL`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2290) **if_statement** `if( strText == NULL )`
- [L2292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2292) **assignment_expression** `m_strText[0] = 0`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2293) **return_statement** `return S_OK;`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2296) **call_expression** `StringCchCopyW( m_strText, MAX_PATH, strText)`
- [L2297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2297) **return_statement** `return S_OK;`


### CDXUTButton::CDXUTButton — [L2306–2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2306-L2313)

`CDXUTButton::CDXUTButton( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2308) **assignment_expression** `m_Type = DXUT_CONTROL_BUTTON`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2309) **assignment_expression** `m_pDialog = pDialog`
- [L2311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2311) **assignment_expression** `m_bPressed = false`
- [L2312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2312) **assignment_expression** `m_nHotkey = 0`


### CDXUTButton::HandleKeyboard — [L2316–2348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2316-L2348)

`bool CDXUTButton::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2318) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2318) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2318) **unary_expression** `!m_bEnabled`
- [L2318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2318) **unary_expression** `!m_bVisible`
- [L2319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2319) **return_statement** `return false;`
- [L2321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2321) **switch_statement** `switch( uMsg )`
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2323) **case_statement** `case WM_KEYDOWN`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2325) **switch_statement** `switch( wParam )`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2327) **case_statement** `case VK_SPACE`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2328) **assignment_expression** `m_bPressed = true`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2329) **return_statement** `return true;`
- [L2333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2333) **case_statement** `case WM_KEYUP`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2335) **switch_statement** `switch( wParam )`
- [L2337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2337) **case_statement** `case VK_SPACE`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2338) **binary_expression** `m_bPressed == true`
- [L2338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2338) **if_statement** `if( m_bPressed == true )`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2340) **assignment_expression** `m_bPressed = false`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2341) **call_expression** `m_pDialog->SendEvent( EVENT_BUTTON_CLICKED, true, this )`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2343) **return_statement** `return true;`
- [L2347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2347) **return_statement** `return false;`


### CDXUTButton::HandleMouse — [L2352–2399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2352-L2399)

`bool CDXUTButton::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2354) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2354) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2354) **unary_expression** `!m_bEnabled`
- [L2354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2354) **unary_expression** `!m_bVisible`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2355) **return_statement** `return false;`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2357) **switch_statement** `switch( uMsg )`
- [L2359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2359) **case_statement** `case WM_LBUTTONDOWN`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2360) **case_statement** `case WM_LBUTTONDBLCLK`
- [L2362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2362) **call_expression** `ContainsPoint( pt )`
- [L2362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2362) **if_statement** `if( ContainsPoint( pt ) )`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2365) **assignment_expression** `m_bPressed = true`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2366) **call_expression** `DXUTGetHWND()`
- [L2366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2366) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2368) **if_statement** `if( !m_bHasFocus )`
- [L2368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2368) **unary_expression** `!m_bHasFocus`
- [L2369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2369) **call_expression** `m_pDialog->RequestFocus( this )`
- [L2371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2371) **return_statement** `return true;`
- [L2374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2374) **break_statement** `break;`
- [L2377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2377) **case_statement** `case WM_LBUTTONUP`
- [L2379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2379) **if_statement** `if( m_bPressed )`
- [L2381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2381) **assignment_expression** `m_bPressed = false`
- [L2382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2382) **call_expression** `ReleaseCapture()`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2384) **if_statement** `if( !m_pDialog->m_bKeyboardInput )`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2384) **unary_expression** `!m_pDialog->m_bKeyboardInput`
- [L2385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2385) **call_expression** `m_pDialog->ClearFocus()`
- [L2388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2388) **call_expression** `ContainsPoint( pt )`
- [L2388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2388) **if_statement** `if( ContainsPoint( pt ) )`
- [L2389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2389) **call_expression** `m_pDialog->SendEvent( EVENT_BUTTON_CLICKED, true, this )`
- [L2391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2391) **return_statement** `return true;`
- [L2394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2394) **break_statement** `break;`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2398) **return_statement** `return false;`


### CDXUTButton::Render — [L2402–2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2402-L2463)

`void CDXUTButton::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2404) **init_declarator** `nOffsetX = 0`
- [L2405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2405) **init_declarator** `nOffsetY = 0`
- [L2407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2407) **init_declarator** `iState = DXUT_STATE_NORMAL`
- [L2409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2409) **binary_expression** `m_bVisible == false`
- [L2409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2409) **if_statement** `if( m_bVisible == false )`
- [L2411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2411) **assignment_expression** `iState = DXUT_STATE_HIDDEN`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2413) **binary_expression** `m_bEnabled == false`
- [L2413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2413) **if_statement** `if( m_bEnabled == false )`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2415) **assignment_expression** `iState = DXUT_STATE_DISABLED`
- [L2417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2417) **if_statement** `if( m_bPressed )`
- [L2419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2419) **assignment_expression** `iState = DXUT_STATE_PRESSED`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2421) **assignment_expression** `nOffsetX = 1`
- [L2422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2422) **assignment_expression** `nOffsetY = 2`
- [L2424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2424) **if_statement** `if( m_bMouseOver )`
- [L2426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2426) **assignment_expression** `iState = DXUT_STATE_MOUSEOVER`
- [L2428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2428) **assignment_expression** `nOffsetX = -1`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2429) **assignment_expression** `nOffsetY = -2`
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2431) **if_statement** `if( m_bHasFocus )`
- [L2433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2433) **assignment_expression** `iState = DXUT_STATE_FOCUS`
- [L2438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2438) **call_expression** `m_Elements.GetAt( 0 )`
- [L2438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2438) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2440) **binary_expression** `iState == DXUT_STATE_PRESSED`
- [L2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2440) **conditional_expression** `( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2440) **init_declarator** `fBlendRate = ( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L2442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2442) **init_declarator** `rcWindow = m_rcBoundingBox`
- [L2443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2443) **call_expression** `OffsetRect( &rcWindow, nOffsetX, nOffsetY )`
- [L2447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2447) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2448) **call_expression** `pElement->FontColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2450) **call_expression** `m_pDialog->DrawSprite( pElement, &rcWindow )`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2451) **call_expression** `m_pDialog->DrawText( m_strText, pElement, &rcWindow )`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2454) **assignment_expression** `pElement = m_Elements.GetAt( 1 )`
- [L2454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2454) **call_expression** `m_Elements.GetAt( 1 )`
- [L2458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2458) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L2459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2459) **call_expression** `pElement->FontColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L2461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2461) **call_expression** `m_pDialog->DrawSprite( pElement, &rcWindow )`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2462) **call_expression** `m_pDialog->DrawText( m_strText, pElement, &rcWindow )`


### CDXUTCheckBox::CDXUTCheckBox — [L2472–2478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2472-L2478)

`CDXUTCheckBox::CDXUTCheckBox( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2474) **assignment_expression** `m_Type = DXUT_CONTROL_CHECKBOX`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2475) **assignment_expression** `m_pDialog = pDialog`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2477) **assignment_expression** `m_bChecked = false`


### CDXUTCheckBox::HandleKeyboard — [L2482–2514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2482-L2514)

`bool CDXUTCheckBox::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2484) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2484) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2484) **unary_expression** `!m_bEnabled`
- [L2484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2484) **unary_expression** `!m_bVisible`
- [L2485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2485) **return_statement** `return false;`
- [L2487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2487) **switch_statement** `switch( uMsg )`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2489) **case_statement** `case WM_KEYDOWN`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2491) **switch_statement** `switch( wParam )`
- [L2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2493) **case_statement** `case VK_SPACE`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2494) **assignment_expression** `m_bPressed = true`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2495) **return_statement** `return true;`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2499) **case_statement** `case WM_KEYUP`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2501) **switch_statement** `switch( wParam )`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2503) **case_statement** `case VK_SPACE`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2504) **binary_expression** `m_bPressed == true`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2504) **if_statement** `if( m_bPressed == true )`
- [L2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2506) **assignment_expression** `m_bPressed = false`
- [L2507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2507) **call_expression** `SetCheckedInternal( !m_bChecked, true )`
- [L2507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2507) **unary_expression** `!m_bChecked`
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2509) **return_statement** `return true;`
- [L2513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2513) **return_statement** `return false;`


### CDXUTCheckBox::HandleMouse — [L2518–2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2518-L2562)

`bool CDXUTCheckBox::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2520) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2520) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2520) **unary_expression** `!m_bEnabled`
- [L2520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2520) **unary_expression** `!m_bVisible`
- [L2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2521) **return_statement** `return false;`
- [L2523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2523) **switch_statement** `switch( uMsg )`
- [L2525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2525) **case_statement** `case WM_LBUTTONDOWN`
- [L2526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2526) **case_statement** `case WM_LBUTTONDBLCLK`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2528) **call_expression** `ContainsPoint( pt )`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2528) **if_statement** `if( ContainsPoint( pt ) )`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2531) **assignment_expression** `m_bPressed = true`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2532) **call_expression** `DXUTGetHWND()`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2532) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2534) **if_statement** `if( !m_bHasFocus )`
- [L2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2534) **unary_expression** `!m_bHasFocus`
- [L2535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2535) **call_expression** `m_pDialog->RequestFocus( this )`
- [L2537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2537) **return_statement** `return true;`
- [L2540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2540) **break_statement** `break;`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2543) **case_statement** `case WM_LBUTTONUP`
- [L2545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2545) **if_statement** `if( m_bPressed )`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2547) **assignment_expression** `m_bPressed = false`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2548) **call_expression** `ReleaseCapture()`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2551) **call_expression** `ContainsPoint( pt )`
- [L2551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2551) **if_statement** `if( ContainsPoint( pt ) )`
- [L2552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2552) **call_expression** `SetCheckedInternal( !m_bChecked, true )`
- [L2552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2552) **unary_expression** `!m_bChecked`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2554) **return_statement** `return true;`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2557) **break_statement** `break;`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2561) **return_statement** `return false;`


### CDXUTCheckBox::SetCheckedInternal — [L2566–2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2566-L2571)

`void CDXUTCheckBox::SetCheckedInternal( bool bChecked, bool bFromInput )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2568) **assignment_expression** `m_bChecked = bChecked`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2570) **call_expression** `m_pDialog->SendEvent( EVENT_CHECKBOX_CHANGED, bFromInput, this )`


### CDXUTCheckBox::ContainsPoint — [L2575–2579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2575-L2579)

`BOOL CDXUTCheckBox::ContainsPoint( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2577) **call_expression** `PtInRect( &m_rcBoundingBox, pt )`
- [L2577–2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2577-L2578) **binary_expression** `PtInRect( &m_rcBoundingBox, pt ) \|\| PtInRect( &m_rcButton, pt )`
- [L2577–2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2577-L2578) **return_statement** `return ( PtInRect( &m_rcBoundingBox, pt ) \|\| PtInRect( &m_rcButton, pt ) );`
- [L2578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2578) **call_expression** `PtInRect( &m_rcButton, pt )`


### CDXUTCheckBox::UpdateRects — [L2584–2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2584-L2593)

`void CDXUTCheckBox::UpdateRects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2586) **call_expression** `CDXUTButton::UpdateRects()`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2588) **assignment_expression** `m_rcButton = m_rcBoundingBox`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2589) **assignment_expression** `m_rcButton.right = m_rcButton.left + RectHeight( m_rcButton )`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2589) **binary_expression** `m_rcButton.left + RectHeight( m_rcButton )`
- [L2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2589) **call_expression** `RectHeight( m_rcButton )`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2591) **assignment_expression** `m_rcText = m_rcBoundingBox`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2592) **assignment_expression** `m_rcText.left += (int) ( 1.25f * RectWidth( m_rcButton ) )`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2592) **binary_expression** `1.25f * RectWidth( m_rcButton )`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2592) **call_expression** `RectWidth( m_rcButton )`
- [L2592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2592) **cast_expression** `(int) ( 1.25f * RectWidth( m_rcButton ) )`


### CDXUTCheckBox::Render — [L2598–2630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2598-L2630)

`void CDXUTCheckBox::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2600) **init_declarator** `iState = DXUT_STATE_NORMAL`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2602) **binary_expression** `m_bVisible == false`
- [L2602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2602) **if_statement** `if( m_bVisible == false )`
- [L2603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2603) **assignment_expression** `iState = DXUT_STATE_HIDDEN`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2604) **binary_expression** `m_bEnabled == false`
- [L2604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2604) **if_statement** `if( m_bEnabled == false )`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2605) **assignment_expression** `iState = DXUT_STATE_DISABLED`
- [L2606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2606) **if_statement** `if( m_bPressed )`
- [L2607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2607) **assignment_expression** `iState = DXUT_STATE_PRESSED`
- [L2608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2608) **if_statement** `if( m_bMouseOver )`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2609) **assignment_expression** `iState = DXUT_STATE_MOUSEOVER`
- [L2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2610) **if_statement** `if( m_bHasFocus )`
- [L2611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2611) **assignment_expression** `iState = DXUT_STATE_FOCUS`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2613) **call_expression** `m_Elements.GetAt( 0 )`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2613) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L2615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2615) **binary_expression** `iState == DXUT_STATE_PRESSED`
- [L2615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2615) **conditional_expression** `( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L2615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2615) **init_declarator** `fBlendRate = ( iState == DXUT_STATE_PRESSED ) ? 0.0f : 0.8f`
- [L2617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2617) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L2618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2618) **call_expression** `pElement->FontColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L2620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2620) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcButton )`
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2621) **call_expression** `m_pDialog->DrawText( m_strText, pElement, &m_rcText, true )`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2623) **if_statement** `if( !m_bChecked )`
- [L2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2623) **unary_expression** `!m_bChecked`
- [L2624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2624) **assignment_expression** `iState = DXUT_STATE_HIDDEN`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2626) **assignment_expression** `pElement = m_Elements.GetAt( 1 )`
- [L2626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2626) **call_expression** `m_Elements.GetAt( 1 )`
- [L2628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2628) **call_expression** `pElement->TextureColor.Blend( iState, fElapsedTime, fBlendRate )`
- [L2629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2629) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcButton )`


### CDXUTRadioButton::CDXUTRadioButton — [L2640–2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2640-L2644)

`CDXUTRadioButton::CDXUTRadioButton( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2642) **assignment_expression** `m_Type = DXUT_CONTROL_RADIOBUTTON`
- [L2643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2643) **assignment_expression** `m_pDialog = pDialog`


### CDXUTRadioButton::HandleKeyboard — [L2649–2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2649-L2685)

`bool CDXUTRadioButton::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2651) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2651) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2651) **unary_expression** `!m_bEnabled`
- [L2651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2651) **unary_expression** `!m_bVisible`
- [L2652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2652) **return_statement** `return false;`
- [L2654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2654) **switch_statement** `switch( uMsg )`
- [L2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2656) **case_statement** `case WM_KEYDOWN`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2658) **switch_statement** `switch( wParam )`
- [L2660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2660) **case_statement** `case VK_SPACE`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2661) **assignment_expression** `m_bPressed = true`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2662) **return_statement** `return true;`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2666) **case_statement** `case WM_KEYUP`
- [L2668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2668) **switch_statement** `switch( wParam )`
- [L2670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2670) **case_statement** `case VK_SPACE`
- [L2671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2671) **binary_expression** `m_bPressed == true`
- [L2671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2671) **if_statement** `if( m_bPressed == true )`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2673) **assignment_expression** `m_bPressed = false`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2675) **call_expression** `m_pDialog->ClearRadioButtonGroup( m_nButtonGroup )`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2676) **assignment_expression** `m_bChecked = !m_bChecked`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2676) **unary_expression** `!m_bChecked`
- [L2678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2678) **call_expression** `m_pDialog->SendEvent( EVENT_RADIOBUTTON_CHANGED, true, this )`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2680) **return_statement** `return true;`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2684) **return_statement** `return false;`


### CDXUTRadioButton::HandleMouse — [L2689–2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2689-L2738)

`bool CDXUTRadioButton::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2691) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2691) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2691) **unary_expression** `!m_bEnabled`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2691) **unary_expression** `!m_bVisible`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2692) **return_statement** `return false;`
- [L2694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2694) **switch_statement** `switch( uMsg )`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2696) **case_statement** `case WM_LBUTTONDOWN`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2697) **case_statement** `case WM_LBUTTONDBLCLK`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2699) **call_expression** `ContainsPoint( pt )`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2699) **if_statement** `if( ContainsPoint( pt ) )`
- [L2702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2702) **assignment_expression** `m_bPressed = true`
- [L2703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2703) **call_expression** `DXUTGetHWND()`
- [L2703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2703) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L2705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2705) **if_statement** `if( !m_bHasFocus )`
- [L2705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2705) **unary_expression** `!m_bHasFocus`
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2706) **call_expression** `m_pDialog->RequestFocus( this )`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2708) **return_statement** `return true;`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2711) **break_statement** `break;`
- [L2714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2714) **case_statement** `case WM_LBUTTONUP`
- [L2716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2716) **if_statement** `if( m_bPressed )`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2718) **assignment_expression** `m_bPressed = false`
- [L2719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2719) **call_expression** `ReleaseCapture()`
- [L2722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2722) **call_expression** `ContainsPoint( pt )`
- [L2722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2722) **if_statement** `if( ContainsPoint( pt ) )`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2724) **call_expression** `m_pDialog->ClearRadioButtonGroup( m_nButtonGroup )`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2725) **assignment_expression** `m_bChecked = !m_bChecked`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2725) **unary_expression** `!m_bChecked`
- [L2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2727) **call_expression** `m_pDialog->SendEvent( EVENT_RADIOBUTTON_CHANGED, true, this )`
- [L2730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2730) **return_statement** `return true;`
- [L2733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2733) **break_statement** `break;`
- [L2737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2737) **return_statement** `return false;`


### CDXUTRadioButton::SetCheckedInternal — [L2741–2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2741-L2748)

`void CDXUTRadioButton::SetCheckedInternal( bool bChecked, bool bClearGroup, bool bFromInput )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2743) **binary_expression** `bChecked && bClearGroup`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2743) **if_statement** `if( bChecked && bClearGroup )`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2744) **call_expression** `m_pDialog->ClearRadioButtonGroup( m_nButtonGroup )`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2746) **assignment_expression** `m_bChecked = bChecked`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2747) **call_expression** `m_pDialog->SendEvent( EVENT_RADIOBUTTON_CHANGED, bFromInput, this )`


### CDXUTComboBox::CDXUTComboBox — [L2758–2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2758-L2770)

`CDXUTComboBox::CDXUTComboBox( CDXUTDialog *pDialog ) : m_ScrollBar( pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2761) **assignment_expression** `m_Type = DXUT_CONTROL_COMBOBOX`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2762) **assignment_expression** `m_pDialog = pDialog`
- [L2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2764) **assignment_expression** `m_nDropHeight = 100`
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2766) **assignment_expression** `m_nSBWidth = 16`
- [L2767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2767) **assignment_expression** `m_bOpened = false`
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2768) **assignment_expression** `m_iSelected = -1`
- [L2769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2769) **assignment_expression** `m_iFocused = -1`


### CDXUTComboBox::~CDXUTComboBox — [L2774–2777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2774-L2777)

`CDXUTComboBox::~CDXUTComboBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2776) **call_expression** `RemoveAllItems()`


### CDXUTComboBox::SetTextColor — [L2781–2792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2781-L2792)

`void CDXUTComboBox::SetTextColor( D3DCOLOR Color )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2783) **call_expression** `m_Elements.GetAt( 0 )`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2783) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2785) **if_statement** `if( pElement )`
- [L2786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2786) **assignment_expression** `pElement->FontColor.States[DXUT_STATE_NORMAL] = Color`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2788) **assignment_expression** `pElement = m_Elements.GetAt( 2 )`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2788) **call_expression** `m_Elements.GetAt( 2 )`
- [L2790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2790) **if_statement** `if( pElement )`
- [L2791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2791) **assignment_expression** `pElement->FontColor.States[DXUT_STATE_NORMAL] = Color`


### CDXUTComboBox::UpdateRects — [L2796–2830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2796-L2830)

`void CDXUTComboBox::UpdateRects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2799) **call_expression** `CDXUTButton::UpdateRects()`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2801) **assignment_expression** `m_rcButton = m_rcBoundingBox`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2802) **assignment_expression** `m_rcButton.left = m_rcButton.right - RectHeight( m_rcButton )`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2802) **binary_expression** `m_rcButton.right - RectHeight( m_rcButton )`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2802) **call_expression** `RectHeight( m_rcButton )`
- [L2804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2804) **assignment_expression** `m_rcText = m_rcBoundingBox`
- [L2805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2805) **assignment_expression** `m_rcText.right = m_rcButton.left`
- [L2807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2807) **assignment_expression** `m_rcDropdown = m_rcText`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2808) **binary_expression** `0.90f * RectHeight( m_rcText )`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2808) **call_expression** `OffsetRect( &m_rcDropdown, 0, (int) (0.90f * RectHeight( m_rcText )) )`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2808) **call_expression** `RectHeight( m_rcText )`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2808) **cast_expression** `(int) (0.90f * RectHeight( m_rcText ))`
- [L2809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2809) **assignment_expression** `m_rcDropdown.bottom += m_nDropHeight`
- [L2810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2810) **assignment_expression** `m_rcDropdown.right -= m_nSBWidth`
- [L2812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2812) **assignment_expression** `m_rcDropdownText = m_rcDropdown`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2813) **assignment_expression** `m_rcDropdownText.left += (int) (0.1f * RectWidth( m_rcDropdown ))`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2813) **binary_expression** `0.1f * RectWidth( m_rcDropdown )`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2813) **call_expression** `RectWidth( m_rcDropdown )`
- [L2813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2813) **cast_expression** `(int) (0.1f * RectWidth( m_rcDropdown ))`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2814) **assignment_expression** `m_rcDropdownText.right -= (int) (0.1f * RectWidth( m_rcDropdown ))`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2814) **binary_expression** `0.1f * RectWidth( m_rcDropdown )`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2814) **call_expression** `RectWidth( m_rcDropdown )`
- [L2814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2814) **cast_expression** `(int) (0.1f * RectWidth( m_rcDropdown ))`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2815) **assignment_expression** `m_rcDropdownText.top += (int) (0.1f * RectHeight( m_rcDropdown ))`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2815) **binary_expression** `0.1f * RectHeight( m_rcDropdown )`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2815) **call_expression** `RectHeight( m_rcDropdown )`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2815) **cast_expression** `(int) (0.1f * RectHeight( m_rcDropdown ))`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2816) **assignment_expression** `m_rcDropdownText.bottom -= (int) (0.1f * RectHeight( m_rcDropdown ))`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2816) **binary_expression** `0.1f * RectHeight( m_rcDropdown )`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2816) **call_expression** `RectHeight( m_rcDropdown )`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2816) **cast_expression** `(int) (0.1f * RectHeight( m_rcDropdown ))`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2819) **binary_expression** `m_rcDropdown.top+2`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2819) **call_expression** `m_ScrollBar.SetLocation( m_rcDropdown.right, m_rcDropdown.top+2 )`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2820) **binary_expression** `RectHeight( m_rcDropdown )-2`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2820) **call_expression** `RectHeight( m_rcDropdown )`
- [L2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2820) **call_expression** `m_ScrollBar.SetSize( m_nSBWidth, RectHeight( m_rcDropdown )-2 )`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2821) **call_expression** `m_Elements.GetAt( 2 )`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2821) **call_expression** `m_pDialog->GetManager()`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2821) **call_expression** `m_pDialog->GetManager()->GetFontNode( m_Elements.GetAt( 2 )->iFont )`
- [L2821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2821) **init_declarator** `* pFontNode = m_pDialog->GetManager()->GetFontNode( m_Elements.GetAt( 2 )->iFont )`
- [L2822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2822) **binary_expression** `pFontNode && pFontNode->nHeight`
- [L2822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2822) **if_statement** `if( pFontNode && pFontNode->nHeight )`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2824) **binary_expression** `RectHeight( m_rcDropdownText ) / pFontNode->nHeight`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2824) **call_expression** `RectHeight( m_rcDropdownText )`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2824) **call_expression** `m_ScrollBar.SetPageSize( RectHeight( m_rcDropdownText ) / pFontNode->nHeight )`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2828) **call_expression** `m_ScrollBar.ShowItem( m_iSelected )`


### CDXUTComboBox::OnFocusOut — [L2834–2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2834-L2839)

`void CDXUTComboBox::OnFocusOut()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2836) **call_expression** `CDXUTButton::OnFocusOut()`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2838) **assignment_expression** `m_bOpened = false`


### CDXUTComboBox::HandleKeyboard — [L2843–2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2843-L2925)

`bool CDXUTComboBox::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2845) **init_declarator** `REPEAT_MASK = (0x40000000)`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2847) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2847) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2847) **unary_expression** `!m_bEnabled`
- [L2847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2847) **unary_expression** `!m_bVisible`
- [L2848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2848) **return_statement** `return false;`
- [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2851) **call_expression** `m_ScrollBar.HandleKeyboard( uMsg, wParam, lParam )`
- [L2851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2851) **if_statement** `if( m_ScrollBar.HandleKeyboard( uMsg, wParam, lParam ) )`
- [L2852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2852) **return_statement** `return true;`
- [L2854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2854) **switch_statement** `switch( uMsg )`
- [L2856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2856) **case_statement** `case WM_KEYDOWN`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2858) **switch_statement** `switch( wParam )`
- [L2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2860) **case_statement** `case VK_RETURN`
- [L2861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2861) **if_statement** `if( m_bOpened )`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2863) **binary_expression** `m_iSelected != m_iFocused`
- [L2863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2863) **if_statement** `if( m_iSelected != m_iFocused )`
- [L2865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2865) **assignment_expression** `m_iSelected = m_iFocused`
- [L2866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2866) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L2868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2868) **assignment_expression** `m_bOpened = false`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2870) **if_statement** `if( !m_pDialog->m_bKeyboardInput )`
- [L2870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2870) **unary_expression** `!m_pDialog->m_bKeyboardInput`
- [L2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2871) **call_expression** `m_pDialog->ClearFocus()`
- [L2873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2873) **return_statement** `return true;`
- [L2875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2875) **break_statement** `break;`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2877) **case_statement** `case VK_F4`
- [L2879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2879) **binary_expression** `lParam & REPEAT_MASK`
- [L2879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2879) **if_statement** `if( lParam & REPEAT_MASK )`
- [L2880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2880) **return_statement** `return true;`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2882) **assignment_expression** `m_bOpened = !m_bOpened`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2882) **unary_expression** `!m_bOpened`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2884) **if_statement** `if( !m_bOpened )`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2884) **unary_expression** `!m_bOpened`
- [L2886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2886) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2888) **if_statement** `if( !m_pDialog->m_bKeyboardInput )`
- [L2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2888) **unary_expression** `!m_pDialog->m_bKeyboardInput`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2889) **call_expression** `m_pDialog->ClearFocus()`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2892) **return_statement** `return true;`
- [L2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2894) **case_statement** `case VK_LEFT`
- [L2895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2895) **case_statement** `case VK_UP`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2896) **binary_expression** `m_iFocused > 0`
- [L2896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2896) **if_statement** `if( m_iFocused > 0 )`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2898) **update_expression** `m_iFocused--`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2899) **assignment_expression** `m_iSelected = m_iFocused`
- [L2901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2901) **if_statement** `if( !m_bOpened )`
- [L2901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2901) **unary_expression** `!m_bOpened`
- [L2902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2902) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2905) **return_statement** `return true;`
- [L2907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2907) **case_statement** `case VK_RIGHT`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2908) **case_statement** `case VK_DOWN`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2909) **binary_expression** `m_iFocused+1`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2909) **binary_expression** `m_iFocused+1 < (int)GetNumItems()`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2909) **call_expression** `GetNumItems()`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2909) **cast_expression** `(int)GetNumItems()`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2909) **if_statement** `if( m_iFocused+1 < (int)GetNumItems() )`
- [L2911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2911) **update_expression** `m_iFocused++`
- [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2912) **assignment_expression** `m_iSelected = m_iFocused`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2914) **if_statement** `if( !m_bOpened )`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2914) **unary_expression** `!m_bOpened`
- [L2915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2915) **call_expression** `m_pDialog->SendEvent( EVENT_COMBOBOX_SELECTION_CHANGED, true, this )`
- [L2918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2918) **return_statement** `return true;`
- [L2920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2920) **break_statement** `break;`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2924) **return_statement** `return false;`


### CDXUTComboBox::HandleMouse — [L2929–3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2929-L3082)

`bool CDXUTComboBox::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2931) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2931) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2931) **unary_expression** `!m_bEnabled`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2931) **unary_expression** `!m_bVisible`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L2932) **return_statement** `return false;`
