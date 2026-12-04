# RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp

Source: [RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp)

- Encoding: `utf-8-sig`; lines: 107
- Parsed function definitions: 12; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L2) `CharacterWindowCharStatMark.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L3) `../InnerInterface.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L4) `../UITextControl.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UITextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UITextControl.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L9) `#endif`

## Function list
- [L11–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L11-L15) `CCharacterWindowCharStatMark::CCharacterWindowCharStatMark () : m_pUpImage(NULL) , m_pDownImage(NULL)` → [`CCharacterWindowCharStatMark`](../../../../symbols/2f.md#sym-2f8f5a9b63fa19a04ec931b7128ce25007ce2132)
- [L17–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L17-L19) `CCharacterWindowCharStatMark::~CCharacterWindowCharStatMark ()` → [`~CCharacterWindowCharStatMark`](../../../../symbols/8f.md#sym-8f519a7bb153958c961f45322859c2436044eec7)
- [L21–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L21-L32) `void CCharacterWindowCharStatMark::CreateSubControl ()` → [`CreateSubControl`](../../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L34-L37) `void CCharacterWindowCharStatMark::Update ( int x ,int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L39-L42) `void CCharacterWindowCharStatMark::TranslateUIMessage ( UIGUID cID, DWORD dwMsg )` → [`TranslateUIMessage`](../../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4)
- [L44–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L44-L51) `void CCharacterWindowCharStatMark::SetVisibleSingle ( BOOL bVisible )` → [`SetVisibleSingle`](../../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a)
- [L53–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L53-L59) `void CCharacterWindowCharStatMark::Reset()` → [`Reset`](../../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L61–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L61-L68) `void CCharacterWindowCharStatMark::ShowImage( bool bUp )` → [`ShowImage`](../../../../symbols/19.md#sym-1988b016dbaa430e0ae5452f15d2f8fa3243ef04)
- [L70–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L70-L82) `bool CCharacterWindowCharStatMark::CheckValue( int nOrig, int nToCheck )` → [`CheckValue`](../../../../symbols/cc.md#sym-cc4990467ac712ba3f1f8b16c632e230952d7ce4)
- [L84–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L84-L88) `bool CCharacterWindowCharStatMark::CheckValue( int nCheck )` → [`CheckValue`](../../../../symbols/cc.md#sym-cc4990467ac712ba3f1f8b16c632e230952d7ce4)
- [L89–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L89-L101) `bool CCharacterWindowCharStatMark::CheckValueFloat( float nOrig, float nToCheck )` → [`CheckValueFloat`](../../../../symbols/c6.md#sym-c6a4896cf166565449ec11a2efa03e4823ca674f)
- [L103–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L103-L107) `bool CCharacterWindowCharStatMark::CheckValueFloat( float nCheck )` → [`CheckValueFloat`](../../../../symbols/c6.md#sym-c6a4896cf166565449ec11a2efa03e4823ca674f)

### CCharacterWindowCharStatMark::CCharacterWindowCharStatMark — [L11–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L11-L15)

`CCharacterWindowCharStatMark::CCharacterWindowCharStatMark () : m_pUpImage(NULL) , m_pDownImage(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CCharacterWindowCharStatMark::~CCharacterWindowCharStatMark — [L17–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L17-L19)

`CCharacterWindowCharStatMark::~CCharacterWindowCharStatMark ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CCharacterWindowCharStatMark::CreateSubControl — [L21–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L21-L32)

`void CCharacterWindowCharStatMark::CreateSubControl ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L23) **assignment_expression** `m_pUpImage = new CUIControl`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L23) **new_expression** `new CUIControl`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L24) **call_expression** `m_pUpImage->CreateSub ( this, "<string>", UI_FLAG_DEFAULT, MARK_IMAGE_UP )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L25) **call_expression** `m_pUpImage->SetVisibleSingle( FALSE )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L26) **call_expression** `RegisterControl ( m_pUpImage )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L28) **assignment_expression** `m_pDownImage = new CUIControl`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L28) **new_expression** `new CUIControl`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L29) **call_expression** `m_pDownImage->CreateSub ( this, "<string>", UI_FLAG_DEFAULT, MARK_IMAGE_DOWN )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L30) **call_expression** `m_pDownImage->SetVisibleSingle( FALSE )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L31) **call_expression** `RegisterControl ( m_pDownImage )`

### CCharacterWindowCharStatMark::Update — [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L34-L37)

`void CCharacterWindowCharStatMark::Update ( int x ,int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L36) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`

### CCharacterWindowCharStatMark::TranslateUIMessage — [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L39-L42)

`void CCharacterWindowCharStatMark::TranslateUIMessage ( UIGUID cID, DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L41) **call_expression** `CUIGroup::TranslateUIMessage ( cID, dwMsg )`

