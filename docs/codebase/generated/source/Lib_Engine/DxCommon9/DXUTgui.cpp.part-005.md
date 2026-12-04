# RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp — part 5

[Back to file index](DXUTgui.cpp.md)

- [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4087) **call_expression** `m_ScrollBar.SetLocation( m_rcBoundingBox.right - m_nSBWidth, m_rcBoundingBox.top )`
- [L4088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4088) **call_expression** `m_ScrollBar.SetSize( m_nSBWidth, m_height )`
- [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4089) **call_expression** `m_Elements.GetAt( 0 )`
- [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4089) **call_expression** `m_pDialog->GetManager()`
- [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4089) **call_expression** `m_pDialog->GetManager()->GetFontNode( m_Elements.GetAt( 0 )->iFont )`
- [L4089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4089) **init_declarator** `* pFontNode = m_pDialog->GetManager()->GetFontNode( m_Elements.GetAt( 0 )->iFont )`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4090) **binary_expression** `pFontNode && pFontNode->nHeight`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4090) **if_statement** `if( pFontNode && pFontNode->nHeight )`
- [L4092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4092) **binary_expression** `RectHeight( m_rcText ) / pFontNode->nHeight`
- [L4092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4092) **call_expression** `RectHeight( m_rcText )`
- [L4092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4092) **call_expression** `m_ScrollBar.SetPageSize( RectHeight( m_rcText ) / pFontNode->nHeight )`
- [L4096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4096) **call_expression** `m_ScrollBar.ShowItem( m_nSelected )`


### CDXUTListBox::AddItem — [L4102–4124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4102-L4124)

`HRESULT CDXUTListBox::AddItem( const WCHAR *wszText, void *pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4104) **init_declarator** `*pNewItem = new DXUTListBoxItem`
- [L4104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4104) **new_expression** `new DXUTListBoxItem`
- [L4105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4105) **if_statement** `if( !pNewItem )`
- [L4105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4105) **unary_expression** `!pNewItem`
- [L4106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4106) **return_statement** `return E_OUTOFMEMORY;`
- [L4108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4108) **call_expression** `StringCchCopyW( pNewItem->strText, 256, wszText )`
- [L4109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4109) **assignment_expression** `pNewItem->pData = pData`
- [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4110) **call_expression** `SetRect( &pNewItem->rcActive, 0, 0, 0, 0 )`
- [L4111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4111) **assignment_expression** `pNewItem->bSelected = false`
- [L4113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4113) **call_expression** `m_Items.Add( pNewItem )`
- [L4113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4113) **init_declarator** `hr = m_Items.Add( pNewItem )`
- [L4114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4114) **call_expression** `FAILED(hr)`
- [L4114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4114) **if_statement** `if( FAILED(hr) )`
- [L4116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4116) **call_expression** `SAFE_DELETE( pNewItem )`
- [L4120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4120) **call_expression** `m_Items.GetSize()`
- [L4120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4120) **call_expression** `m_ScrollBar.SetTrackRange( 0, m_Items.GetSize() )`
- [L4123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4123) **return_statement** `return hr;`


### CDXUTListBox::InsertItem — [L4128–4146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4128-L4146)

`HRESULT CDXUTListBox::InsertItem( int nIndex, const WCHAR *wszText, void *pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4130) **init_declarator** `*pNewItem = new DXUTListBoxItem`
- [L4130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4130) **new_expression** `new DXUTListBoxItem`
- [L4131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4131) **if_statement** `if( !pNewItem )`
- [L4131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4131) **unary_expression** `!pNewItem`
- [L4132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4132) **return_statement** `return E_OUTOFMEMORY;`
- [L4134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4134) **call_expression** `StringCchCopyW( pNewItem->strText, 256, wszText )`
- [L4135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4135) **assignment_expression** `pNewItem->pData = pData`
- [L4136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4136) **call_expression** `SetRect( &pNewItem->rcActive, 0, 0, 0, 0 )`
- [L4137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4137) **assignment_expression** `pNewItem->bSelected = false`
- [L4139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4139) **call_expression** `m_Items.Insert( nIndex, pNewItem )`
- [L4139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4139) **init_declarator** `hr = m_Items.Insert( nIndex, pNewItem )`
- [L4140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4140) **call_expression** `SUCCEEDED( hr )`
- [L4140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4140) **if_statement** `if( SUCCEEDED( hr ) )`
- [L4141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4141) **call_expression** `m_Items.GetSize()`
- [L4141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4141) **call_expression** `m_ScrollBar.SetTrackRange( 0, m_Items.GetSize() )`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4143) **call_expression** `SAFE_DELETE( pNewItem )`
- [L4145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4145) **return_statement** `return hr;`


### CDXUTListBox::RemoveItem — [L4150–4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4150-L4164)

`void CDXUTListBox::RemoveItem( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4152) **binary_expression** `nIndex < 0`
- [L4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4152) **binary_expression** `nIndex < 0 \|\| nIndex >= (int)m_Items.GetSize()`
- [L4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4152) **binary_expression** `nIndex >= (int)m_Items.GetSize()`
- [L4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4152) **call_expression** `m_Items.GetSize()`
- [L4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4152) **cast_expression** `(int)m_Items.GetSize()`
- [L4152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4152) **if_statement** `if( nIndex < 0 \|\| nIndex >= (int)m_Items.GetSize() )`
- [L4153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4153) **return_statement** `return;`
- [L4155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4155) **call_expression** `m_Items.GetAt( nIndex )`
- [L4155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4155) **init_declarator** `*pItem = m_Items.GetAt( nIndex )`
- [L4157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4157) **delete_expression** `delete pItem`
- [L4158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4158) **call_expression** `m_Items.Remove( nIndex )`
- [L4159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4159) **call_expression** `m_Items.GetSize()`
- [L4159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4159) **call_expression** `m_ScrollBar.SetTrackRange( 0, m_Items.GetSize() )`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4160) **binary_expression** `m_nSelected >= (int)m_Items.GetSize()`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4160) **call_expression** `m_Items.GetSize()`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4160) **cast_expression** `(int)m_Items.GetSize()`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4160) **if_statement** `if( m_nSelected >= (int)m_Items.GetSize() )`
- [L4161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4161) **assignment_expression** `m_nSelected = m_Items.GetSize() - 1`
- [L4161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4161) **binary_expression** `m_Items.GetSize() - 1`
- [L4161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4161) **call_expression** `m_Items.GetSize()`
- [L4163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4163) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`


### CDXUTListBox::RemoveItemByText — [L4168–4170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4168-L4170)

`void CDXUTListBox::RemoveItemByText( WCHAR *wszText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CDXUTListBox::RemoveItemByData — [L4174–4176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4174-L4176)

`void CDXUTListBox::RemoveItemByData( void *pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CDXUTListBox::RemoveAllItems — [L4180–4190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4180-L4190)

`void CDXUTListBox::RemoveAllItems()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4182) **binary_expression** `i < m_Items.GetSize()`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4182) **call_expression** `m_Items.GetSize()`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4182) **for_statement** `for( int i = 0; i < m_Items.GetSize(); ++i )`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4182) **init_declarator** `i = 0`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4182) **update_expression** `++i`
- [L4184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4184) **call_expression** `m_Items.GetAt( i )`
- [L4184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4184) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4185) **delete_expression** `delete pItem`
- [L4188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4188) **call_expression** `m_Items.RemoveAll()`
- [L4189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4189) **call_expression** `m_ScrollBar.SetTrackRange( 0, 1 )`


### CDXUTListBox::GetItem — [L4194–4200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4194-L4200)

`DXUTListBoxItem *CDXUTListBox::GetItem( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4196) **binary_expression** `nIndex < 0`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4196) **binary_expression** `nIndex < 0 \|\| nIndex >= (int)m_Items.GetSize()`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4196) **binary_expression** `nIndex >= (int)m_Items.GetSize()`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4196) **call_expression** `m_Items.GetSize()`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4196) **cast_expression** `(int)m_Items.GetSize()`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4196) **if_statement** `if( nIndex < 0 \|\| nIndex >= (int)m_Items.GetSize() )`
- [L4197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4197) **return_statement** `return NULL;`
- [L4199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4199) **return_statement** `return m_Items[nIndex];`


### CDXUTListBox::GetSelectedIndex — [L4210–4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4210-L4233)

