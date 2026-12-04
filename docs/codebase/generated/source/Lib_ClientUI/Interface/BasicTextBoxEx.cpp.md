# RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp

Source: [RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp)

- Encoding: `utf-8-sig`; lines: 188
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L2) `BasicTextBoxEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L8) **declaration** `const int CBasicTextBoxEx::nNOT_VISIBLE = -1;`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L6) `#endif`

## Function list
- [L10–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L10-L19) `CBasicTextBoxEx::CBasicTextBoxEx () : m_pMouseOverImage ( NULL ), m_pMouseClickImage ( NULL ), m_bSensitive ( false ), m_bSensitiveView ( false ), m_nSELECTED_INDEX ( nNOT_VISIBLE ), m_nMouseOverLine ( nNOT_VISIBLE ), m_bSelectInit( true )` → [`CBasicTextBoxEx`](../../../symbols/5b.md#sym-5bc4c291623bb9d3554b1e1738e6d63dd486c1f7)
- [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L21-L23) `CBasicTextBoxEx::~CBasicTextBoxEx ()` → [`~CBasicTextBoxEx`](../../../symbols/7a.md#sym-7aaba8ceac1e540415524c9fed91485085f110d4)
- [L25–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L25-L35) `void CBasicTextBoxEx::CreateMouseClick ( D3DCOLOR dwMouseOverLineColor )` → [`CreateMouseClick`](../../../symbols/7d.md#sym-7da95e6933fa08d26b89047f03e4c5dbb1d8179d)
- [L37–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L37-L47) `void CBasicTextBoxEx::CreateMouseOver ( D3DCOLOR dwMouseOverLineColor )` → [`CreateMouseOver`](../../../symbols/14.md#sym-141e1f9241e48e91ef22d301228dcdcafe1a91dd)
- [L49–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L49-L54) `void CBasicTextBoxEx::SetSensitive ( const bool& bSensitive )` → [`SetSensitive`](../../../symbols/e1.md#sym-e18adb8642fb23cd3afbf03db11565b12a98a9c8)
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L56-L59) `void CBasicTextBoxEx::SetSelectInit( const bool& bSelectInit )` → [`SetSelectInit`](../../../symbols/ff.md#sym-ff1c5063c3ad611da43a9c7ea487992505a5e5e3)
- [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L61-L64) `void CBasicTextBoxEx::SetSensitiveView ( const bool& bSensitive )` → [`SetSensitiveView`](../../../symbols/5c.md#sym-5c1f64097da9c49ea3c8b9437f0afe03c2b2ceae)
- [L66–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L66-L97) `void CBasicTextBoxEx::UpdateMousePos ( int x, int y )` → [`UpdateMousePos`](../../../symbols/03.md#sym-03de01cd11f4c8ab5b1d5f752c0ff21cc7577ab0)
- [L99–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L99-L133) `void CBasicTextBoxEx::UpdateMouseClickImage ()` → [`UpdateMouseClickImage`](../../../symbols/d8.md#sym-d8317375dc28cd253b7822b9dc1fe07cc51cb593)
- [L135–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L135-L157) `void CBasicTextBoxEx::UpdateMouseOverImage ( )` → [`UpdateMouseOverImage`](../../../symbols/6c.md#sym-6ccc85a8b3fa42bea0d0fbc11ebb6698850b206d)
- [L159–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L159-L173) `void CBasicTextBoxEx::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L175–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L175-L178) `int CBasicTextBoxEx::GetSelectPos ()` → [`GetSelectPos`](../../../symbols/58.md#sym-580a32ee7006ef2ed5478a5c7f142a77b16c4bb8)
- [L180–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L180-L188) `void CBasicTextBoxEx::ClearText ()` → [`ClearText`](../../../symbols/c7.md#sym-c7e09276908771fb290e463c089aead2fcaf86d7)

### CBasicTextBoxEx::CBasicTextBoxEx — [L10–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L10-L19)

`CBasicTextBoxEx::CBasicTextBoxEx () : m_pMouseOverImage ( NULL ), m_pMouseClickImage ( NULL ), m_bSensitive ( false ), m_bSensitiveView ( false ), m_nSELECTED_INDEX ( nNOT_VISIBLE ), m_nMouseOverLine ( nNOT_VISIBLE ), m_bSelectInit( true )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicTextBoxEx::~CBasicTextBoxEx — [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L21-L23)

`CBasicTextBoxEx::~CBasicTextBoxEx ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicTextBoxEx::CreateMouseClick — [L25–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L25-L35)

`void CBasicTextBoxEx::CreateMouseClick ( D3DCOLOR dwMouseOverLineColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L27) **init_declarator** `* pMouseOverLine = new CUIControl`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L27) **new_expression** `new CUIControl`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L28) **binary_expression** `UI_FLAG_XSIZE \| UI_FLAG_YSIZE`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L28) **call_expression** `pMouseOverLine->CreateSub ( this, "<string>", UI_FLAG_XSIZE \| UI_FLAG_YSIZE )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L29) **call_expression** `pMouseOverLine->SetVisibleSingle ( FALSE )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L30) **call_expression** `pMouseOverLine->SetUseRender ( TRUE )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L31) **call_expression** `RegisterControl ( pMouseOverLine )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L32) **assignment_expression** `m_pMouseClickImage = pMouseOverLine`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L34) **assignment_expression** `m_dwMouseOverImageColor = dwMouseOverLineColor`

### CBasicTextBoxEx::CreateMouseOver — [L37–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L37-L47)

`void CBasicTextBoxEx::CreateMouseOver ( D3DCOLOR dwMouseOverLineColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L39) **init_declarator** `* pMouseOverLine = new CUIControl`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L39) **new_expression** `new CUIControl`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L40) **binary_expression** `UI_FLAG_XSIZE \| UI_FLAG_YSIZE`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L40) **call_expression** `pMouseOverLine->CreateSub ( this, "<string>", UI_FLAG_XSIZE \| UI_FLAG_YSIZE )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L41) **call_expression** `pMouseOverLine->SetVisibleSingle ( FALSE )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L42) **call_expression** `pMouseOverLine->SetUseRender ( TRUE )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L43) **call_expression** `RegisterControl ( pMouseOverLine )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L44) **assignment_expression** `m_pMouseOverImage = pMouseOverLine`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L46) **assignment_expression** `m_dwMouseOverImageColor = dwMouseOverLineColor`

### CBasicTextBoxEx::SetSensitive — [L49–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L49-L54)

`void CBasicTextBoxEx::SetSensitive ( const bool& bSensitive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L51) **assignment_expression** `m_bSensitive = bSensitive`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L53) **call_expression** `SetSensitiveView ( bSensitive )`

