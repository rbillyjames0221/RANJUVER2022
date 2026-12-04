# RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h

Source: [RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h)

- Encoding: `utf-8-sig`; lines: 57
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L3) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L5) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L8) **class_specifier** `CBasicProgressBar`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L9) **class_specifier** `CBasicTextBox`
- [L11–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L11-L57) **class_specifier** `CItemImageCharWear`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L14) **declaration** `CItemImageCharWear ();`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L15) **declaration** `virtual ~CItemImageCharWear ();`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L18) **field_declaration** `void CreateSubControl ();`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L21) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L22) **field_declaration** `virtual void Update( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L23) **field_declaration** `virtual void SetDiffuse(D3DCOLOR _diffuse);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L26) **field_declaration** `void SetItem ( SNATIVEID sICONINDEX, const char* szTexture, int nGrind, int wPileNum, int wTurnNum, SNATIVEID sNativeID = false );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L27) **field_declaration** `SNATIVEID GetItem ();`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L28) **field_declaration** `const CString& GetItemTextureName () const;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L29) **field_declaration** `void ResetItem ();`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L33) **field_declaration** `void SetItemProcess( SNATIVEID sNativeID );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L34) **field_declaration** `void ReSetItemProcess();`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L38) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L41) **field_declaration** `SNATIVEID m_sICONINDEX;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L42) **field_declaration** `SNATIVEID m_sNativeID;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L43) **field_declaration** `CString m_strTextureName;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L45) **field_declaration** `CBasicProgressBar* m_pItemProcess;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L46) **field_declaration** `CBasicTextBox* m_pTextBox;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L48) **field_declaration** `float m_TotElapsedTime;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L49) **field_declaration** `bool m_bItemUsed;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L50) **field_declaration** `bool m_bItemEnd;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L52) **field_declaration** `bool m_bTwinkle;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L56) **field_declaration** `CUIControl* m_pItemImage;`

## Function list
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L31) `void SetUseTwinkle( bool bUse )` → [`SetUseTwinkle`](../../../../symbols/27.md#sym-27bee3639a4c84f8282718e9c5e54d68e0d2d637)

### SetUseTwinkle — [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L31)

`void SetUseTwinkle( bool bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L31) **assignment_expression** `m_bTwinkle = bUse`

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L26) `void SetItem ( SNATIVEID sICONINDEX, const char* szTexture, int nGrind, int wPileNum, int wTurnNum, SNATIVEID sNativeID = false );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L45) `CBasicProgressBar* m_pItemProcess;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L46) `CBasicTextBox* m_pTextBox;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/ItemImageCharWear.h#L56) `CUIControl* m_pItemImage;`
