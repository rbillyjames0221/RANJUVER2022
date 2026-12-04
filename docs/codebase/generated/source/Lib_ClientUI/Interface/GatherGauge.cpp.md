# RanSource/Lib_ClientUI/Interface/GatherGauge.cpp

Source: [RanSource/Lib_ClientUI/Interface/GatherGauge.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp)

- Encoding: `utf-8-sig`; lines: 106
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L2) `GatherGauge.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/GatherGauge.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L3) `./BasicProgressBar.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicProgressBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicProgressBar.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L4) `BasicLineBoxEx.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicLineBoxEx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L5) `GLGaeaClient.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L6) `DxViewPort.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L7) `InnerInterface.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L11) `#endif`

## Function list
- [L13–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L13-L19) `CGatherGauge::CGatherGauge () : m_pGauge ( NULL ) , m_fGatherTime (0.0f) , m_fTime(0.0f) , m_dwGaeaID( GAEAID_NULL )` → [`CGatherGauge`](../../../symbols/45.md#sym-450ed51dac0fc86c75ee1c3e7c3b8a423a5a3c3b)
- [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L21-L23) `CGatherGauge::~CGatherGauge ()` → [`~CGatherGauge`](../../../symbols/1a.md#sym-1a5d68ce611dc9e8e27f7737f4ffe88acce6d79e)
- [L25–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L25-L34) `void CGatherGauge::CreateSubControl ()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L36-L40) `void CGatherGauge::SetTime ( float fTime )` → [`SetTime`](../../../symbols/c8.md#sym-c861da715e5e6132e3ae93ce87a9926d6f068980)
- [L42–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L42-L63) `void CGatherGauge::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L65–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L65-L79) `bool CGatherGauge::IS_VISIBLE_NAME ( D3DXVECTOR3 vPos, D3DXVECTOR3 & vScreen )` → [`IS_VISIBLE_NAME`](../../../symbols/5f.md#sym-5f001c4d4fd5e0efc6acb78ab9c386e19dac38ac)
- [L81–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L81-L106) `void CGatherGauge::UPDATE_POS (D3DXVECTOR3 vPos )` → [`UPDATE_POS`](../../../symbols/5d.md#sym-5d2cf50e12341814037374a8d70e4216355e8a85)

### CGatherGauge::CGatherGauge — [L13–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L13-L19)

`CGatherGauge::CGatherGauge () : m_pGauge ( NULL ) , m_fGatherTime (0.0f) , m_fTime(0.0f) , m_dwGaeaID( GAEAID_NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGatherGauge::~CGatherGauge — [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L21-L23)

`CGatherGauge::~CGatherGauge ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGatherGauge::CreateSubControl — [L25–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L25-L34)

`void CGatherGauge::CreateSubControl ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L27) **assignment_expression** `m_pGauge = new CBasicProgressBar`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L27) **new_expression** `new CBasicProgressBar`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L29) **call_expression** `m_pGauge->CreateSub ( this, "<string>" )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L30) **call_expression** `m_pGauge->CreateOverImage ( "<string>" )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L32) **call_expression** `RegisterControl ( m_pGauge )`

### CGatherGauge::SetTime — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L36-L40)

`void CGatherGauge::SetTime ( float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L38) **assignment_expression** `m_fGatherTime = fTime`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L39) **assignment_expression** `m_fTime = 0.0f`

### CGatherGauge::Update — [L42–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L42-L63)

`void CGatherGauge::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L44) **call_expression** `IsVisible ()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L44) **if_statement** `if ( !IsVisible () )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L44) **return_statement** `return;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L44) **unary_expression** `!IsVisible ()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L46) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L48) **assignment_expression** `m_fTime += fElapsedTime`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L49) **assignment_expression** `m_fTime = m_fGatherTime`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L49) **binary_expression** `m_fTime > m_fGatherTime`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L49) **if_statement** `if ( m_fTime > m_fGatherTime )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L51) **binary_expression** `m_fTime / m_fGatherTime`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L51) **init_declarator** `fPercent = m_fTime / m_fGatherTime`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L52) **call_expression** `m_pGauge->SetPercent ( fPercent )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L54) **binary_expression** `m_dwGaeaID != GAEAID_NULL`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L54) **if_statement** `if ( m_dwGaeaID != GAEAID_NULL )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L56) **call_expression** `GLGaeaClient::GetInstance()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L56) **call_expression** `GLGaeaClient::GetInstance().FindMaterialHeadPos( m_dwGaeaID )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L56) **init_declarator** `* vPos = GLGaeaClient::GetInstance().FindMaterialHeadPos( m_dwGaeaID )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L57) **if_statement** `if ( vPos )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L59) **call_expression** `UPDATE_POS( *vPos )`

### CGatherGauge::IS_VISIBLE_NAME — [L65–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L65-L79)