### CBasicTextBoxEx::SetSelectInit — [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L56-L59)

`void CBasicTextBoxEx::SetSelectInit( const bool& bSelectInit )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L58) **assignment_expression** `m_bSelectInit = bSelectInit`

### CBasicTextBoxEx::SetSensitiveView — [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L61-L64)

`void CBasicTextBoxEx::SetSensitiveView ( const bool& bSensitive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L63) **assignment_expression** `m_bSensitiveView = bSensitive`

### CBasicTextBoxEx::UpdateMousePos — [L66–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L66-L97)

`void CBasicTextBoxEx::UpdateMousePos ( int x, int y )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L68) **assignment_expression** `m_nMouseOverLine = nNOT_VISIBLE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L68) **if_statement** `if( m_bSelectInit )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L70) **call_expression** `GetMessageEx ()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L70) **init_declarator** `dwMsg = GetMessageEx ()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L71) **call_expression** `CHECK_MOUSE_IN ( dwMsg )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L71) **if_statement** `if ( !CHECK_MOUSE_IN ( dwMsg ) )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L71) **return_statement** `return ;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L71) **unary_expression** `!CHECK_MOUSE_IN ( dwMsg )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L73) **call_expression** `GetGlobalPos ()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L73) **init_declarator** `& rcGlobalPos = GetGlobalPos ()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L75) **init_declarator** `nPartIndex = 0`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L76) **init_declarator** `nLineIndex = 0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L77) **call_expression** `FindStartIndex ( nPartIndex, nLineIndex, GetCurLine() )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L77) **call_expression** `GetCurLine()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L79) **binary_expression** `i < GetCount()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L79) **call_expression** `GetCount()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L79) **for_statement** `for ( int i = nPartIndex; i < GetCount(); i++ )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L79) **init_declarator** `i = nPartIndex`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L79) **update_expression** `i++`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L82) **call_expression** `GetPartInfo ( i, rcPart )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L84) **if_statement** `if ( !m_bSensitive )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L84) **unary_expression** `!m_bSensitive`
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L86-L87) **assignment_expression** `rcPart = UIRECT ( rcGlobalPos.left, rcPart.top, rcGlobalPos.sizeX, rcPart.sizeY )`
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L86-L87) **call_expression** `UIRECT ( rcGlobalPos.left, rcPart.top, rcGlobalPos.sizeX, rcPart.sizeY )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L90) **binary_expression** `x >rcPart.left`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L90) **binary_expression** `x >rcPart.left && x<rcPart.right`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L90) **binary_expression** `x<rcPart.right`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L90) **if_statement** `if ( (x >rcPart.left && x<rcPart.right) && (y> rcPart.top && y<rcPart.bottom) )`
- [L90–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L90-L91) **binary_expression** `(x >rcPart.left && x<rcPart.right) && (y> rcPart.top && y<rcPart.bottom)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L91) **binary_expression** `y<rcPart.bottom`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L91) **binary_expression** `y> rcPart.top`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L91) **binary_expression** `y> rcPart.top && y<rcPart.bottom`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L93) **assignment_expression** `m_nMouseOverLine = i`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L94) **return_statement** `return ;`

### CBasicTextBoxEx::UpdateMouseClickImage — [L99–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L99-L133)

`void CBasicTextBoxEx::UpdateMouseClickImage ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L101) **binary_expression** `m_nMouseOverLine < GetTotalLine ()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L101) **call_expression** `GetTotalLine ()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L101) **if_statement** `if ( m_nMouseOverLine < GetTotalLine () )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L103) **call_expression** `GetMessageEx ()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L103) **init_declarator** `dwMsg = GetMessageEx ()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L104) **call_expression** `CHECK_MOUSEIN_LBUPLIKE ( dwMsg )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L104) **if_statement** `if ( CHECK_MOUSEIN_LBUPLIKE ( dwMsg ) )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L106) **assignment_expression** `m_nSELECTED_INDEX = m_nMouseOverLine`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L109) **binary_expression** `m_nSELECTED_INDEX == nNOT_VISIBLE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L109) **if_statement** `if ( m_nSELECTED_INDEX == nNOT_VISIBLE )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L109) **return_statement** `return ;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L111) **call_expression** `GetCurLine ()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L111) **init_declarator** `nCurLine = GetCurLine ()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L112) **call_expression** `GetVisibleLine ()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L112) **init_declarator** `nVisibleLine = GetVisibleLine ()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L113) **binary_expression** `(nCurLine + nVisibleLine) < m_nSELECTED_INDEX`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L113) **binary_expression** `m_nSELECTED_INDEX < nCurLine`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L113) **binary_expression** `m_nSELECTED_INDEX < nCurLine \|\| (nCurLine + nVisibleLine) < m_nSELECTED_INDEX`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L113) **binary_expression** `nCurLine + nVisibleLine`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L113) **if_statement** `if ( m_nSELECTED_INDEX < nCurLine \|\| (nCurLine + nVisibleLine) < m_nSELECTED_INDEX )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L115) **call_expression** `m_pMouseClickImage->SetVisibleSingle ( FALSE )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L116) **return_statement** `return ;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L120) **call_expression** `GetPartInfo ( m_nSELECTED_INDEX, rcMousePos )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L120) **if_statement** `if ( !GetPartInfo ( m_nSELECTED_INDEX, rcMousePos ) )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L120) **return_statement** `return ;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L120) **unary_expression** `!GetPartInfo ( m_nSELECTED_INDEX, rcMousePos )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L122) **if_statement** `if ( !m_bSensitiveView )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L122) **unary_expression** `!m_bSensitiveView`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L124) **call_expression** `GetGlobalPos ()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L124) **init_declarator** `& rcGlobalPos = GetGlobalPos ()`
- [L125–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L125-L126) **assignment_expression** `rcMousePos = UIRECT ( rcGlobalPos.left, rcMousePos.top, rcGlobalPos.sizeX, rcMousePos.sizeY )`
- [L125–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L125-L126) **call_expression** `UIRECT ( rcGlobalPos.left, rcMousePos.top, rcGlobalPos.sizeX, rcMousePos.sizeY )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L129) **call_expression** `m_pMouseClickImage->SetGlobalPos ( rcMousePos )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L130) **call_expression** `m_pMouseClickImage->SetVisibleSingle ( TRUE )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L131) **call_expression** `m_pMouseClickImage->SetDiffuse ( m_dwMouseOverImageColor )`