`int CDXUTListBox::GetSelectedIndex( int nPreviousSelected )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4212) **binary_expression** `nPreviousSelected < -1`
- [L4212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4212) **if_statement** `if( nPreviousSelected < -1 )`
- [L4213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4213) **return_statement** `return -1;`
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4215) **binary_expression** `m_dwStyle & MULTISELECTION`
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4215) **if_statement** `if( m_dwStyle & MULTISELECTION )`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4218) **binary_expression** `i < (int)m_Items.GetSize()`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4218) **binary_expression** `nPreviousSelected + 1`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4218) **call_expression** `m_Items.GetSize()`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4218) **cast_expression** `(int)m_Items.GetSize()`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4218) **for_statement** `for( int i = nPreviousSelected + 1; i < (int)m_Items.GetSize(); ++i )`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4218) **init_declarator** `i = nPreviousSelected + 1`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4218) **update_expression** `++i`
- [L4220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4220) **call_expression** `m_Items.GetAt( i )`
- [L4220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4220) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4222) **if_statement** `if( pItem->bSelected )`
- [L4223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4223) **return_statement** `return i;`
- [L4226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4226) **return_statement** `return -1;`
- [L4231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4231) **return_statement** `return m_nSelected;`


### CDXUTListBox::SelectItem — [L4237–4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4237-L4269)

`void CDXUTListBox::SelectItem( int nNewIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4240) **binary_expression** `m_Items.GetSize() == 0`
- [L4240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4240) **call_expression** `m_Items.GetSize()`
- [L4240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4240) **if_statement** `if( m_Items.GetSize() == 0 )`
- [L4241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4241) **return_statement** `return;`
- [L4243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4243) **init_declarator** `nOldSelected = m_nSelected`
- [L4246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4246) **assignment_expression** `m_nSelected = nNewIndex`
- [L4249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4249) **binary_expression** `m_nSelected < 0`
- [L4249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4249) **if_statement** `if( m_nSelected < 0 )`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4250) **assignment_expression** `m_nSelected = 0`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4251) **binary_expression** `m_nSelected >= (int)m_Items.GetSize()`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4251) **call_expression** `m_Items.GetSize()`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4251) **cast_expression** `(int)m_Items.GetSize()`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4251) **if_statement** `if( m_nSelected >= (int)m_Items.GetSize() )`
- [L4252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4252) **assignment_expression** `m_nSelected = m_Items.GetSize() - 1`
- [L4252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4252) **binary_expression** `m_Items.GetSize() - 1`
- [L4252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4252) **call_expression** `m_Items.GetSize()`
- [L4254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4254) **binary_expression** `nOldSelected != m_nSelected`
- [L4254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4254) **if_statement** `if( nOldSelected != m_nSelected )`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4256) **binary_expression** `m_dwStyle & MULTISELECTION`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4256) **if_statement** `if( m_dwStyle & MULTISELECTION )`
- [L4258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4258) **assignment_expression** `m_Items[m_nSelected]->bSelected = true`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4262) **assignment_expression** `m_nSelStart = m_nSelected`
- [L4265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4265) **call_expression** `m_ScrollBar.ShowItem( m_nSelected )`
- [L4268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4268) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`


### CDXUTListBox::HandleKeyboard — [L4273–4363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4273-L4363)

`bool CDXUTListBox::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4275) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L4275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4275) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L4275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4275) **unary_expression** `!m_bEnabled`
- [L4275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4275) **unary_expression** `!m_bVisible`
- [L4276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4276) **return_statement** `return false;`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4279) **call_expression** `m_ScrollBar.HandleKeyboard( uMsg, wParam, lParam )`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4279) **if_statement** `if( m_ScrollBar.HandleKeyboard( uMsg, wParam, lParam ) )`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4280) **return_statement** `return true;`
- [L4282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4282) **switch_statement** `switch( uMsg )`
- [L4284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4284) **case_statement** `case WM_KEYDOWN`
- [L4285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4285) **switch_statement** `switch( wParam )`
- [L4287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4287) **case_statement** `case VK_UP`
- [L4288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4288) **case_statement** `case VK_DOWN`
- [L4289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4289) **case_statement** `case VK_NEXT`
- [L4290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4290) **case_statement** `case VK_PRIOR`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4291) **case_statement** `case VK_HOME`
- [L4292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4292) **case_statement** `case VK_END`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4295) **binary_expression** `m_Items.GetSize() == 0`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4295) **call_expression** `m_Items.GetSize()`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4295) **if_statement** `if( m_Items.GetSize() == 0 )`
- [L4296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4296) **return_statement** `return true;`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4298) **init_declarator** `nOldSelected = m_nSelected`
- [L4301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4301) **switch_statement** `switch( wParam )`
- [L4303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4303) **break_statement** `break;`
- [L4303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4303) **case_statement** `case VK_UP`
- [L4303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4303) **update_expression** `--m_nSelected`
- [L4304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4304) **break_statement** `break;`
- [L4304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4304) **case_statement** `case VK_DOWN`
- [L4304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4304) **update_expression** `++m_nSelected`
- [L4305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4305) **assignment_expression** `m_nSelected += m_ScrollBar.GetPageSize() - 1`
- [L4305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4305) **binary_expression** `m_ScrollBar.GetPageSize() - 1`
- [L4305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4305) **break_statement** `break;`
- [L4305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4305) **call_expression** `m_ScrollBar.GetPageSize()`
- [L4305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4305) **case_statement** `case VK_NEXT`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4306) **assignment_expression** `m_nSelected -= m_ScrollBar.GetPageSize() - 1`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4306) **binary_expression** `m_ScrollBar.GetPageSize() - 1`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4306) **break_statement** `break;`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4306) **call_expression** `m_ScrollBar.GetPageSize()`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4306) **case_statement** `case VK_PRIOR`
- [L4307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4307) **assignment_expression** `m_nSelected = 0`
- [L4307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4307) **break_statement** `break;`
- [L4307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4307) **case_statement** `case VK_HOME`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4308) **assignment_expression** `m_nSelected = m_Items.GetSize() - 1`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4308) **binary_expression** `m_Items.GetSize() - 1`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4308) **break_statement** `break;`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4308) **call_expression** `m_Items.GetSize()`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4308) **case_statement** `case VK_END`
- [L4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4312) **binary_expression** `m_nSelected < 0`
- [L4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4312) **if_statement** `if( m_nSelected < 0 )`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4313) **assignment_expression** `m_nSelected = 0`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4314) **binary_expression** `m_nSelected >= (int)m_Items.GetSize()`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4314) **call_expression** `m_Items.GetSize()`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4314) **cast_expression** `(int)m_Items.GetSize()`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4314) **if_statement** `if( m_nSelected >= (int)m_Items.GetSize() )`
- [L4315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4315) **assignment_expression** `m_nSelected = m_Items.GetSize() - 1`
- [L4315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4315) **binary_expression** `m_Items.GetSize() - 1`
- [L4315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4315) **call_expression** `m_Items.GetSize()`
- [L4317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4317) **binary_expression** `nOldSelected != m_nSelected`
- [L4317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4317) **if_statement** `if( nOldSelected != m_nSelected )`
- [L4319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4319) **binary_expression** `m_dwStyle & MULTISELECTION`
- [L4319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4319) **if_statement** `if( m_dwStyle & MULTISELECTION )`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4324) **binary_expression** `i < (int)m_Items.GetSize()`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4324) **call_expression** `m_Items.GetSize()`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4324) **cast_expression** `(int)m_Items.GetSize()`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4324) **for_statement** `for( int i = 0; i < (int)m_Items.GetSize(); ++i )`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4324) **init_declarator** `i = 0`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4324) **update_expression** `++i`
- [L4326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4326) **init_declarator** `*pItem = m_Items[i]`
- [L4327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4327) **assignment_expression** `pItem->bSelected = false`
- [L4330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4330) **binary_expression** `GetKeyState( VK_SHIFT ) < 0`
- [L4330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4330) **call_expression** `GetKeyState( VK_SHIFT )`
- [L4330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4330) **if_statement** `if( GetKeyState( VK_SHIFT ) < 0 )`
- [L4334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4334) **call_expression** `__max( m_nSelStart, m_nSelected )`
- [L4334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4334) **init_declarator** `nEnd = __max( m_nSelStart, m_nSelected )`
- [L4336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4336) **binary_expression** `n <= nEnd`
- [L4336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4336) **call_expression** `__min( m_nSelStart, m_nSelected )`
- [L4336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4336) **for_statement** `for( int n = __min( m_nSelStart, m_nSelected ); n <= nEnd; ++n )`
- [L4336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4336) **init_declarator** `n = __min( m_nSelStart, m_nSelected )`
- [L4336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4336) **update_expression** `++n`
- [L4337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4337) **assignment_expression** `m_Items[n]->bSelected = true`
- [L4341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4341) **assignment_expression** `m_Items[m_nSelected]->bSelected = true`
- [L4344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4344) **assignment_expression** `m_nSelStart = m_nSelected`
- [L4347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4347) **assignment_expression** `m_nSelStart = m_nSelected`
- [L4351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4351) **call_expression** `m_ScrollBar.ShowItem( m_nSelected )`
- [L4355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4355) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`
- [L4357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4357) **return_statement** `return true;`
- [L4359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4359) **break_statement** `break;`
- [L4362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4362) **return_statement** `return false;`


### CDXUTListBox::HandleMouse — [L4367–4581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4367-L4581)

`bool CDXUTListBox::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4369) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L4369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4369) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L4369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4369) **unary_expression** `!m_bEnabled`
- [L4369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4369) **unary_expression** `!m_bVisible`
- [L4370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4370) **return_statement** `return false;`
- [L4373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4373) **binary_expression** `WM_LBUTTONDOWN == uMsg`
- [L4373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4373) **if_statement** `if( WM_LBUTTONDOWN == uMsg )`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4374) **if_statement** `if( !m_bHasFocus )`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4374) **unary_expression** `!m_bHasFocus`
- [L4375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4375) **call_expression** `m_pDialog->RequestFocus( this )`
- [L4378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4378) **call_expression** `m_ScrollBar.HandleMouse( uMsg, pt, wParam, lParam )`
- [L4378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4378) **if_statement** `if( m_ScrollBar.HandleMouse( uMsg, pt, wParam, lParam ) )`
- [L4379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4379) **return_statement** `return true;`
- [L4381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4381) **switch_statement** `switch( uMsg )`
- [L4383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4383) **case_statement** `case WM_LBUTTONDOWN`
- [L4384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4384) **case_statement** `case WM_LBUTTONDBLCLK`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4386) **binary_expression** `m_Items.GetSize() > 0`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4386) **binary_expression** `m_Items.GetSize() > 0 && PtInRect( &m_rcSelection, pt )`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4386) **call_expression** `PtInRect( &m_rcSelection, pt )`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4386) **call_expression** `m_Items.GetSize()`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4386) **if_statement** `if( m_Items.GetSize() > 0 && PtInRect( &m_rcSelection, pt ) )`
- [L4391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4391) **if_statement** `if( m_nTextHeight )`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4392) **assignment_expression** `nClicked = m_ScrollBar.GetTrackPos() + ( pt.y - m_rcText.top ) / m_nTextHeight`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4392) **binary_expression** `( pt.y - m_rcText.top ) / m_nTextHeight`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4392) **binary_expression** `m_ScrollBar.GetTrackPos() + ( pt.y - m_rcText.top ) / m_nTextHeight`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4392) **binary_expression** `pt.y - m_rcText.top`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4392) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4394) **assignment_expression** `nClicked = -1`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4398) **binary_expression** `nClicked >= m_ScrollBar.GetTrackPos()`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4398) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4398) **if_statement** `if( nClicked >= m_ScrollBar.GetTrackPos() && nClicked < (int)m_Items.GetSize() && nClicked < m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize() )`
- [L4398–4399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4398-L4399) **binary_expression** `nClicked >= m_ScrollBar.GetTrackPos() && nClicked < (int)m_Items.GetSize()`
- [L4398–4400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4398-L4400) **binary_expression** `nClicked >= m_ScrollBar.GetTrackPos() && nClicked < (int)m_Items.GetSize() && nClicked < m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4399) **binary_expression** `nClicked < (int)m_Items.GetSize()`
- [L4399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4399) **call_expression** `m_Items.GetSize()`
- [L4399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4399) **cast_expression** `(int)m_Items.GetSize()`
- [L4400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4400) **binary_expression** `m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4400) **binary_expression** `nClicked < m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4400) **call_expression** `m_ScrollBar.GetPageSize()`
- [L4400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4400) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4402) **call_expression** `DXUTGetHWND()`
- [L4402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4402) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L4403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4403) **assignment_expression** `m_bDrag = true`
- [L4408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4408) **binary_expression** `uMsg == WM_LBUTTONDBLCLK`
- [L4408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4408) **if_statement** `if( uMsg == WM_LBUTTONDBLCLK )`
- [L4410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4410) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_ITEM_DBLCLK, true, this )`
- [L4411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4411) **return_statement** `return true;`
- [L4414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4414) **assignment_expression** `m_nSelected = nClicked`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4415) **binary_expression** `wParam & MK_SHIFT`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4415) **if_statement** `if( !( wParam & MK_SHIFT ) )`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4415) **unary_expression** `!( wParam & MK_SHIFT )`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4416) **assignment_expression** `m_nSelStart = m_nSelected`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4421) **binary_expression** `m_dwStyle & MULTISELECTION`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4421) **if_statement** `if( m_dwStyle & MULTISELECTION )`
- [L4425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4425) **call_expression** `m_Items.GetAt( m_nSelected )`
- [L4425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4425) **init_declarator** `*pSelItem = m_Items.GetAt( m_nSelected )`
- [L4426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4426) **binary_expression** `( wParam & (MK_SHIFT\|MK_CONTROL) ) == MK_CONTROL`
- [L4426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4426) **binary_expression** `MK_SHIFT\|MK_CONTROL`
- [L4426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4426) **binary_expression** `wParam & (MK_SHIFT\|MK_CONTROL)`
- [L4426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4426) **if_statement** `if( ( wParam & (MK_SHIFT\|MK_CONTROL) ) == MK_CONTROL )`
- [L4430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4430) **assignment_expression** `pSelItem->bSelected = !pSelItem->bSelected`
- [L4430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4430) **unary_expression** `!pSelItem->bSelected`
- [L4432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4432) **binary_expression** `( wParam & (MK_SHIFT\|MK_CONTROL) ) == MK_SHIFT`
- [L4432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4432) **binary_expression** `MK_SHIFT\|MK_CONTROL`
- [L4432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4432) **binary_expression** `wParam & (MK_SHIFT\|MK_CONTROL)`
- [L4432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4432) **if_statement** `if( ( wParam & (MK_SHIFT\|MK_CONTROL) ) == MK_SHIFT )`
- [L4438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4438) **call_expression** `__min( m_nSelStart, m_nSelected )`
- [L4438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4438) **init_declarator** `nBegin = __min( m_nSelStart, m_nSelected )`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4439) **call_expression** `__max( m_nSelStart, m_nSelected )`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4439) **init_declarator** `nEnd = __max( m_nSelStart, m_nSelected )`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4441) **binary_expression** `i < nBegin`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4441) **for_statement** `for( int i = 0; i < nBegin; ++i )`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4441) **init_declarator** `i = 0`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4441) **update_expression** `++i`
- [L4443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4443) **call_expression** `m_Items.GetAt( i )`
- [L4443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4443) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4444) **assignment_expression** `pItem->bSelected = false`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4447) **binary_expression** `i < (int)m_Items.GetSize()`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4447) **binary_expression** `nEnd + 1`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4447) **call_expression** `m_Items.GetSize()`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4447) **cast_expression** `(int)m_Items.GetSize()`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4447) **for_statement** `for( int i = nEnd + 1; i < (int)m_Items.GetSize(); ++i )`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4447) **init_declarator** `i = nEnd + 1`
- [L4447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4447) **update_expression** `++i`
- [L4449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4449) **call_expression** `m_Items.GetAt( i )`
- [L4449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4449) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4450) **assignment_expression** `pItem->bSelected = false`
- [L4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4453) **binary_expression** `i <= nEnd`
- [L4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4453) **for_statement** `for( int i = nBegin; i <= nEnd; ++i )`
- [L4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4453) **init_declarator** `i = nBegin`
- [L4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4453) **update_expression** `++i`
- [L4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4455) **call_expression** `m_Items.GetAt( i )`
- [L4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4455) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4456) **assignment_expression** `pItem->bSelected = true`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4459) **binary_expression** `( wParam & (MK_SHIFT\|MK_CONTROL) ) == ( MK_SHIFT\|MK_CONTROL )`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4459) **binary_expression** `MK_SHIFT\|MK_CONTROL`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4459) **binary_expression** `wParam & (MK_SHIFT\|MK_CONTROL)`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4459) **if_statement** `if( ( wParam & (MK_SHIFT\|MK_CONTROL) ) == ( MK_SHIFT\|MK_CONTROL ) )`
- [L4468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4468) **call_expression** `__min( m_nSelStart, m_nSelected )`
- [L4468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4468) **init_declarator** `nBegin = __min( m_nSelStart, m_nSelected )`
- [L4469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4469) **call_expression** `__max( m_nSelStart, m_nSelected )`
- [L4469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4469) **init_declarator** `nEnd = __max( m_nSelStart, m_nSelected )`
- [L4473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4473) **call_expression** `m_Items.GetAt( m_nSelStart )`
- [L4473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4473) **init_declarator** `bLastSelected = m_Items.GetAt( m_nSelStart )->bSelected`
- [L4474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4474) **binary_expression** `i < nEnd`
- [L4474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4474) **binary_expression** `nBegin + 1`
- [L4474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4474) **for_statement** `for( int i = nBegin + 1; i < nEnd; ++i )`
- [L4474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4474) **init_declarator** `i = nBegin + 1`
- [L4474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4474) **update_expression** `++i`
- [L4476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4476) **call_expression** `m_Items.GetAt( i )`
- [L4476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4476) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4477) **assignment_expression** `pItem->bSelected = bLastSelected`
- [L4480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4480) **assignment_expression** `pSelItem->bSelected = true`
- [L4485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4485) **assignment_expression** `m_nSelected = m_nSelStart`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4492) **binary_expression** `i < (int)m_Items.GetSize()`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4492) **call_expression** `m_Items.GetSize()`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4492) **cast_expression** `(int)m_Items.GetSize()`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4492) **for_statement** `for( int i = 0; i < (int)m_Items.GetSize(); ++i )`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4492) **init_declarator** `i = 0`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4492) **update_expression** `++i`
- [L4494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4494) **call_expression** `m_Items.GetAt( i )`
- [L4494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4494) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4495) **assignment_expression** `pItem->bSelected = false`
- [L4498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4498) **assignment_expression** `pSelItem->bSelected = true`
- [L4502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4502) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`
- [L4505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4505) **return_statement** `return true;`
- [L4507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4507) **break_statement** `break;`
- [L4509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4509) **case_statement** `case WM_LBUTTONUP`
- [L4511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4511) **call_expression** `ReleaseCapture()`
- [L4512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4512) **assignment_expression** `m_bDrag = false`
- [L4514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4514) **binary_expression** `m_nSelected != -1`
- [L4514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4514) **if_statement** `if( m_nSelected != -1 )`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4518) **call_expression** `__max( m_nSelStart, m_nSelected )`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4518) **init_declarator** `nEnd = __max( m_nSelStart, m_nSelected )`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4520) **binary_expression** `__min( m_nSelStart, m_nSelected ) + 1`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4520) **binary_expression** `n < nEnd`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4520) **call_expression** `__min( m_nSelStart, m_nSelected )`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4520) **for_statement** `for( int n = __min( m_nSelStart, m_nSelected ) + 1; n < nEnd; ++n )`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4520) **init_declarator** `n = __min( m_nSelStart, m_nSelected ) + 1`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4520) **update_expression** `++n`
- [L4521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4521) **assignment_expression** `m_Items[n]->bSelected = m_Items[m_nSelStart]->bSelected`
- [L4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4522) **assignment_expression** `m_Items[m_nSelected]->bSelected = m_Items[m_nSelStart]->bSelected`
- [L4527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4527) **binary_expression** `m_nSelStart != m_nSelected`
- [L4527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4527) **if_statement** `if( m_nSelStart != m_nSelected )`
- [L4528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4528) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`
- [L4530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4530) **return_statement** `return false;`
- [L4533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4533) **case_statement** `case WM_MOUSEMOVE`
- [L4534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4534) **if_statement** `if( m_bDrag )`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4539) **if_statement** `if( m_nTextHeight )`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4540) **assignment_expression** `nItem = m_ScrollBar.GetTrackPos() + ( pt.y - m_rcText.top ) / m_nTextHeight`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4540) **binary_expression** `( pt.y - m_rcText.top ) / m_nTextHeight`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4540) **binary_expression** `m_ScrollBar.GetTrackPos() + ( pt.y - m_rcText.top ) / m_nTextHeight`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4540) **binary_expression** `pt.y - m_rcText.top`
- [L4540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4540) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4542) **assignment_expression** `nItem = -1`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4546) **binary_expression** `nItem >= (int)m_ScrollBar.GetTrackPos()`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4546) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4546) **cast_expression** `(int)m_ScrollBar.GetTrackPos()`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4546) **if_statement** `if( nItem >= (int)m_ScrollBar.GetTrackPos() && nItem < (int)m_Items.GetSize() && nItem < m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize() )`
- [L4546–4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4546-L4547) **binary_expression** `nItem >= (int)m_ScrollBar.GetTrackPos() && nItem < (int)m_Items.GetSize()`
- [L4546–4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4546-L4548) **binary_expression** `nItem >= (int)m_ScrollBar.GetTrackPos() && nItem < (int)m_Items.GetSize() && nItem < m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4547) **binary_expression** `nItem < (int)m_Items.GetSize()`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4547) **call_expression** `m_Items.GetSize()`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4547) **cast_expression** `(int)m_Items.GetSize()`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4548) **binary_expression** `m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4548) **binary_expression** `nItem < m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4548) **call_expression** `m_ScrollBar.GetPageSize()`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4548) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4550) **assignment_expression** `m_nSelected = nItem`
- [L4551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4551) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`
- [L4553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4553) **binary_expression** `nItem < (int)m_ScrollBar.GetTrackPos()`
- [L4553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4553) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4553) **cast_expression** `(int)m_ScrollBar.GetTrackPos()`
- [L4553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4553) **if_statement** `if( nItem < (int)m_ScrollBar.GetTrackPos() )`
- [L4556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4556) **call_expression** `m_ScrollBar.Scroll( -1 )`
- [L4557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4557) **assignment_expression** `m_nSelected = m_ScrollBar.GetTrackPos()`
- [L4557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4557) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4558) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4560) **binary_expression** `m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4560) **binary_expression** `nItem >= m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4560) **call_expression** `m_ScrollBar.GetPageSize()`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4560) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4560) **if_statement** `if( nItem >= m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize() )`
- [L4563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4563) **call_expression** `m_ScrollBar.Scroll( 1 )`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **assignment_expression** `m_nSelected = __min( (int)m_Items.GetSize(), m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize() ) - 1`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **binary_expression** `__min( (int)m_Items.GetSize(), m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize() ) - 1`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **binary_expression** `m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize()`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **call_expression** `__min( (int)m_Items.GetSize(), m_ScrollBar.GetTrackPos() + m_ScrollBar.GetPageSize() )`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **call_expression** `m_Items.GetSize()`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **call_expression** `m_ScrollBar.GetPageSize()`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4564) **cast_expression** `(int)m_Items.GetSize()`
- [L4565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4565) **call_expression** `m_pDialog->SendEvent( EVENT_LISTBOX_SELECTION, true, this )`
- [L4568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4568) **break_statement** `break;`
- [L4570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4570) **case_statement** `case WM_MOUSEWHEEL`
- [L4573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4573) **call_expression** `SystemParametersInfo( SPI_GETWHEELSCROLLLINES, 0, &uLines, 0 )`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4574) **binary_expression** `int((short)HIWORD(wParam)) / WHEEL_DELTA`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4574) **binary_expression** `int((short)HIWORD(wParam)) / WHEEL_DELTA * uLines`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4574) **call_expression** `HIWORD(wParam)`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4574) **call_expression** `int((short)HIWORD(wParam))`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4574) **cast_expression** `(short)HIWORD(wParam)`
- [L4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4574) **init_declarator** `nScrollAmount = int((short)HIWORD(wParam)) / WHEEL_DELTA * uLines`
- [L4575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4575) **call_expression** `m_ScrollBar.Scroll( -nScrollAmount )`
- [L4575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4575) **unary_expression** `-nScrollAmount`
- [L4576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4576) **return_statement** `return true;`
- [L4580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4580) **return_statement** `return false;`