`bool CGatherGauge::IS_VISIBLE_NAME ( D3DXVECTOR3 vPos, D3DXVECTOR3 & vScreen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L67) **assignment_expression** `vScreen = DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L67) **call_expression** `DxViewPort::GetInstance()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L67) **call_expression** `DxViewPort::GetInstance().ComputeVec3Project ( &vPos, NULL )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L69) **call_expression** `CUIMan::GetResolution ()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L69) **init_declarator** `lResolution = CUIMan::GetResolution ()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L70) **binary_expression** `HIWORD(lResolution) - 30`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L70) **call_expression** `HIWORD(lResolution)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L70) **init_declarator** `X_RES = HIWORD(lResolution) - 30`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L71) **binary_expression** `LOWORD(lResolution) - 30`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L71) **call_expression** `LOWORD(lResolution)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L71) **init_declarator** `Y_RES = LOWORD(lResolution) - 30`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **binary_expression** `(vScreen.x<60) \|\| (vScreen.y<60)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **binary_expression** `(vScreen.x<60) \|\| (vScreen.y<60) \|\| (X_RES<vScreen.x)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **binary_expression** `(vScreen.x<60) \|\| (vScreen.y<60) \|\| (X_RES<vScreen.x) \|\| (Y_RES<vScreen.y)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **binary_expression** `X_RES<vScreen.x`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **binary_expression** `Y_RES<vScreen.y`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **binary_expression** `vScreen.x<60`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **binary_expression** `vScreen.y<60`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L73) **if_statement** `if ( (vScreen.x<60) \|\| (vScreen.y<60) \|\| (X_RES<vScreen.x) \|\| (Y_RES<vScreen.y) )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L75) **return_statement** `return false;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L78) **return_statement** `return true;`

### CGatherGauge::UPDATE_POS — [L81–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L81-L106)

`void CGatherGauge::UPDATE_POS (D3DXVECTOR3 vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L85) **call_expression** `IS_VISIBLE_NAME( vPos, vScreen )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L85) **if_statement** `if( !IS_VISIBLE_NAME( vPos, vScreen ) )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L85) **unary_expression** `!IS_VISIBLE_NAME( vPos, vScreen )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L87) **call_expression** `m_pGauge->SetVisibleSingle( FALSE )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L91) **call_expression** `GetGlobalPos ()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L91) **init_declarator** `& rcOriginPos = GetGlobalPos ()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L94) **assignment_expression** `vpos.x = floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f ))`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L94) **binary_expression** `rcOriginPos.sizeX * 0.5f`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L94) **binary_expression** `vScreen.x - ( rcOriginPos.sizeX * 0.5f )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L94) **call_expression** `floor(vScreen.x - ( rcOriginPos.sizeX * 0.5f ))`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L95) **assignment_expression** `vpos.y = floor(vScreen.y - rcOriginPos.sizeY)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L95) **binary_expression** `vScreen.y - rcOriginPos.sizeY`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L95) **call_expression** `floor(vScreen.y - rcOriginPos.sizeY)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L96) **assignment_expression** `vpos.y -= rcOriginPos.sizeY`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L99) **call_expression** `m_pGauge->SetVisibleSingle( TRUE )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **binary_expression** `abs( rcOriginPos.left - vpos.x ) > 1`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **binary_expression** `abs( rcOriginPos.left - vpos.x ) > 1 \|\| abs( rcOriginPos.top - vpos.y ) > 1`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **binary_expression** `abs( rcOriginPos.top - vpos.y ) > 1`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **binary_expression** `rcOriginPos.left - vpos.x`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **binary_expression** `rcOriginPos.top - vpos.y`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **call_expression** `abs( rcOriginPos.left - vpos.x )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **call_expression** `abs( rcOriginPos.top - vpos.y )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101) **if_statement** `if( abs( rcOriginPos.left - vpos.x ) > 1 \|\| abs( rcOriginPos.top - vpos.y ) > 1 )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L103) **call_expression** `SetGlobalPos( vpos )`

## Call-name cross-reference candidates
- [`ComputeVec3Project`](../../../symbols/40.md#sym-4014d20686c8389e87fd2aaaa528828e2c48378b): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L67)
- [`CreateOverImage`](../../../symbols/6d.md#sym-6daede13b26ab575c9f9475b11096eb35ec1940b): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L30)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L29)
- [`FindMaterialHeadPos`](../../../symbols/7a.md#sym-7a8d9aa9bf9db576018f4ead610ad63833b02cb1): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L56)
- [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L91)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L56), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L67)
- [`GetResolution`](../../../symbols/b2.md#sym-b25b1537a6d8edc6e3918f1e19cd150c9cfff0a5): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L69)
- [`HIWORD`](../../../symbols/9c.md#sym-9c58cf92622b194b459de86fc4a3bd735a09ca45): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L70)
- [`IS_VISIBLE_NAME`](../../../symbols/5f.md#sym-5f001c4d4fd5e0efc6acb78ab9c386e19dac38ac): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L85)
- [`IsVisible`](../../../symbols/bd.md#sym-bd72e7529f7c0c0d21132ca0b4ab87b2920e4236): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L44)
- [`LOWORD`](../../../symbols/b8.md#sym-b81f7d14b0cbc51adf9b004966244f9c24d44d57): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L71)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L32)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L103)
- [`SetPercent`](../../../symbols/fb.md#sym-fba13d404e5e68b7cb15041d01bbf346ea0fca97): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L52)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L87), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L99)
- [`UPDATE_POS`](../../../symbols/5d.md#sym-5d2cf50e12341814037374a8d70e4216355e8a85): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L59)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L46)
- [`abs`](../../../symbols/82.md#sym-82451b41fd7878180b6aa2b54e369cbec4e8032c): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L101)
- [`floor`](../../../symbols/36.md#sym-3684c9d3c05e7bee19e2728c6a5b2bbccf0cd9c7): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L94), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L95)

## Lexical fallback (review macro or parser coverage)
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GatherGauge.cpp#L89) `else`
