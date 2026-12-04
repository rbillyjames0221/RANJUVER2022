# RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp

Source: [RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp)

- Encoding: `utf-8-sig`; lines: 242
- Parsed function definitions: 18; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L2) `BasicAnimationBox.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicAnimationBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L6) `#endif`

## Function list
- [L8–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L8-L20) `CBasicAnimationBox::CBasicAnimationBox() :m_bPause(FALSE) ,m_bMoveDir(TRUE) ,m_dwAniMode(NORMAL_ANI) ,m_dwRenderPic(0) ,m_fAniTime(0.0f) ,m_fEndTime(0.0f) ,m_TotElapsedTime(0.0f) ,m_fLastRenderTime(0.0f) ,m_bLoop(TRUE) ,m_pBackImage(NULL)` → [`CBasicAnimationBox`](../../../symbols/1b.md#sym-1bd4118ae1e0fd86727e418679d6c29a3e5b1eec)
- [L22–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L22-L24) `CBasicAnimationBox::~CBasicAnimationBox()` → [`~CBasicAnimationBox`](../../../symbols/06.md#sym-060f548078db4af46ca2a90d9ad6b51591958d64)
- [L26–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L26-L33) `void CBasicAnimationBox::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L35–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L35-L48) `void CBasicAnimationBox::InitAnimateFrame()` → [`InitAnimateFrame`](../../../symbols/1e.md#sym-1ef56c88276ee03fd47db2816f46bec01ec5e1e0)
- [L50–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L50-L62) `void CBasicAnimationBox::CreateAni( const char *keyvalue, DWORD AniType )` → [`CreateAni`](../../../symbols/1c.md#sym-1ca968913ccfcc844c349734410ae14a8fca1529)
- [L64–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L64-L72) `void CBasicAnimationBox::AddAni (const char* keyvalue)` → [`AddAni`](../../../symbols/b9.md#sym-b935d448188eb882d637cb201fde52f8aa130e3c)
- [L74–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L74-L82) `void CBasicAnimationBox::SetBackImage( const char* keyvalue )` → [`SetBackImage`](../../../symbols/af.md#sym-afeba5e39bc70cd134b44271fa9ad4a1fd4b502f)
- [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L84-L87) `void CBasicAnimationBox::SetAniTime ( float fTime )` → [`SetAniTime`](../../../symbols/a3.md#sym-a395578cf630715fca346f69cca7c78a893c118d)
- [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L89-L92) `float CBasicAnimationBox::GetAniTime ()` → [`GetAniTime`](../../../symbols/7c.md#sym-7c9cdb624dedec0d19438e847c546ecbba96324e)
- [L94–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L94-L97) `void CBasicAnimationBox::SetEndTime ( float fTime )` → [`SetEndTime`](../../../symbols/5e.md#sym-5e2ec2c79d9851e6edf7f4c93769463378d223db)
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L99-L102) `float CBasicAnimationBox::GetEndTime ()` → [`GetEndTime`](../../../symbols/e8.md#sym-e89f3faf5fd620914f0ef90de0d0c2025ee84e92)
- [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L105-L108) `void CBasicAnimationBox::SetAniType ( DWORD dwAni)` → [`SetAniType`](../../../symbols/36.md#sym-36ac4934b425f7c9ceab93531637caa751526ae3)
- [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L110-L113) `DWORD CBasicAnimationBox::GetAniType ()` → [`GetAniType`](../../../symbols/81.md#sym-818a120f3afd2f7a981655ba08ccd183d7b3d598)
- [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L115-L118) `void CBasicAnimationBox::SetPause ( BOOL bPause)` → [`SetPause`](../../../symbols/a3.md#sym-a3a37fbb3bcbf881a6d7e2363ab264f459da1e4e)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L120-L123) `void CBasicAnimationBox::SetAniDiffuse( D3DXCOLOR d3dColor )` → [`SetAniDiffuse`](../../../symbols/f6.md#sym-f6c7a2553b4048754e54e0910ad8696fc233f070)
- [L125–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L125-L148) `void CBasicAnimationBox::TranslateMouseMessage ( DWORD dwMsg )` → [`TranslateMouseMessage`](../../../symbols/2c.md#sym-2c252e83fbbe749a9f817480c1d17b06465de9a8)
- [L150–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L150-L163) `void CBasicAnimationBox::SetVisibleSingle ( BOOL bVisible )` → [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a)
- [L166–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L166-L241) `void CBasicAnimationBox::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)

### CBasicAnimationBox::CBasicAnimationBox — [L8–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L8-L20)

`CBasicAnimationBox::CBasicAnimationBox() :m_bPause(FALSE) ,m_bMoveDir(TRUE) ,m_dwAniMode(NORMAL_ANI) ,m_dwRenderPic(0) ,m_fAniTime(0.0f) ,m_fEndTime(0.0f) ,m_TotElapsedTime(0.0f) ,m_fLastRenderTime(0.0f) ,m_bLoop(TRUE) ,m_pBackImage(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicAnimationBox::~CBasicAnimationBox — [L22–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L22-L24)

`CBasicAnimationBox::~CBasicAnimationBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicAnimationBox::Reset — [L26–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L26-L33)

`void CBasicAnimationBox::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L28) **call_expression** `CUIControl::Reset()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L29) **assignment_expression** `m_bPause = FALSE`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L30) **assignment_expression** `m_TotElapsedTime = 0.0f`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L31) **assignment_expression** `m_dwRenderPic = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L32) **assignment_expression** `m_fLastRenderTime = 0.0f`

### CBasicAnimationBox::InitAnimateFrame — [L35–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L35-L48)

`void CBasicAnimationBox::InitAnimateFrame()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L37) **call_expression** `Reset()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L39) **assignment_expression** `m_bEndAnimate = FALSE`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41) **binary_expression** `index<signed(m_pAniControl.size())`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41) **call_expression** `m_pAniControl.size()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41) **call_expression** `signed(m_pAniControl.size())`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41) **for_statement** `for( int index=0;index<signed(m_pAniControl.size());index++)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41) **init_declarator** `index=0`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41) **update_expression** `index++`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L43) **call_expression** `m_pAniControl[index]->SetVisibleSingle(FALSE)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L46) **call_expression** `m_pAniControl[m_dwRenderPic]->SetVisibleSingle(TRUE)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L47) **call_expression** `m_pBackImage->SetVisibleSingle( TRUE )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L47) **if_statement** `if ( m_pBackImage )`

