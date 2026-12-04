# RanSource/Lib_ClientUI/Interface/WaitDialogue.h

Source: [RanSource/Lib_ClientUI/Interface/WaitDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h)

- Encoding: `utf-8-sig`; lines: 54
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L2) `./UIModal.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UIModal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UIModal.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L5) **class_specifier** `CBasicTextBox`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L6) **class_specifier** `CBasicTextButton`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L10) **enumerator** `WAITSERVER_DUMMY`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L11) **enumerator** `WAITSERVER_DEL_CHARACTER`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L14) **declaration** `const DWORD UIMSG_MOUSEIN_OKBUTTON = UIMSG_USER1;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L16) **declaration** `const float fDEFAULT_TIME_LEFT = 5.0f;`
- [L18–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L18-L54) **class_specifier** `CWaitDialogue`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L22) **enumerator** `WAITSERVER_OKBUTTON = NO_ID + 1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L25) **field_declaration** `int m_nACTION;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L26) **field_declaration** `bool m_bDO_ACTION;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L27) **field_declaration** `float m_fTIME_LEFT;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L29) **field_declaration** `CBasicTextBox* m_pTextBox;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L30) **field_declaration** `CBasicTextButton* m_pMoveOKButton;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L32) **field_declaration** `CString m_strMessage;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L33) **field_declaration** `UIGUID m_PrevPageID;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L36) **declaration** `CWaitDialogue ();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L37) **declaration** `virtual ~CWaitDialogue ();`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L40) **field_declaration** `void CreateSubControl ();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L41) **field_declaration** `CBasicTextButton* CreateTextButton ( char* szButton, UIGUID ControlID , char* szText );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L44) **field_declaration** `void SetDisplayMessage ( const CString& strDisplay, const int nAction, const float fTimer );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L52) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L53) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`

## Function list
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L46) `void DoACTION ()` → [`DoACTION`](../../../symbols/ca.md#sym-ca60d6f4c2a2360be023ca71dd76b2f5fd7602d6)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L48) `void SetPrevPageID ( UIGUID ControlID )` → [`SetPrevPageID`](../../../symbols/2c.md#sym-2ca4eae44d8aa25e501e4996f362a9ba9f688e3b)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L49) `UIGUID GetPrevPageID ()` → [`GetPrevPageID`](../../../symbols/4d.md#sym-4dfb82f85ca6e9190c9e7f9988c0f803baa9de7a)

### DoACTION — [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L46)

`void DoACTION ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L46) **assignment_expression** `m_bDO_ACTION = true`

### SetPrevPageID — [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L48)

`void SetPrevPageID ( UIGUID ControlID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L48) **assignment_expression** `m_PrevPageID = ControlID`

### GetPrevPageID — [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L49)

`UIGUID GetPrevPageID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L49) **return_statement** `return m_PrevPageID;`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L14) **init_declarator** `UIMSG_MOUSEIN_OKBUTTON = UIMSG_USER1`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L16) **init_declarator** `fDEFAULT_TIME_LEFT = 5.0f`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L22) **binary_expression** `NO_ID + 1`

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L29) `CBasicTextBox* m_pTextBox;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L30) `CBasicTextButton* m_pMoveOKButton;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitDialogue.h#L41) `CBasicTextButton* CreateTextButton ( char* szButton, UIGUID ControlID , char* szText );`
