# RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h

Source: [RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h)

- Encoding: `utf-8-sig`; lines: 61
- Parsed function definitions: 4; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L7) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L9) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L11) **class_specifier** `CBasicTextBox`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L12) **class_specifier** `CItemImage`
- [L13–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L13-L61) **class_specifier** `CAutoPotionSlot`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L15) **field_declaration** `static const D3DCOLOR dwDEFAULT_TRANSPARENCY;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L16) **field_declaration** `static const D3DCOLOR dwFULL_TRANSPARENCY;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L18) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L23) **enumerator** `AUTOPOTION_MOUSE_OVER = NO_ID + 1`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L26) **field_declaration** `int m_nIndex;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L28) **field_declaration** `CUIControl* m_pPotionMouseOver;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L29) **field_declaration** `CString m_strMiniText;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L30) **field_declaration** `CBasicTextBox* m_pMiniText;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L31) **field_declaration** `CItemImage* m_pItemImage;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L32) **field_declaration** `SNATIVEID m_sNativeID;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L35) **declaration** `CAutoPotionSlot();`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L38) **field_declaration** `void CreateSubControl();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L41) **field_declaration** `void CreatePotionImage(char* szImage);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L42) **field_declaration** `void CreateMouseOver(char* szMouseOver);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L45) **field_declaration** `CBasicTextBox* CreateTextBox(char* szTextBox);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L48) **field_declaration** `virtual HRESULT InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L49) **field_declaration** `virtual void Update(int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L56) **field_declaration** `void SetItem(SNATIVEID sICONINDEX, const char* szTexture, int nAmount);`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L57) **field_declaration** `void ResetItem();`

## Function list
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L52) `void SetSlotIndex(int nIndex)` → [`SetSlotIndex`](../../../../../symbols/8c.md#sym-8c6e7f48e16adab45acc87a0f2637481e3066991)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L53) `int GetSlotIndex()` → [`GetSlotIndex`](../../../../../symbols/d4.md#sym-d44c6368217d242fc4b5863532e9894bf222a6c5)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L59) `void SetItemNativeID(const SNATIVEID& sNativeID)` → [`SetItemNativeID`](../../../../../symbols/c8.md#sym-c8fcf82d276b42d604edfb83bdaa7702092fa3c8)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L60) `const SNATIVEID& GetItemID() const` → [`GetItemID`](../../../../../symbols/6d.md#sym-6d47552f31a79ecf211c0ad2cee358258439982f)

### SetSlotIndex — [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L52)

`void SetSlotIndex(int nIndex)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L52) **assignment_expression** `m_nIndex = nIndex`

### GetSlotIndex — [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L53)

`int GetSlotIndex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L53) **return_statement** `return m_nIndex;`

### SetItemNativeID — [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L59)

`void SetItemNativeID(const SNATIVEID& sNativeID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L59) **assignment_expression** `m_sNativeID = sNativeID`

### GetItemID — [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L60)

`const SNATIVEID& GetItemID() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L60) **return_statement** `return m_sNativeID;`

## Global, member initializer and inline expression evidence
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L23) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L28) `CUIControl* m_pPotionMouseOver;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L30) `CBasicTextBox* m_pMiniText;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L31) `CItemImage* m_pItemImage;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L41) `void CreatePotionImage(char* szImage);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L42) `void CreateMouseOver(char* szMouseOver);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L45) `CBasicTextBox* CreateTextBox(char* szTextBox);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AutoSystemWindow/AutoPotionPage/AutoPotionSlot.h#L56) `void SetItem(SNATIVEID sICONINDEX, const char* szTexture, int nAmount);`