### CBasicTextBoxEx::UpdateMouseOverImage — [L135–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L135-L157)

`void CBasicTextBoxEx::UpdateMouseOverImage ( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L137) **binary_expression** `m_nMouseOverLine == nNOT_VISIBLE`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L137) **if_statement** `if ( m_nMouseOverLine == nNOT_VISIBLE )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L137) **return_statement** `return ;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L138) **binary_expression** `m_nMouseOverLine < GetTotalLine ()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L138) **call_expression** `GetTotalLine ()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L138) **if_statement** `if ( m_nMouseOverLine < GetTotalLine () )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L141) **call_expression** `GetPartInfo ( m_nMouseOverLine, rcMousePos )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L141) **if_statement** `if ( !GetPartInfo ( m_nMouseOverLine, rcMousePos ) )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L141) **return_statement** `return ;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L141) **unary_expression** `!GetPartInfo ( m_nMouseOverLine, rcMousePos )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L143) **if_statement** `if ( !m_bSensitive )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L143) **unary_expression** `!m_bSensitive`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L145) **call_expression** `GetGlobalPos ()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L145) **init_declarator** `& rcGlobalPos = GetGlobalPos ()`
- [L146–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L146-L147) **assignment_expression** `rcMousePos = UIRECT ( rcGlobalPos.left, rcMousePos.top, rcGlobalPos.sizeX, rcMousePos.sizeY )`
- [L146–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L146-L147) **call_expression** `UIRECT ( rcGlobalPos.left, rcMousePos.top, rcGlobalPos.sizeX, rcMousePos.sizeY )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L150) **call_expression** `m_pMouseOverImage->SetGlobalPos ( rcMousePos )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L151) **if_statement** `if ( m_pMouseOverImage )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L153) **call_expression** `m_pMouseOverImage->SetVisibleSingle ( TRUE )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L154) **call_expression** `m_pMouseOverImage->SetDiffuse ( m_dwMouseOverImageColor )`