### CDXUTListBox::Render — [L4585–4664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4585-L4664)

`void CDXUTListBox::Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4587) **binary_expression** `m_bVisible == false`
- [L4587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4587) **if_statement** `if( m_bVisible == false )`
- [L4588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4588) **return_statement** `return;`
- [L4590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4590) **call_expression** `m_Elements.GetAt( 0 )`
- [L4590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4590) **init_declarator** `* pElement = m_Elements.GetAt( 0 )`
- [L4591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4591) **call_expression** `pElement->TextureColor.Blend( DXUT_STATE_NORMAL, fElapsedTime )`
- [L4592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4592) **call_expression** `pElement->FontColor.Blend( DXUT_STATE_NORMAL, fElapsedTime )`
- [L4594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4594) **call_expression** `m_Elements.GetAt( 1 )`
- [L4594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4594) **init_declarator** `* pSelElement = m_Elements.GetAt( 1 )`
- [L4595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4595) **call_expression** `pSelElement->TextureColor.Blend( DXUT_STATE_NORMAL, fElapsedTime )`
- [L4596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4596) **call_expression** `pSelElement->FontColor.Blend( DXUT_STATE_NORMAL, fElapsedTime )`
- [L4598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4598) **call_expression** `m_pDialog->DrawSprite( pElement, &m_rcBoundingBox )`
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4601) **binary_expression** `m_Items.GetSize() > 0`
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4601) **call_expression** `m_Items.GetSize()`
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4601) **if_statement** `if( m_Items.GetSize() > 0 )`
- [L4604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4604) **init_declarator** `rc = m_rcText`
- [L4605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4605) **init_declarator** `rcSel = m_rcSelection`
- [L4606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4606) **assignment_expression** `rc.bottom = rc.top + m_pDialog->GetManager()->GetFontNode( pElement->iFont )->nHeight`
- [L4606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4606) **binary_expression** `rc.top + m_pDialog->GetManager()->GetFontNode( pElement->iFont )->nHeight`
- [L4606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4606) **call_expression** `m_pDialog->GetManager()`
- [L4606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4606) **call_expression** `m_pDialog->GetManager()->GetFontNode( pElement->iFont )`
- [L4609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4609) **assignment_expression** `m_nTextHeight = rc.bottom - rc.top`
- [L4609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4609) **binary_expression** `rc.bottom - rc.top`
- [L4612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4612) **if_statement** `if( !bSBInit )`
- [L4612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4612) **unary_expression** `!bSBInit`
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4615) **if_statement** `if( m_nTextHeight )`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4616) **binary_expression** `RectHeight( m_rcText ) / m_nTextHeight`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4616) **call_expression** `RectHeight( m_rcText )`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4616) **call_expression** `m_ScrollBar.SetPageSize( RectHeight( m_rcText ) / m_nTextHeight )`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4618) **call_expression** `RectHeight( m_rcText )`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4618) **call_expression** `m_ScrollBar.SetPageSize( RectHeight( m_rcText ) )`
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4619) **assignment_expression** `bSBInit = true`
- [L4622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4622) **assignment_expression** `rc.right = m_rcText.right`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4623) **binary_expression** `i < (int)m_Items.GetSize()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4623) **call_expression** `m_Items.GetSize()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4623) **call_expression** `m_ScrollBar.GetTrackPos()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4623) **cast_expression** `(int)m_Items.GetSize()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4623) **for_statement** `for( int i = m_ScrollBar.GetTrackPos(); i < (int)m_Items.GetSize(); ++i )`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4623) **init_declarator** `i = m_ScrollBar.GetTrackPos()`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4623) **update_expression** `++i`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4625) **binary_expression** `rc.bottom > m_rcText.bottom`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4625) **if_statement** `if( rc.bottom > m_rcText.bottom )`
- [L4626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4626) **break_statement** `break;`
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4628) **call_expression** `m_Items.GetAt( i )`
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4628) **init_declarator** `*pItem = m_Items.GetAt( i )`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4632) **init_declarator** `bSelectedStyle = false`
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4634) **binary_expression** `!( m_dwStyle & MULTISELECTION ) && i == m_nSelected`
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4634) **binary_expression** `i == m_nSelected`
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4634) **binary_expression** `m_dwStyle & MULTISELECTION`
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4634) **if_statement** `if( !( m_dwStyle & MULTISELECTION ) && i == m_nSelected )`
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4634) **unary_expression** `!( m_dwStyle & MULTISELECTION )`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4635) **assignment_expression** `bSelectedStyle = true`
- [L4637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4637) **binary_expression** `m_dwStyle & MULTISELECTION`
- [L4637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4637) **if_statement** `if( m_dwStyle & MULTISELECTION )`
- [L4639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4639) **if_statement** `if( m_bDrag && ( ( i >= m_nSelected && i < m_nSelStart ) \|\| ( i <= m_nSelected && i > m_nSelStart ) ) )`
- [L4639–4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4639-L4641) **binary_expression** `m_bDrag && ( ( i >= m_nSelected && i < m_nSelStart ) \|\| ( i <= m_nSelected && i > m_nSelStart ) )`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4640) **binary_expression** `i < m_nSelStart`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4640) **binary_expression** `i >= m_nSelected`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4640) **binary_expression** `i >= m_nSelected && i < m_nSelStart`
- [L4640–4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4640-L4641) **binary_expression** `( i >= m_nSelected && i < m_nSelStart ) \|\| ( i <= m_nSelected && i > m_nSelStart )`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4641) **binary_expression** `i <= m_nSelected`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4641) **binary_expression** `i <= m_nSelected && i > m_nSelStart`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4641) **binary_expression** `i > m_nSelStart`
- [L4642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4642) **assignment_expression** `bSelectedStyle = m_Items[m_nSelStart]->bSelected`
- [L4644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4644) **if_statement** `if( pItem->bSelected )`
- [L4645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4645) **assignment_expression** `bSelectedStyle = true`
- [L4648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4648) **if_statement** `if( bSelectedStyle )`
- [L4650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4650) **assignment_expression** `rcSel.bottom = rc.bottom`
- [L4650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4650) **assignment_expression** `rcSel.top = rc.top`
- [L4651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4651) **call_expression** `m_pDialog->DrawSprite( pSelElement, &rcSel )`
- [L4652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4652) **call_expression** `m_pDialog->DrawText( pItem->strText, pSelElement, &rc )`
- [L4655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4655) **call_expression** `m_pDialog->DrawText( pItem->strText, pElement, &rc )`
- [L4657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4657) **call_expression** `OffsetRect( &rc, 0, m_nTextHeight )`
- [L4663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4663) **call_expression** `m_ScrollBar.Render( pd3dDevice, fElapsedTime )`


### CDXUTEditBox::CDXUTEditBox — [L4689–4710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4689-L4710)

`CDXUTEditBox::CDXUTEditBox( CDXUTDialog *pDialog )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4691) **assignment_expression** `m_Type = DXUT_CONTROL_EDITBOX`
- [L4692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4692) **assignment_expression** `m_pDialog = pDialog`
- [L4694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4694) **assignment_expression** `m_nBorder = 5`
- [L4695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4695) **assignment_expression** `m_nSpacing = 4`
- [L4697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4697) **assignment_expression** `m_bCaretOn = true`
- [L4698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4698) **assignment_expression** `m_dfBlink = GetCaretBlinkTime() * 0.001f`
- [L4698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4698) **binary_expression** `GetCaretBlinkTime() * 0.001f`
- [L4698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4698) **call_expression** `GetCaretBlinkTime()`
- [L4699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4699) **assignment_expression** `m_dfLastBlink = DXUTGetGlobalTimer()->GetAbsoluteTime()`
- [L4699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4699) **call_expression** `DXUTGetGlobalTimer()`
- [L4699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4699) **call_expression** `DXUTGetGlobalTimer()->GetAbsoluteTime()`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4700) **assignment_expression** `s_bHideCaret = false`
- [L4701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4701) **assignment_expression** `m_nFirstVisible = 0`
- [L4702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4702) **assignment_expression** `m_TextColor = D3DCOLOR_ARGB( 255, 16, 16, 16 )`
- [L4702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4702) **call_expression** `D3DCOLOR_ARGB( 255, 16, 16, 16 )`
- [L4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4703) **assignment_expression** `m_SelTextColor = D3DCOLOR_ARGB( 255, 255, 255, 255 )`
- [L4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4703) **call_expression** `D3DCOLOR_ARGB( 255, 255, 255, 255 )`
- [L4704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4704) **assignment_expression** `m_SelBkColor = D3DCOLOR_ARGB( 255, 40, 50, 92 )`
- [L4704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4704) **call_expression** `D3DCOLOR_ARGB( 255, 40, 50, 92 )`
- [L4705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4705) **assignment_expression** `m_CaretColor = D3DCOLOR_ARGB( 255, 0, 0, 0 )`
- [L4705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4705) **call_expression** `D3DCOLOR_ARGB( 255, 0, 0, 0 )`
- [L4706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4706) **assignment_expression** `m_nCaret = m_nSelStart = 0`
- [L4706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4706) **assignment_expression** `m_nSelStart = 0`
- [L4707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4707) **assignment_expression** `m_bInsertMode = true`
- [L4709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4709) **assignment_expression** `m_bMouseDrag = false`


