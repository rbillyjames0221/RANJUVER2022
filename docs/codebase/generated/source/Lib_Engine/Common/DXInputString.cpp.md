# RanSource/Lib_Engine/Common/DXInputString.cpp

Source: [RanSource/Lib_Engine/Common/DXInputString.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp)

- Encoding: `cp949`; lines: 95
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L20) `./DXInputString.h` — relative-exact: [RanSource/Lib_Engine/Common/DXInputString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L21) `./IMEEdit.h` — relative-exact: [RanSource/Lib_Engine/Common/IMEEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L22) `../DxCommon/DxFontMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)

## Types, fields, declarations, enumerators and macros
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L25-L26) **preproc_def** `#define new DEBUG_NEW`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L28) **declaration** `BOOL DXInputString::m_bCaratMove = FALSE;`

## Conditional compilation and directives
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L24) `#ifdef _DEBUG`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L25) `#define new DEBUG_NEW`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L26) `#endif`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined(PH_PARAM) \|\| defined(ID_PARAM) \|\| defined (JP_PARAM) \|\| defined(GS_PARAM) \|\| defined(_RELEASED)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L86) `#endif`

## Function list
- [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L30-L34) `DXInputString& DXInputString::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L36–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L36-L41) `DXInputString::DXInputString() : m_bOn( FALSE ) , m_pParentWnd( NULL )` → [`DXInputString`](../../../symbols/78.md#sym-78a38e12f500c407a9ecae9fa39ba6d99f046794)
- [L43–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L43-L48) `void DXInputString::Create ( CWnd *_pWnd, CRect &rtPosition )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L50-L53) `void DXInputString::Move ( CRect &rtPosition )` → [`Move`](../../../symbols/76.md#sym-76cdb950721642b6b8596d36d5a39f7705028b99)
- [L55–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L55-L61) `BOOL DXInputString::OnInput ()` → [`OnInput`](../../../symbols/17.md#sym-17456fd0ccad16b1ebd97fcadf2ad6ba3633b698)
- [L63–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L63-L71) `BOOL DXInputString::OffInput ()` → [`OffInput`](../../../symbols/db.md#sym-db17d9b31d90edd3b8bde1e2a5a8d083258a1c06)
- [L73–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L73-L95) `BOOL DXInputString::IsOn ()` → [`IsOn`](../../../symbols/7a.md#sym-7a4970d43b9a7769923b95ee65348616e58d5ae7)

### DXInputString::GetInstance — [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L30-L34)

`DXInputString& DXInputString::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L33) **return_statement** `return Instance;`

### DXInputString::DXInputString — [L36–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L36-L41)

`DXInputString::DXInputString() : m_bOn( FALSE ) , m_pParentWnd( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L40) **assignment_expression** `m_bCaratMove = TRUE`

### DXInputString::Create — [L43–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L43-L48)

`void DXInputString::Create ( CWnd *_pWnd, CRect &rtPosition )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L45) **assignment_expression** `m_pParentWnd = _pWnd`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L46) **call_expression** `m_editIME.Create ( NULL, rtPosition, m_pParentWnd, 1201 )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L47) **call_expression** `m_editIME.SetFont ( 0, NULL )`

### DXInputString::Move — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L50-L53)

`void DXInputString::Move ( CRect &rtPosition )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L52) **call_expression** `m_editIME.MoveWindow ( rtPosition.left, rtPosition.top, rtPosition.Width(), rtPosition.Height(), FALSE )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L52) **call_expression** `rtPosition.Height()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L52) **call_expression** `rtPosition.Width()`

### DXInputString::OnInput — [L55–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L55-L61)

`BOOL DXInputString::OnInput ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L57) **assignment_expression** `m_bOn = TRUE`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L58) **call_expression** `m_editIME.SetFocus()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L60) **return_statement** `return TRUE;`

### DXInputString::OffInput — [L63–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L63-L71)

`BOOL DXInputString::OffInput ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L65) **assignment_expression** `m_bOn = FALSE`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L66) **call_expression** `m_pParentWnd->SetFocus()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L68) **call_expression** `CRect(0,0,0,0)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L68) **call_expression** `Move ( CRect(0,0,0,0) )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L70) **return_statement** `return TRUE;`

### DXInputString::IsOn — [L73–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L73-L95)

`BOOL DXInputString::IsOn ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L75) **call_expression** `m_pParentWnd->GetFocus()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L75) **init_declarator** `*pWnd = m_pParentWnd->GetFocus()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L76) **if_statement** `if ( !pWnd )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L76) **unary_expression** `!pWnd`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L78) **call_expression** `OffInput ()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L79) **return_statement** `return FALSE;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined(PH_PARAM)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined(PH_PARAM) \|\| defined(ID_PARAM)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined(PH_PARAM) \|\| defined(ID_PARAM) \|\| defined (JP_PARAM)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined(PH_PARAM) \|\| defined(ID_PARAM) \|\| defined (JP_PARAM) \|\| defined(GS_PARAM)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L84) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined ( TW_PARAM ) \|\| defined ( HK_PARAM ) \|\| defined(PH_PARAM) \|\| defined(ID_PARAM) \|\| defined (JP_PARAM) \|\| defined(GS_PARAM) \|\| defined(_RELEASED)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L85) **return_statement** `return m_bOn;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L88) **binary_expression** `pWnd != (CWnd*)(&m_editIME)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L88) **cast_expression** `(CWnd*)(&m_editIME)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L88) **if_statement** `if ( pWnd != (CWnd*)(&m_editIME) )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L90) **call_expression** `OffInput ()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L91) **return_statement** `return FALSE;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L94) **return_statement** `return m_bOn;`

## Global, member initializer and inline expression evidence
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L28) **init_declarator** `DXInputString::m_bCaratMove = FALSE`

## Call-name cross-reference candidates
- [`CRect`](../../../symbols/22.md#sym-22f8a48c52a7fb1603722f020c236538219e76a8): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L68)
- [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L46)
- [`GetFocus`](../../../symbols/d8.md#sym-d8ec6fb87ad7f43c4a7f602141fc255a1af03cb3): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L75)
- [`Height`](../../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L52)
- [`Move`](../../../symbols/76.md#sym-76cdb950721642b6b8596d36d5a39f7705028b99): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L68)
- [`MoveWindow`](../../../symbols/02.md#sym-020f8c0805540df8241b41730dfec4326d9b8287): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L52)
- [`OffInput`](../../../symbols/db.md#sym-db17d9b31d90edd3b8bde1e2a5a8d083258a1c06): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L78), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L90)
- [`SetFocus`](../../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L58), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L66)
- [`SetFont`](../../../symbols/92.md#sym-921c290870af9cccac4deb320de7b1112806efc5): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L47)
- [`Width`](../../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L52)

## Lexical fallback (review macro or parser coverage)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp#L43) `void DXInputString::Create ( CWnd *_pWnd, CRect &rtPosition )`