### CBasicAnimationBox::CreateAni — [L50–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L50-L62)

`void CBasicAnimationBox::CreateAni( const char *keyvalue, DWORD AniType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L52) **call_expression** `m_pAniControl.clear()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L54) **init_declarator** `* pAniControl = new CUIControl`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L54) **new_expression** `new CUIControl`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L55) **call_expression** `pAniControl->CreateSub ( this, keyvalue )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L56) **call_expression** `pAniControl->SetVisibleSingle ( TRUE )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L57) **call_expression** `RegisterControl ( pAniControl )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L59) **call_expression** `m_pAniControl.push_back(pAniControl)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L61) **assignment_expression** `m_dwAniMode = AniType`

### CBasicAnimationBox::AddAni — [L64–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L64-L72)

`void CBasicAnimationBox::AddAni (const char* keyvalue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L66) **init_declarator** `* pAniControl = new CUIControl`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L66) **new_expression** `new CUIControl`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L67) **call_expression** `pAniControl->CreateSub ( this, keyvalue )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L68) **call_expression** `pAniControl->SetVisibleSingle ( FALSE )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L69) **call_expression** `RegisterControl ( pAniControl )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L71) **call_expression** `m_pAniControl.push_back(pAniControl)`

### CBasicAnimationBox::SetBackImage — [L74–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L74-L82)