### CDXUTEditBox::~CDXUTEditBox — [L4714–4716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4714-L4716)

`CDXUTEditBox::~CDXUTEditBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CDXUTEditBox::PlaceCaret — [L4723–4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4723-L4767)

`void CDXUTEditBox::PlaceCaret( int nCP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4725) **binary_expression** `nCP <= m_Buffer.GetTextSize()`
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4725) **binary_expression** `nCP >= 0`
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4725) **binary_expression** `nCP >= 0 && nCP <= m_Buffer.GetTextSize()`
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4725) **call_expression** `assert( nCP >= 0 && nCP <= m_Buffer.GetTextSize() )`
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4725) **call_expression** `m_Buffer.GetTextSize()`
- [L4726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4726) **assignment_expression** `m_nCaret = nCP`
- [L4730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4730) **call_expression** `m_Buffer.CPtoX( m_nFirstVisible, FALSE, &nX1st )`
- [L4731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4731) **call_expression** `m_Buffer.CPtoX( nCP, FALSE, &nX )`
- [L4733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4733) **binary_expression** `nCP == m_Buffer.GetTextSize()`
- [L4733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4733) **call_expression** `m_Buffer.GetTextSize()`
- [L4733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4733) **if_statement** `if( nCP == m_Buffer.GetTextSize() )`
- [L4734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4734) **assignment_expression** `nX2 = nX`
- [L4736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4736) **call_expression** `m_Buffer.CPtoX( nCP, TRUE, &nX2 )`
- [L4740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4740) **binary_expression** `nX < nX1st`
- [L4740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4740) **if_statement** `if( nX < nX1st )`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4743) **assignment_expression** `m_nFirstVisible = nCP`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4748) **binary_expression** `nX1st + RectWidth( m_rcText )`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4748) **binary_expression** `nX2 > nX1st + RectWidth( m_rcText )`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4748) **call_expression** `RectWidth( m_rcText )`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4748) **if_statement** `if( nX2 > nX1st + RectWidth( m_rcText ) )`
- [L4751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4751) **binary_expression** `nX2 - RectWidth( m_rcText )`
- [L4751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4751) **call_expression** `RectWidth( m_rcText )`
- [L4751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4751) **init_declarator** `nXNewLeft = nX2 - RectWidth( m_rcText )`
- [L4755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4755) **call_expression** `m_Buffer.XtoCP( nXNewLeft, &nCPNew1st, &nNewTrail )`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4761) **call_expression** `m_Buffer.CPtoX( nCPNew1st, FALSE, &nXNew1st )`
- [L4762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4762) **binary_expression** `nXNew1st < nXNewLeft`
- [L4762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4762) **if_statement** `if( nXNew1st < nXNewLeft )`
- [L4763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4763) **update_expression** `++nCPNew1st`
- [L4765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4765) **assignment_expression** `m_nFirstVisible = nCPNew1st`