### CBasicTextBoxEx::Update — [L159–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L159-L173)

`void CBasicTextBoxEx::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L161) **call_expression** `CBasicTextBox::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L163) **assignment_expression** `m_nMouseOverLine = nNOT_VISIBLE`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L163) **if_statement** `if( m_bSelectInit )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L164) **call_expression** `m_pMouseOverImage->SetVisibleSingle ( FALSE )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L164) **if_statement** `if ( m_pMouseOverImage )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L166) **if_statement** `if ( bFirstControl )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L168) **call_expression** `UpdateMousePos ( x, y )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L169) **call_expression** `UpdateMouseOverImage ()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L169) **if_statement** `if ( m_pMouseOverImage )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L170) **call_expression** `UpdateMouseClickImage ()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L170) **if_statement** `if ( m_pMouseClickImage )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L171) **call_expression** `CDebugSet::ToView ( 1, 5, "<string>", m_nMouseOverLine/*GetSelectPos()*/ )`

### CBasicTextBoxEx::GetSelectPos — [L175–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L175-L178)

`int CBasicTextBoxEx::GetSelectPos ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L177) **return_statement** `return m_nMouseOverLine;`

### CBasicTextBoxEx::ClearText — [L180–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L180-L188)

`void CBasicTextBoxEx::ClearText ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L182) **call_expression** `CBasicTextBox::ClearText ()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L183) **assignment_expression** `m_nMouseOverLine = nNOT_VISIBLE`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L184) **assignment_expression** `m_nSELECTED_INDEX = nNOT_VISIBLE`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L186) **call_expression** `m_pMouseOverImage->SetVisibleSingle ( FALSE )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L186) **if_statement** `if ( m_pMouseOverImage )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L187) **call_expression** `m_pMouseClickImage->SetVisibleSingle ( FALSE )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L187) **if_statement** `if ( m_pMouseClickImage )`

## Global, member initializer and inline expression evidence
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L8) **init_declarator** `CBasicTextBoxEx::nNOT_VISIBLE = -1`

## Call-name cross-reference candidates
- [`CHECK_MOUSEIN_LBUPLIKE`](../../../symbols/e6.md#sym-e6cb7dc7496b42f7e0130de473aa504532880837): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L104)
- [`CHECK_MOUSE_IN`](../../../symbols/98.md#sym-982dac5f4ade0db0f5b81298dfcf647eee5e560c): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L71)
- [`ClearText`](../../../symbols/c7.md#sym-c7e09276908771fb290e463c089aead2fcaf86d7): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L182)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L28), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L40)
- [`FindStartIndex`](../../../symbols/cc.md#sym-cc49954763122df8d3865fc71cf9761ea4435b08): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L77)
- [`GetCount`](../../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L79)
- [`GetCurLine`](../../../symbols/ef.md#sym-ef689ea07468f52be1f0e5539971565a754a77d9): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L77), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L111)
- [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L73), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L124), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L145)
- [`GetMessageEx`](../../../symbols/04.md#sym-04ca7a0b42e009b589b0976a606896a80b4784a5): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L70), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L103)
- [`GetPartInfo`](../../../symbols/a3.md#sym-a3b5ce9aba5b0eaa89e841e52b261a7df343159e): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L82), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L120), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L141)
- [`GetTotalLine`](../../../symbols/98.md#sym-983e2de7bcdd947fe35b490549848d2ad2616ca0): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L101), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L138)
- [`GetVisibleLine`](../../../symbols/b4.md#sym-b4b83f60a7515157ebf8969016abbaa39e2cce5d): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L112)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L31), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L43)
- [`SetDiffuse`](../../../symbols/b1.md#sym-b1acbd7a045e9d90857d65a10d49e1fd0ace2dd3): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L131), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L154)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L129), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L150)
- [`SetSensitiveView`](../../../symbols/5c.md#sym-5c1f64097da9c49ea3c8b9437f0afe03c2b2ceae): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L53)
- [`SetUseRender`](../../../symbols/d4.md#sym-d444fa31b822778a518a299f8d1dda77bb0e6893): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L30), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L42)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L29), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L41), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L115), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L130), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L153), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L164), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L186), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L187)
- [`ToView`](../../../symbols/1b.md#sym-1b4a0a91bb71bc7079ba545a11d0ca97d8de9202): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L171)
- [`UIRECT`](../../../symbols/e8.md#sym-e8c4f5af845d7afc199f6241cd4aa18b066e472f): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L86), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L125), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L146)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L161)
- [`UpdateMouseClickImage`](../../../symbols/d8.md#sym-d8317375dc28cd253b7822b9dc1fe07cc51cb593): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L170)
- [`UpdateMouseOverImage`](../../../symbols/6c.md#sym-6ccc85a8b3fa42bea0d0fbc11ebb6698850b206d): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L169)
- [`UpdateMousePos`](../../../symbols/03.md#sym-03de01cd11f4c8ab5b1d5f752c0ff21cc7577ab0): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBoxEx.cpp#L168)