`void CBasicAnimationBox::SetBackImage( const char* keyvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L76) **init_declarator** `* pUIControl = new CUIControl`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L76) **new_expression** `new CUIControl`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L77) **call_expression** `pUIControl->CreateSub ( this, keyvalue )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L78) **call_expression** `pUIControl->SetVisibleSingle ( FALSE )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L79) **call_expression** `RegisterControl ( pUIControl )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L81) **assignment_expression** `m_pBackImage = pUIControl`

### CBasicAnimationBox::SetAniTime — [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L84-L87)

`void CBasicAnimationBox::SetAniTime ( float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L86) **assignment_expression** `m_fAniTime = fTime`

### CBasicAnimationBox::GetAniTime — [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L89-L92)

`float CBasicAnimationBox::GetAniTime ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L91) **return_statement** `return m_fAniTime;`

### CBasicAnimationBox::SetEndTime — [L94–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L94-L97)

`void CBasicAnimationBox::SetEndTime ( float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L96) **assignment_expression** `m_fEndTime = fTime`

### CBasicAnimationBox::GetEndTime — [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L99-L102)

`float CBasicAnimationBox::GetEndTime ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L101) **return_statement** `return m_fEndTime;`

### CBasicAnimationBox::SetAniType — [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L105-L108)

`void CBasicAnimationBox::SetAniType ( DWORD dwAni)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L107) **assignment_expression** `m_dwAniMode = dwAni`

### CBasicAnimationBox::GetAniType — [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L110-L113)

`DWORD CBasicAnimationBox::GetAniType ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L112) **return_statement** `return m_dwAniMode;`

### CBasicAnimationBox::SetPause — [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L115-L118)

`void CBasicAnimationBox::SetPause ( BOOL bPause)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L117) **assignment_expression** `m_bPause = bPause`

### CBasicAnimationBox::SetAniDiffuse — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L120-L123)

`void CBasicAnimationBox::SetAniDiffuse( D3DXCOLOR d3dColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CBasicAnimationBox::TranslateMouseMessage — [L125–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L125-L148)

`void CBasicAnimationBox::TranslateMouseMessage ( DWORD dwMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L128) **switch_statement** `switch ( m_dwAniMode )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L130) **case_statement** `case NORMAL_ANI`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L134) **break_statement** `break;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L136) **case_statement** `case PINGPONG_ANI`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L140) **break_statement** `break;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L142) **case_statement** `case BACK_ANI`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L146) **break_statement** `break;`

### CBasicAnimationBox::SetVisibleSingle — [L150–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L150-L163)

`void CBasicAnimationBox::SetVisibleSingle ( BOOL bVisible )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L152) **call_expression** `CUIGroup::SetVisibleSingle ( bVisible )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L154) **if_statement** `if( bVisible )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L156) **call_expression** `Reset()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L160) **call_expression** `Reset()`

### CBasicAnimationBox::Update — [L166–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L166-L241)