### CDXUTEditBox::ClearText — [L4771–4777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4771-L4777)

`void CDXUTEditBox::ClearText()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4773) **call_expression** `m_Buffer.Clear()`
- [L4774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4774) **assignment_expression** `m_nFirstVisible = 0`
- [L4775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4775) **call_expression** `PlaceCaret( 0 )`
- [L4776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4776) **assignment_expression** `m_nSelStart = 0`


### CDXUTEditBox::SetText — [L4781–4790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4781-L4790)

`void CDXUTEditBox::SetText( LPCWSTR wszText, bool bSelected )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4783) **binary_expression** `wszText != NULL`
- [L4783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4783) **call_expression** `assert( wszText != NULL )`
- [L4785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4785) **call_expression** `m_Buffer.SetText( wszText )`
- [L4786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4786) **assignment_expression** `m_nFirstVisible = 0`
- [L4788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4788) **call_expression** `PlaceCaret( m_Buffer.GetTextSize() )`
- [L4788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4788) **call_expression** `m_Buffer.GetTextSize()`
- [L4789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4789) **assignment_expression** `m_nSelStart = bSelected ? 0 : m_nCaret`
- [L4789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4789) **conditional_expression** `bSelected ? 0 : m_nCaret`


### CDXUTEditBox::GetTextCopy — [L4794–4801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4794-L4801)

