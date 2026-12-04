# RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h

Source: [RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h)

- Encoding: `utf-8-sig`; lines: 66
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L4) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L6) **class_specifier** `CBasicTextBox`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L7) **class_specifier** `CItemImage`
- [L9–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L9-L66) **class_specifier** `CBasicQuickPotionSlot`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L11) **field_declaration** `static const D3DCOLOR dwDEFAULT_TRANSPARENCY;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L12) **field_declaration** `static const D3DCOLOR dwFULL_TRANSPARENCY;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L14) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L19) **enumerator** `QUICK_POTION_MOUSE_OVER = NO_ID + 1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L20) **enumerator** `QUICK_POTION_BLOCK`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L23) **field_declaration** `int m_nIndex;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L25) **field_declaration** `CUIControl* m_pPotionMouseOver;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L26) **field_declaration** `CUIControl* m_pBlockImage;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L27) **field_declaration** `CString m_strMiniText;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L28) **field_declaration** `CBasicTextBox* m_pMiniText;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L29) **field_declaration** `CItemImage* m_pItemImage;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L30) **field_declaration** `SNATIVEID m_sNativeID;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L35) **declaration** `CBasicQuickPotionSlot ();`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L36) **declaration** `virtual ~CBasicQuickPotionSlot ();`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L39) **field_declaration** `void CreateSubControl ();`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L42) **field_declaration** `void CreatePotionImage ( char* szImage );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L43) **field_declaration** `void CreateMouseOver ( char* szMouseOver );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L44) **field_declaration** `void CreateBlockImage( char* szBlock );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L47) **field_declaration** `CBasicTextBox* CreateTextBox ( char* szTextBox );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L50) **field_declaration** `void CreateText ( CD3DFontPar* pFont8, CString strMiniText );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L53) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L54) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L61) **field_declaration** `void SetItem ( SNATIVEID sICONINDEX, const char* szTexture, int nAmount );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L62) **field_declaration** `void ResetItem ();`

## Function list
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L57) `void SetSlotIndex ( int nIndex )` → [`SetSlotIndex`](../../../symbols/8c.md#sym-8c6e7f48e16adab45acc87a0f2637481e3066991)
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L58) `int GetSlotIndex ()` → [`GetSlotIndex`](../../../symbols/d4.md#sym-d44c6368217d242fc4b5863532e9894bf222a6c5)
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L64) `void SetItemNativeID ( const SNATIVEID& sNativeID )` → [`SetItemNativeID`](../../../symbols/c8.md#sym-c8fcf82d276b42d604edfb83bdaa7702092fa3c8)
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L65) `const SNATIVEID& GetItemID () const` → [`GetItemID`](../../../symbols/6d.md#sym-6d47552f31a79ecf211c0ad2cee358258439982f)

### SetSlotIndex — [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L57)

`void SetSlotIndex ( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L57) **assignment_expression** `m_nIndex = nIndex`

### GetSlotIndex — [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L58)

`int GetSlotIndex ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L58) **return_statement** `return m_nIndex;`

### SetItemNativeID — [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L64)

`void SetItemNativeID ( const SNATIVEID& sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L64) **assignment_expression** `m_sNativeID = sNativeID`

### GetItemID — [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L65)

`const SNATIVEID& GetItemID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L65) **return_statement** `return m_sNativeID;`

## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L19) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L25) `CUIControl* m_pPotionMouseOver;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L26) `CUIControl* m_pBlockImage;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L28) `CBasicTextBox* m_pMiniText;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L29) `CItemImage* m_pItemImage;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L42) `void CreatePotionImage ( char* szImage );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L43) `void CreateMouseOver ( char* szMouseOver );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L44) `void CreateBlockImage( char* szBlock );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L47) `CBasicTextBox* CreateTextBox ( char* szTextBox );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L50) `void CreateText ( CD3DFontPar* pFont8, CString strMiniText );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicQuickPotionSlot.h#L61) `void SetItem ( SNATIVEID sICONINDEX, const char* szTexture, int nAmount );`