### CCharacterWindowCharStatMark::SetVisibleSingle — [L44–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L44-L51)

`void CCharacterWindowCharStatMark::SetVisibleSingle ( BOOL bVisible )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L46) **call_expression** `CUIGroup::SetVisibleSingle ( bVisible )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L47) **if_statement** `if ( bVisible )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L49) **call_expression** `Reset()`

### CCharacterWindowCharStatMark::Reset — [L53–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L53-L59)

`void CCharacterWindowCharStatMark::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L55) **binary_expression** `!m_pUpImage \|\| !m_pDownImage`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L55) **if_statement** `if ( !m_pUpImage \|\| !m_pDownImage )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L55) **return_statement** `return;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L55) **unary_expression** `!m_pDownImage`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L55) **unary_expression** `!m_pUpImage`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L57) **call_expression** `m_pUpImage->SetVisibleSingle( FALSE )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L58) **call_expression** `m_pDownImage->SetVisibleSingle( FALSE )`

### CCharacterWindowCharStatMark::ShowImage — [L61–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L61-L68)

`void CCharacterWindowCharStatMark::ShowImage( bool bUp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L63) **binary_expression** `!m_pUpImage \|\| !m_pDownImage`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L63) **if_statement** `if ( !m_pUpImage \|\| !m_pDownImage )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L63) **return_statement** `return;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L63) **unary_expression** `!m_pDownImage`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L63) **unary_expression** `!m_pUpImage`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L64) **call_expression** `Reset()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L66) **call_expression** `m_pUpImage->SetVisibleSingle( bUp )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L67) **call_expression** `m_pDownImage->SetVisibleSingle( !bUp )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L67) **unary_expression** `!bUp`

### CCharacterWindowCharStatMark::CheckValue — [L70–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L70-L82)

`bool CCharacterWindowCharStatMark::CheckValue( int nOrig, int nToCheck )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L72) **binary_expression** `nToCheck == nOrig`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L72) **if_statement** `if ( nToCheck == nOrig )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L74) **call_expression** `Reset()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L75) **return_statement** `return false;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L77) **binary_expression** `nToCheck > nOrig`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L77) **call_expression** `ShowImage( nToCheck > nOrig )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L78) **return_statement** `return true;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L81) **return_statement** `return false;`

### CCharacterWindowCharStatMark::CheckValue — [L84–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L84-L88)

`bool CCharacterWindowCharStatMark::CheckValue( int nCheck )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L86) **binary_expression** `nCheck > 0`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L86) **call_expression** `ShowImage( nCheck > 0 )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L87) **return_statement** `return true;`

### CCharacterWindowCharStatMark::CheckValueFloat — [L89–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L89-L101)

`bool CCharacterWindowCharStatMark::CheckValueFloat( float nOrig, float nToCheck )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L91) **binary_expression** `nToCheck == nOrig`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L91) **if_statement** `if ( nToCheck == nOrig )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L93) **call_expression** `Reset()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L94) **return_statement** `return false;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L96) **binary_expression** `nToCheck > nOrig`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L96) **call_expression** `ShowImage( nToCheck > nOrig )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L97) **return_statement** `return true;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L100) **return_statement** `return false;`

### CCharacterWindowCharStatMark::CheckValueFloat — [L103–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L103-L107)

`bool CCharacterWindowCharStatMark::CheckValueFloat( float nCheck )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L105) **binary_expression** `nCheck > 0`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L105) **call_expression** `ShowImage( nCheck > 0 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L106) **return_statement** `return true;`

## Call-name cross-reference candidates
- [`CreateSub`](../../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L24), [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L29)
- [`RegisterControl`](../../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L26), [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L31)
- [`Reset`](../../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L49), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L64), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L74), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L93)
- [`SetVisibleSingle`](../../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L25), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L30), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L46), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L58), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L67)
- [`ShowImage`](../../../../symbols/19.md#sym-1988b016dbaa430e0ae5452f15d2f8fa3243ef04): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L77), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L86), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L96), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L105)
- [`TranslateUIMessage`](../../../../symbols/22.md#sym-2278064f72fe141298bd46e24104ff55f181c2b4): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L41)
- [`Update`](../../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L36)

## Lexical fallback (review macro or parser coverage)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L76) `}else{`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/CharacterWindow/CharacterWindowCharStatMark.cpp#L95) `}else{`