`HRESULT CDXUTEditBox::GetTextCopy( LPWSTR strDest, UINT bufferCount )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4796) **call_expression** `assert( strDest )`
- [L4798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4798) **call_expression** `StringCchCopyW( strDest, bufferCount, m_Buffer.GetBuffer() )`
- [L4798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4798) **call_expression** `m_Buffer.GetBuffer()`
- [L4800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4800) **return_statement** `return S_OK;`


### CDXUTEditBox::DeleteSelectionText — [L4805–4815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4805-L4815)

`void CDXUTEditBox::DeleteSelectionText()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4807) **call_expression** `__min( m_nCaret, m_nSelStart )`
- [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4807) **init_declarator** `nFirst = __min( m_nCaret, m_nSelStart )`
- [L4808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4808) **call_expression** `__max( m_nCaret, m_nSelStart )`
- [L4808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4808) **init_declarator** `nLast = __max( m_nCaret, m_nSelStart )`
- [L4810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4810) **call_expression** `PlaceCaret( nFirst )`
- [L4811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4811) **assignment_expression** `m_nSelStart = m_nCaret`
- [L4813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4813) **binary_expression** `i < nLast`
- [L4813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4813) **for_statement** `for( int i = nFirst; i < nLast; ++i )`
- [L4813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4813) **init_declarator** `i = nFirst`
- [L4813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4813) **update_expression** `++i`
- [L4814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4814) **call_expression** `m_Buffer.RemoveChar( nFirst )`


### CDXUTEditBox::UpdateRects — [L4819–4841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4819-L4841)

`void CDXUTEditBox::UpdateRects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4821) **call_expression** `CDXUTControl::UpdateRects()`
- [L4824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4824) **assignment_expression** `m_rcText = m_rcBoundingBox`
- [L4826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4826) **call_expression** `InflateRect( &m_rcText, -m_nBorder, -m_nBorder )`
- [L4826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4826) **unary_expression** `-m_nBorder`
- [L4829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4829) **assignment_expression** `m_rcRender[0] = m_rcText`
- [L4830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4830) **call_expression** `SetRect( &m_rcRender[1], m_rcBoundingBox.left, m_rcBoundingBox.top, m_rcText.left, m_rcText.top )`
- [L4831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4831) **call_expression** `SetRect( &m_rcRender[2], m_rcText.left, m_rcBoundingBox.top, m_rcText.right, m_rcText.top )`
- [L4832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4832) **call_expression** `SetRect( &m_rcRender[3], m_rcText.right, m_rcBoundingBox.top, m_rcBoundingBox.right, m_rcText.top )`
- [L4833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4833) **call_expression** `SetRect( &m_rcRender[4], m_rcBoundingBox.left, m_rcText.top, m_rcText.left, m_rcText.bottom )`
- [L4834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4834) **call_expression** `SetRect( &m_rcRender[5], m_rcText.right, m_rcText.top, m_rcBoundingBox.right, m_rcText.bottom )`
- [L4835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4835) **call_expression** `SetRect( &m_rcRender[6], m_rcBoundingBox.left, m_rcText.bottom, m_rcText.left, m_rcBoundingBox.bottom )`
- [L4836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4836) **call_expression** `SetRect( &m_rcRender[7], m_rcText.left, m_rcText.bottom, m_rcText.right, m_rcBoundingBox.bottom )`
- [L4837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4837) **call_expression** `SetRect( &m_rcRender[8], m_rcText.right, m_rcText.bottom, m_rcBoundingBox.right, m_rcBoundingBox.bottom )`
- [L4840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4840) **call_expression** `InflateRect( &m_rcText, -m_nSpacing, -m_nSpacing )`
- [L4840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4840) **unary_expression** `-m_nSpacing`


### CDXUTEditBox::CopyToClipboard — [L4844–4871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4844-L4871)

`void CDXUTEditBox::CopyToClipboard()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4847) **binary_expression** `m_nCaret != m_nSelStart`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4847) **binary_expression** `m_nCaret != m_nSelStart && OpenClipboard( NULL )`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4847) **call_expression** `OpenClipboard( NULL )`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4847) **if_statement** `if( m_nCaret != m_nSelStart && OpenClipboard( NULL ) )`
- [L4849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4849) **call_expression** `EmptyClipboard()`
- [L4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4851) **binary_expression** `m_Buffer.GetTextSize() + 1`
- [L4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4851) **binary_expression** `sizeof(WCHAR) * ( m_Buffer.GetTextSize() + 1 )`
- [L4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4851) **call_expression** `GlobalAlloc( GMEM_MOVEABLE, sizeof(WCHAR) * ( m_Buffer.GetTextSize() + 1 ) )`
- [L4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4851) **call_expression** `m_Buffer.GetTextSize()`
- [L4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4851) **init_declarator** `hBlock = GlobalAlloc( GMEM_MOVEABLE, sizeof(WCHAR) * ( m_Buffer.GetTextSize() + 1 ) )`
- [L4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4851) **sizeof_expression** `sizeof(WCHAR)`
- [L4852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4852) **if_statement** `if( hBlock )`
- [L4854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4854) **call_expression** `GlobalLock( hBlock )`
- [L4854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4854) **cast_expression** `(WCHAR*)GlobalLock( hBlock )`
- [L4854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4854) **init_declarator** `*pwszText = (WCHAR*)GlobalLock( hBlock )`
- [L4855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4855) **if_statement** `if( pwszText )`
- [L4857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4857) **call_expression** `__min( m_nCaret, m_nSelStart )`
- [L4857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4857) **init_declarator** `nFirst = __min( m_nCaret, m_nSelStart )`
- [L4858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4858) **call_expression** `__max( m_nCaret, m_nSelStart )`
- [L4858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4858) **init_declarator** `nLast = __max( m_nCaret, m_nSelStart )`
- [L4859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4859) **binary_expression** `nLast - nFirst`
- [L4859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4859) **binary_expression** `nLast - nFirst > 0`
- [L4859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4859) **if_statement** `if( nLast - nFirst > 0 )`
- [L4860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4860) **binary_expression** `(nLast - nFirst) * sizeof(WCHAR)`
- [L4860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4860) **binary_expression** `m_Buffer.GetBuffer() + nFirst`
- [L4860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4860) **binary_expression** `nLast - nFirst`
- [L4860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4860) **call_expression** `CopyMemory( pwszText, m_Buffer.GetBuffer() + nFirst, (nLast - nFirst) * sizeof(WCHAR) )`
- [L4860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4860) **call_expression** `m_Buffer.GetBuffer()`
- [L4860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4860) **sizeof_expression** `sizeof(WCHAR)`
- [L4861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4861) **assignment_expression** `pwszText[nLast - nFirst] = L"<string>"`
- [L4861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4861) **binary_expression** `nLast - nFirst`
- [L4862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4862) **call_expression** `GlobalUnlock( hBlock )`
- [L4864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4864) **call_expression** `SetClipboardData( CF_UNICODETEXT, hBlock )`
- [L4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4866) **call_expression** `CloseClipboard()`
- [L4868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4868) **if_statement** `if( hBlock )`
- [L4869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4869) **call_expression** `GlobalFree( hBlock )`


