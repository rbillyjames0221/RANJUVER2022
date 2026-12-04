# RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h

Source: [RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h)

- Encoding: `cp949`; lines: 35
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L5) **class_specifier** `CBasicTextBox`
- [L7–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L7-L35) **class_specifier** `CHeadChatDisplay`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L10) **declaration** `CHeadChatDisplay ();`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L11) **declaration** `virtual ~CHeadChatDisplay ();`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L14) **field_declaration** `void CreateSubControl ();`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L15) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L18) **field_declaration** `void SetChat( CString strName, const D3DCOLOR& dwIDColor, CString strChat, const D3DCOLOR& dwChatColor );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L29) **field_declaration** `float m_fLifeTime;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L30) **field_declaration** `CString m_strName;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L31) **field_declaration** `bool m_bUsedMemPool;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L33) **field_declaration** `CBasicTextBox* m_pChatBox;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L34) **field_declaration** `CUIControl* m_pSelfDummy;`

## Function list
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L20) `void SetLifeTime( float fTime )` → [`SetLifeTime`](../../../symbols/58.md#sym-58bb726647333f09c7e61329d4caa46f240724d0)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L21) `float GetLifeTime()` → [`GetLifeTime`](../../../symbols/6a.md#sym-6a5ba88313f23a4dc253ed0d63d14fcb5247ae58)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L23) `const CString & GetName() const` → [`GetName`](../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L25) `bool IsMemPool()` → [`IsMemPool`](../../../symbols/b9.md#sym-b94bfb6147ac23c4340734b70ab171c2549eb112)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L26) `void SetMemPool()` → [`SetMemPool`](../../../symbols/a4.md#sym-a4ae5387347f52a056c5b9e29ba5f09695a77a7f)

### SetLifeTime — [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L20)

`void SetLifeTime( float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L20) **assignment_expression** `m_fLifeTime = fTime`

### GetLifeTime — [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L21)

`float GetLifeTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L21) **return_statement** `return m_fLifeTime;`

### GetName — [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L23)

`const CString & GetName() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L23) **return_statement** `return m_strName;`

### IsMemPool — [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L25)

`bool IsMemPool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L25) **return_statement** `return m_bUsedMemPool;`

### SetMemPool — [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L26)

`void SetMemPool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L26) **assignment_expression** `m_bUsedMemPool = true`

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L33) `CBasicTextBox* m_pChatBox;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/HeadChatDisplay.h#L34) `CUIControl* m_pSelfDummy;`