`void CBasicAnimationBox::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L168) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L170) **binary_expression** `m_bPause \|\| m_bEndAnimate`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L170) **if_statement** `if( m_bPause \|\| m_bEndAnimate )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L170) **return_statement** `return;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L172) **assignment_expression** `m_TotElapsedTime += fElapsedTime`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L173) **binary_expression** `m_TotElapsedTime < m_fEndTime`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L173) **if_statement** `if ( m_TotElapsedTime < m_fEndTime)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L176) **binary_expression** `m_TotElapsedTime - m_fLastRenderTime`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L176) **binary_expression** `m_TotElapsedTime - m_fLastRenderTime > m_fAniTime`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L176) **if_statement** `if ( m_TotElapsedTime - m_fLastRenderTime > m_fAniTime )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L179) **switch_statement** `switch ( m_dwAniMode )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L181) **case_statement** `case NORMAL_ANI`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L183) **update_expression** `m_dwRenderPic++`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L184) **binary_expression** `m_dwRenderPic >= m_pAniControl.size()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L184) **call_expression** `m_pAniControl.size()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L184) **if_statement** `if( m_dwRenderPic >= m_pAniControl.size() )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L186) **if_statement** `if( m_bLoop )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L188) **assignment_expression** `m_dwRenderPic = 0`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L190) **assignment_expression** `m_dwRenderPic = m_pAniControl.size()-1`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L190) **binary_expression** `m_pAniControl.size()-1`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L190) **call_expression** `m_pAniControl.size()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L194) **break_statement** `break;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L196) **case_statement** `case PINGPONG_ANI`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L198) **if_statement** `if ( m_bMoveDir)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L200) **update_expression** `m_dwRenderPic++`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L201) **binary_expression** `m_dwRenderPic >= m_pAniControl.size()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L201) **call_expression** `m_pAniControl.size()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L201) **if_statement** `if( m_dwRenderPic >= m_pAniControl.size() )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L203) **assignment_expression** `m_dwRenderPic = (DWORD)m_pAniControl.size() - 2`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L203) **binary_expression** `(DWORD)m_pAniControl.size() - 2`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L203) **call_expression** `m_pAniControl.size()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L203) **cast_expression** `(DWORD)m_pAniControl.size()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L204) **assignment_expression** `m_bMoveDir = FALSE`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L209) **update_expression** `m_dwRenderPic--`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L210) **binary_expression** `m_dwRenderPic < 0`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L210) **if_statement** `if( m_dwRenderPic < 0)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L212) **assignment_expression** `m_dwRenderPic = 1`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L213) **assignment_expression** `m_bMoveDir = TRUE`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L217) **break_statement** `break;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L219) **case_statement** `case BACK_ANI`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L221) **update_expression** `m_dwRenderPic--`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L222) **assignment_expression** `m_dwRenderPic = (DWORD)m_pAniControl.size() - 1`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L222) **binary_expression** `(DWORD)m_pAniControl.size() - 1`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L222) **binary_expression** `m_dwRenderPic < 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L222) **call_expression** `m_pAniControl.size()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L222) **cast_expression** `(DWORD)m_pAniControl.size()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L222) **if_statement** `if( m_dwRenderPic < 0)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L224) **break_statement** `break;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227) **binary_expression** `index<signed(m_pAniControl.size())`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227) **call_expression** `m_pAniControl.size()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227) **call_expression** `signed(m_pAniControl.size())`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227) **for_statement** `for( int index=0;index<signed(m_pAniControl.size());index++)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227) **init_declarator** `index=0`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227) **update_expression** `index++`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L229) **call_expression** `m_pAniControl[index]->SetVisibleSingle(FALSE)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L232) **call_expression** `m_pAniControl[m_dwRenderPic]->SetVisibleSingle(TRUE)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L234) **assignment_expression** `m_fLastRenderTime = m_TotElapsedTime`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L237) **assignment_expression** `m_bEndAnimate = TRUE`

## Call-name cross-reference candidates
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L55), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L67), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L77)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L57), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L69), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L79)
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L28), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L37), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L156), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L160)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L43), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L47), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L56), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L68), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L78), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L152), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L229), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L232)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L168)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L52)
- [`push_back`](../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L59), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L71)
- [`signed`](../../../symbols/07.md#sym-07235a8030d5a88af6a6a75f86f3b44f0cfe926c): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L41), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L184), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L190), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L201), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L203), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L222), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L227)

## Lexical fallback (review macro or parser coverage)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L50) `void CBasicAnimationBox::CreateAni( const char *keyvalue, DWORD AniType )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L64) `void CBasicAnimationBox::AddAni (const char* keyvalue)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L74) `void CBasicAnimationBox::SetBackImage( const char* keyvalue )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L158) `else`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L189) `}else{`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L207) `else`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicAnimationBox.cpp#L236) `}else{`