### CDXUTEditBox::PasteFromClipboard — [L4874–4897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4874-L4897)

`void CDXUTEditBox::PasteFromClipboard()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4876) **call_expression** `DeleteSelectionText()`
- [L4878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4878) **call_expression** `OpenClipboard( NULL )`
- [L4878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4878) **if_statement** `if( OpenClipboard( NULL ) )`
- [L4880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4880) **call_expression** `GetClipboardData( CF_UNICODETEXT )`
- [L4880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4880) **init_declarator** `handle = GetClipboardData( CF_UNICODETEXT )`
- [L4881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4881) **if_statement** `if( handle )`
- [L4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4885) **call_expression** `GlobalLock( handle )`
- [L4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4885) **cast_expression** `(WCHAR*)GlobalLock( handle )`
- [L4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4885) **init_declarator** `*pwszText = (WCHAR*)GlobalLock( handle )`
- [L4886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4886) **if_statement** `if( pwszText )`
- [L4889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4889) **call_expression** `m_Buffer.InsertString( m_nCaret, pwszText )`
- [L4889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4889) **if_statement** `if( m_Buffer.InsertString( m_nCaret, pwszText ) )`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4890) **binary_expression** `m_nCaret + lstrlenW( pwszText )`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4890) **call_expression** `PlaceCaret( m_nCaret + lstrlenW( pwszText ) )`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4890) **call_expression** `lstrlenW( pwszText )`
- [L4891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4891) **assignment_expression** `m_nSelStart = m_nCaret`
- [L4892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4892) **call_expression** `GlobalUnlock( handle )`
- [L4895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4895) **call_expression** `CloseClipboard()`


### CDXUTEditBox::HandleKeyboard — [L4901–5024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4901-L5024)

`bool CDXUTEditBox::HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4903) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L4903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4903) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L4903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4903) **unary_expression** `!m_bEnabled`
- [L4903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4903) **unary_expression** `!m_bVisible`
- [L4904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4904) **return_statement** `return false;`
- [L4906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4906) **init_declarator** `bHandled = false`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4908) **switch_statement** `switch( uMsg )`
- [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4910) **case_statement** `case WM_KEYDOWN`
- [L4912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4912) **switch_statement** `switch( wParam )`
- [L4914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4914) **case_statement** `case VK_TAB`
- [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4917) **break_statement** `break;`
- [L4919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4919) **case_statement** `case VK_HOME`
- [L4920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4920) **call_expression** `PlaceCaret( 0 )`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4921) **binary_expression** `GetKeyState( VK_SHIFT ) >= 0`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4921) **call_expression** `GetKeyState( VK_SHIFT )`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4921) **if_statement** `if( GetKeyState( VK_SHIFT ) >= 0 ) // Shift is not down. Update selection // start along with the caret.`
- [L4924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4924) **assignment_expression** `m_nSelStart = m_nCaret`
- [L4925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4925) **call_expression** `ResetCaretBlink()`
- [L4926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4926) **assignment_expression** `bHandled = true`
- [L4927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4927) **break_statement** `break;`
- [L4929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4929) **case_statement** `case VK_END`
- [L4930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4930) **call_expression** `PlaceCaret( m_Buffer.GetTextSize() )`
- [L4930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4930) **call_expression** `m_Buffer.GetTextSize()`
- [L4931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4931) **binary_expression** `GetKeyState( VK_SHIFT ) >= 0`
- [L4931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4931) **call_expression** `GetKeyState( VK_SHIFT )`
- [L4931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4931) **if_statement** `if( GetKeyState( VK_SHIFT ) >= 0 ) // Shift is not down. Update selection // start along with the caret.`
- [L4934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4934) **assignment_expression** `m_nSelStart = m_nCaret`
- [L4935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4935) **call_expression** `ResetCaretBlink()`
- [L4936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4936) **assignment_expression** `bHandled = true`
- [L4937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4937) **break_statement** `break;`
- [L4939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4939) **case_statement** `case VK_INSERT`
- [L4940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4940) **binary_expression** `GetKeyState( VK_CONTROL ) < 0`
- [L4940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4940) **call_expression** `GetKeyState( VK_CONTROL )`
- [L4940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4940) **if_statement** `if( GetKeyState( VK_CONTROL ) < 0 )`
- [L4943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4943) **call_expression** `CopyToClipboard()`
- [L4945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4945) **binary_expression** `GetKeyState( VK_SHIFT ) < 0`
- [L4945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4945) **call_expression** `GetKeyState( VK_SHIFT )`
- [L4945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4945) **if_statement** `if( GetKeyState( VK_SHIFT ) < 0 )`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4948) **call_expression** `PasteFromClipboard()`
- [L4952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4952) **assignment_expression** `m_bInsertMode = !m_bInsertMode`
- [L4952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4952) **unary_expression** `!m_bInsertMode`
- [L4954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4954) **break_statement** `break;`
- [L4956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4956) **case_statement** `case VK_DELETE`
- [L4958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4958) **binary_expression** `m_nCaret != m_nSelStart`
- [L4958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4958) **if_statement** `if( m_nCaret != m_nSelStart )`
- [L4960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4960) **call_expression** `DeleteSelectionText()`
- [L4961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4961) **call_expression** `m_pDialog->SendEvent( EVENT_EDITBOX_CHANGE, true, this )`
- [L4966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4966) **call_expression** `m_Buffer.RemoveChar( m_nCaret )`
- [L4966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4966) **if_statement** `if( m_Buffer.RemoveChar( m_nCaret ) )`
- [L4967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4967) **call_expression** `m_pDialog->SendEvent( EVENT_EDITBOX_CHANGE, true, this )`
- [L4969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4969) **call_expression** `ResetCaretBlink()`
- [L4970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4970) **assignment_expression** `bHandled = true`
- [L4971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4971) **break_statement** `break;`
- [L4973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4973) **case_statement** `case VK_LEFT`
- [L4974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4974) **binary_expression** `GetKeyState( VK_CONTROL ) < 0`
- [L4974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4974) **call_expression** `GetKeyState( VK_CONTROL )`
- [L4974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4974) **if_statement** `if( GetKeyState( VK_CONTROL ) < 0 )`
- [L4978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4978) **call_expression** `m_Buffer.GetPriorItemPos( m_nCaret, &m_nCaret )`
- [L4979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4979) **call_expression** `PlaceCaret( m_nCaret )`
- [L4982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4982) **binary_expression** `m_nCaret > 0`
- [L4982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4982) **if_statement** `if( m_nCaret > 0 )`
- [L4983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4983) **binary_expression** `m_nCaret - 1`
- [L4983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4983) **call_expression** `PlaceCaret( m_nCaret - 1 )`
- [L4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4984) **binary_expression** `GetKeyState( VK_SHIFT ) >= 0`
- [L4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4984) **call_expression** `GetKeyState( VK_SHIFT )`
- [L4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4984) **if_statement** `if( GetKeyState( VK_SHIFT ) >= 0 ) // Shift is not down. Update selection // start along with the caret.`
- [L4987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4987) **assignment_expression** `m_nSelStart = m_nCaret`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4988) **call_expression** `ResetCaretBlink()`
- [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4989) **assignment_expression** `bHandled = true`
- [L4990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4990) **break_statement** `break;`
- [L4992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4992) **case_statement** `case VK_RIGHT`
- [L4993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4993) **binary_expression** `GetKeyState( VK_CONTROL ) < 0`
- [L4993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4993) **call_expression** `GetKeyState( VK_CONTROL )`
- [L4993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4993) **if_statement** `if( GetKeyState( VK_CONTROL ) < 0 )`
- [L4997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4997) **call_expression** `m_Buffer.GetNextItemPos( m_nCaret, &m_nCaret )`
- [L4998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L4998) **call_expression** `PlaceCaret( m_nCaret )`
- [L5001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5001) **binary_expression** `m_nCaret < m_Buffer.GetTextSize()`
- [L5001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5001) **call_expression** `m_Buffer.GetTextSize()`
- [L5001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5001) **if_statement** `if( m_nCaret < m_Buffer.GetTextSize() )`
- [L5002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5002) **binary_expression** `m_nCaret + 1`
- [L5002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5002) **call_expression** `PlaceCaret( m_nCaret + 1 )`
- [L5003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5003) **binary_expression** `GetKeyState( VK_SHIFT ) >= 0`
- [L5003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5003) **call_expression** `GetKeyState( VK_SHIFT )`
- [L5003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5003) **if_statement** `if( GetKeyState( VK_SHIFT ) >= 0 ) // Shift is not down. Update selection // start along with the caret.`
- [L5006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5006) **assignment_expression** `m_nSelStart = m_nCaret`
- [L5007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5007) **call_expression** `ResetCaretBlink()`
- [L5008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5008) **assignment_expression** `bHandled = true`
- [L5009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5009) **break_statement** `break;`
- [L5011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5011) **case_statement** `case VK_UP`
- [L5012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5012) **case_statement** `case VK_DOWN`
- [L5015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5015) **assignment_expression** `bHandled = true`
- [L5016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5016) **break_statement** `break;`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5018) **case_statement** `default`
- [L5019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5019) **assignment_expression** `bHandled = wParam != VK_ESCAPE`
- [L5019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5019) **binary_expression** `wParam != VK_ESCAPE`
- [L5023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5023) **return_statement** `return bHandled;`


