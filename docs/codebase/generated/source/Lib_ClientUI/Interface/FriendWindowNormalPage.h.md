# RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h

Source: [RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h)

- Encoding: `utf-8-sig`; lines: 97
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L2) `UIWindowEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIWindowEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIWindowEx.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L4) `GLFriendClient.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLFriendClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFriendClient.h)

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L6) **class_specifier** `CBasicTextBoxEx`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L7) **class_specifier** `CBasicScrollBarEx`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L8) **class_specifier** `CBasicTextButton`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L9) **class_specifier** `CUIEditBox`
- [L11–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L11-L97) **class_specifier** `CFriendWindowNormalPage`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L14) **field_declaration** `static const int nLIMIT_CHAR;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L19) **enumerator** `FRIEND_LIST_TEXTBOX = NO_ID + 1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L20) **enumerator** `FRIEND_LIST_SCROLLBAR`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L21) **enumerator** `FRIEND_LIST_ADDBUTTON`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L22) **enumerator** `FRIEND_LIST_DELBUTTON`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L23) **enumerator** `FRIEND_LIST_BLOCKBUTTON`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L24) **enumerator** `FRIEND_LIST_MOVEBUTTON`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L26) **enumerator** `FRIEND_EDITBOX`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L31) **enumerator** `ONLINE = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L32) **enumerator** `OFFLINE`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L36) **declaration** `CFriendWindowNormalPage ();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L37) **declaration** `virtual ~CFriendWindowNormalPage ();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L40) **field_declaration** `void CreateSubControl ();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L41) **field_declaration** `CBasicTextButton* CreateTextButton14 ( char* szButton, UIGUID ControlID , char* szText );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L44) **field_declaration** `void LoadFriendList ();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L45) **field_declaration** `void EDIT_END ();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L46) **field_declaration** `void EDIT_BEGIN ( const CString& strName = "<string>" );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L49) **field_declaration** `void ADD_FRIEND ( const CString& strName );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L50) **field_declaration** `void DEL_FRIEND ( const CString& strName );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L51) **field_declaration** `void ADD_BLOCK ( const CString& strName );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L52) **field_declaration** `void MOVETO_FRIEND ( const CString& strName );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L56) **field_declaration** `BOOL GetFriend ( const int nCharID, CString & strName );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L59) **field_declaration** `void ADD_FRIEND_NAME_TO_EDITBOX ( const CString& strName );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L62) **field_declaration** `virtual void SetVisibleSingle ( BOOL bVisible );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L65) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L66) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L67) **field_declaration** `virtual void TranslateUIMessage ( UIGUID cID, DWORD dwMsg );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L70) **field_declaration** `void LoadFriend ( const SFRIEND& sFriend );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L73) **field_declaration** `int m_nSelectIndex;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L74) **field_declaration** `CString m_strSelectName;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L77) **field_declaration** `CBasicTextBoxEx* m_pListText;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L78) **field_declaration** `CBasicScrollBarEx* m_pListScrollBar;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L80) **field_declaration** `CBasicTextButton* m_pADD;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L81) **field_declaration** `CBasicTextButton* m_pDEL;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L82) **field_declaration** `CBasicTextButton* m_pBLOCK;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L83) **field_declaration** `CBasicTextButton* m_pMOVE;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L86) **field_declaration** `CUIEditBox* m_pEditBox;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L88) **field_declaration** `BOOL m_bINIT;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L90) **field_declaration** `SFRIEND m_sFriend;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L93) **field_declaration** `BOOL SetFriendInfo( const int nCharID );`

## Function list
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L53) `const CString& GET_FRIEND_NAME () const` → [`GET_FRIEND_NAME`](../../../symbols/f6.md#sym-f665862dc12e8882ca396cdb4795657cc054b22d)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L96) `SFRIEND & GetFriendInfo()` → [`GetFriendInfo`](../../../symbols/a3.md#sym-a3b2772d84d1e3809ca32d6c87004f5d43c6236f)

### GET_FRIEND_NAME — [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L53)

`const CString& GET_FRIEND_NAME () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L53) **return_statement** `return m_strSelectName;`

### GetFriendInfo — [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L96)

`SFRIEND & GetFriendInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L96) **return_statement** `return m_sFriend;`

## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L19) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L31) `ONLINE = 0,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L41) `CBasicTextButton* CreateTextButton14 ( char* szButton, UIGUID ControlID , char* szText );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L46) `void EDIT_BEGIN ( const CString& strName = "<string>" );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L77) `CBasicTextBoxEx* m_pListText;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L78) `CBasicScrollBarEx* m_pListScrollBar;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L80) `CBasicTextButton* m_pADD;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L81) `CBasicTextButton* m_pDEL;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L82) `CBasicTextButton* m_pBLOCK;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L83) `CBasicTextButton* m_pMOVE;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FriendWindowNormalPage.h#L86) `CUIEditBox* m_pEditBox;`