### CDXUTEditBox::HandleMouse — [L5028–5086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5028-L5086)

`bool CDXUTEditBox::HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5030) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5030) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5030) **unary_expression** `!m_bEnabled`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5030) **unary_expression** `!m_bVisible`
- [L5031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5031) **return_statement** `return false;`
- [L5033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5033) **switch_statement** `switch( uMsg )`
- [L5035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5035) **case_statement** `case WM_LBUTTONDOWN`
- [L5036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5036) **case_statement** `case WM_LBUTTONDBLCLK`
- [L5038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5038) **if_statement** `if( !m_bHasFocus )`
- [L5038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5038) **unary_expression** `!m_bHasFocus`
- [L5039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5039) **call_expression** `m_pDialog->RequestFocus( this )`
- [L5041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5041) **call_expression** `ContainsPoint( pt )`
- [L5041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5041) **if_statement** `if( !ContainsPoint( pt ) )`
- [L5041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5041) **unary_expression** `!ContainsPoint( pt )`
- [L5042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5042) **return_statement** `return false;`
- [L5044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5044) **assignment_expression** `m_bMouseDrag = true`
- [L5045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5045) **call_expression** `DXUTGetHWND()`
- [L5045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5045) **call_expression** `SetCapture( DXUTGetHWND() )`
- [L5048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5048) **call_expression** `m_Buffer.CPtoX( m_nFirstVisible, FALSE, &nX1st )`
- [L5049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5049) **binary_expression** `pt.x - m_rcText.left`
- [L5049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5049) **binary_expression** `pt.x - m_rcText.left + nX1st`
- [L5049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5049) **call_expression** `SUCCEEDED( m_Buffer.XtoCP( pt.x - m_rcText.left + nX1st, &nCP, &nTrail ) )`
- [L5049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5049) **call_expression** `m_Buffer.XtoCP( pt.x - m_rcText.left + nX1st, &nCP, &nTrail )`
- [L5049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5049) **if_statement** `if( SUCCEEDED( m_Buffer.XtoCP( pt.x - m_rcText.left + nX1st, &nCP, &nTrail ) ) )`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5052) **binary_expression** `nCP < m_Buffer.GetTextSize()`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5052) **binary_expression** `nTrail && nCP < m_Buffer.GetTextSize()`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5052) **call_expression** `m_Buffer.GetTextSize()`
- [L5052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5052) **if_statement** `if( nTrail && nCP < m_Buffer.GetTextSize() )`
- [L5053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5053) **binary_expression** `nCP + 1`
- [L5053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5053) **call_expression** `PlaceCaret( nCP + 1 )`
- [L5055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5055) **call_expression** `PlaceCaret( nCP )`
- [L5056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5056) **assignment_expression** `m_nSelStart = m_nCaret`
- [L5057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5057) **call_expression** `ResetCaretBlink()`
- [L5059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5059) **return_statement** `return true;`
- [L5062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5062) **case_statement** `case WM_LBUTTONUP`
- [L5063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5063) **call_expression** `ReleaseCapture()`
- [L5064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5064) **assignment_expression** `m_bMouseDrag = false`
- [L5065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5065) **break_statement** `break;`
- [L5067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5067) **case_statement** `case WM_MOUSEMOVE`
- [L5068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5068) **if_statement** `if( m_bMouseDrag )`
- [L5072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5072) **call_expression** `m_Buffer.CPtoX( m_nFirstVisible, FALSE, &nX1st )`
- [L5073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5073) **binary_expression** `pt.x - m_rcText.left`
- [L5073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5073) **binary_expression** `pt.x - m_rcText.left + nX1st`
- [L5073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5073) **call_expression** `SUCCEEDED( m_Buffer.XtoCP( pt.x - m_rcText.left + nX1st, &nCP, &nTrail ) )`
- [L5073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5073) **call_expression** `m_Buffer.XtoCP( pt.x - m_rcText.left + nX1st, &nCP, &nTrail )`
- [L5073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5073) **if_statement** `if( SUCCEEDED( m_Buffer.XtoCP( pt.x - m_rcText.left + nX1st, &nCP, &nTrail ) ) )`
- [L5076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5076) **binary_expression** `nCP < m_Buffer.GetTextSize()`
- [L5076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5076) **binary_expression** `nTrail && nCP < m_Buffer.GetTextSize()`
- [L5076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5076) **call_expression** `m_Buffer.GetTextSize()`
- [L5076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5076) **if_statement** `if( nTrail && nCP < m_Buffer.GetTextSize() )`
- [L5077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5077) **binary_expression** `nCP + 1`
- [L5077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5077) **call_expression** `PlaceCaret( nCP + 1 )`
- [L5079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5079) **call_expression** `PlaceCaret( nCP )`
- [L5082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5082) **break_statement** `break;`
- [L5085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5085) **return_statement** `return false;`


### CDXUTEditBox::OnFocusIn — [L5090–5095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5090-L5095)

`void CDXUTEditBox::OnFocusIn()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5092) **call_expression** `CDXUTControl::OnFocusIn()`
- [L5094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5094) **call_expression** `ResetCaretBlink()`


### CDXUTEditBox::MsgProc — [L5099–5229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5099-L5229)

`bool CDXUTEditBox::MsgProc( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5101) **binary_expression** `!m_bEnabled \|\| !m_bVisible`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5101) **if_statement** `if( !m_bEnabled \|\| !m_bVisible )`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5101) **unary_expression** `!m_bEnabled`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5101) **unary_expression** `!m_bVisible`
- [L5102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5102) **return_statement** `return false;`
- [L5104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5104) **switch_statement** `switch( uMsg )`
- [L5106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5106) **case_statement** `case WM_CHAR`
- [L5108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5108) **cast_expression** `(WCHAR)wParam`
- [L5108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5108) **switch_statement** `switch( (WCHAR)wParam )`
- [L5111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5111) **case_statement** `case VK_BACK`
- [L5115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5115) **binary_expression** `m_nCaret != m_nSelStart`
- [L5115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5115) **if_statement** `if( m_nCaret != m_nSelStart )`
- [L5117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5117) **call_expression** `DeleteSelectionText()`
- [L5118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5118) **call_expression** `m_pDialog->SendEvent( EVENT_EDITBOX_CHANGE, true, this )`
- [L5121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5121) **binary_expression** `m_nCaret > 0`
- [L5121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5121) **if_statement** `if( m_nCaret > 0 )`
- [L5124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5124) **binary_expression** `m_nCaret - 1`
- [L5124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5124) **call_expression** `PlaceCaret( m_nCaret - 1 )`
- [L5125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5125) **assignment_expression** `m_nSelStart = m_nCaret`
- [L5126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5126) **call_expression** `m_Buffer.RemoveChar( m_nCaret )`
- [L5127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5127) **call_expression** `m_pDialog->SendEvent( EVENT_EDITBOX_CHANGE, true, this )`
- [L5129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp#L5129) **call_expression** `ResetCaretBlink()`
