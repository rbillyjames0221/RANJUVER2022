# RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp

Source: [RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp)

- Encoding: `cp949`; lines: 288
- Parsed function definitions: 24; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L1) `StdAfx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L2) `AcademyConftDisplay.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L3) `InnerInterface.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L9) **declaration** `const float CAcademyConftDisplay::fALPHA_FULL_TIME = 1.0f;`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L7) `#endif`

## Function list
- [L11–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L11-L25) `CAcademyConftDisplay::CAcademyConftDisplay () : m_pNumberLEFT( NULL ), m_pMarkLEFT( NULL ), m_pNumberRIGHT( NULL ), m_pMarkRIGHT( NULL ), m_pd3dDevice ( NULL ), m_NEWID ( BASE_CONTROL_ID ), m_fUpdateNumberTime ( 0.0f ), m_bUSE_UPDATE_ALPHA ( false ), m_nNumberLEFT ( 0 ), m_nNumberRIGHT ( 0 ), m_nMarkLEFT ( INIT_SCHOOL ), m_nMarkRIGHT ( INIT_SCHOOL )` → [`CAcademyConftDisplay`](../../../symbols/ba.md#sym-bae9152d30d2f811782911143e135d38a3029b08)
- [L27–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L27-L29) `CAcademyConftDisplay::~CAcademyConftDisplay ()` → [`~CAcademyConftDisplay`](../../../symbols/12.md#sym-12997fed7574f5500e8d84081a68edfffc61e49b)
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L31-L35) `HRESULT CAcademyConftDisplay::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L37–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L37-L56) `CUIControl* CAcademyConftDisplay::REGISTER_NUMBER ( const int& nNUMBER )` → [`REGISTER_NUMBER`](../../../symbols/09.md#sym-09a6b06590a84146889970422d0a999c6d289f48)
- [L58–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L58-L77) `CUIControl* CAcademyConftDisplay::REGISTER_MARK ( const int& nMARK )` → [`REGISTER_MARK`](../../../symbols/fb.md#sym-fb7ea9df8aabfa9df6c89ba0bd831fee57f1aa03)
- [L79–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L79-L92) `bool CAcademyConftDisplay::INIT_CONTROL ( P_CUICONTROL& pControl )` → [`INIT_CONTROL`](../../../symbols/e3.md#sym-e31e23aab851cd76906d414a7e43e052e102c412)
- [L94–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L94-L107) `bool CAcademyConftDisplay::SET_MARK_L ( const int& nMARK )` → [`SET_MARK_L`](../../../symbols/8d.md#sym-8d91d061498d74b9d27aee410bc8a54524a55227)
- [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L109-L122) `bool CAcademyConftDisplay::SET_MARK_R ( const int& nMARK )` → [`SET_MARK_R`](../../../symbols/0e.md#sym-0e92b01b22ae31f8c9e9b827d409bbbe4aead06c)
- [L124–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L124-L139) `bool CAcademyConftDisplay::SET_NUMBER_L ( const int& nNUMBER )` → [`SET_NUMBER_L`](../../../symbols/27.md#sym-275deb0a6890da24cbe5149b9032eed96abf20f9)
- [L141–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L141-L156) `bool CAcademyConftDisplay::SET_NUMBER_R ( const int& nNUMBER )` → [`SET_NUMBER_R`](../../../symbols/fd.md#sym-fddfd59d90573f4576bfef7a8ec21a0795afd108)
- [L158–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L158-L166) `void CAcademyConftDisplay::UPDATE_MARK_POS_L ()` → [`UPDATE_MARK_POS_L`](../../../symbols/61.md#sym-612e740fa7f33a84b6ac024c0bf6dc99f43b6f9c)
- [L168–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L168-L176) `void CAcademyConftDisplay::UPDATE_MARK_POS_R ()` → [`UPDATE_MARK_POS_R`](../../../symbols/04.md#sym-048cc1302fa51de66aa244d47a0f08a643da7d28)
- [L178–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L178-L186) `void CAcademyConftDisplay::UPDATE_NUMBER_POS_L ()` → [`UPDATE_NUMBER_POS_L`](../../../symbols/1a.md#sym-1a8751b9c2d87d5e11e2f3a0691f8730d250401c)
- [L188–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L188-L196) `void CAcademyConftDisplay::UPDATE_NUMBER_POS_R ()` → [`UPDATE_NUMBER_POS_R`](../../../symbols/5e.md#sym-5e514f6574de747123226d2917912e8d60e9c740)
- [L198–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L198-L222) `void CAcademyConftDisplay::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L224–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L224-L237) `void CAcademyConftDisplay::CreateSubControl ()` → [`CreateSubControl`](../../../symbols/47.md#sym-47e09c42ed3fd37f8c3b0688301a5947c34d8786)
- [L239–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L239-L245) `CUIControl* CAcademyConftDisplay::CreateControl ( char* szControl )` → [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25)
- [L247–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L247-L252) `UIGUID CAcademyConftDisplay::MAKE_NEWID ()` → [`MAKE_NEWID`](../../../symbols/aa.md#sym-aa280914d581b115b3bb190cd1de124a3805dbde)
- [L254–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L254-L260) `void CAcademyConftDisplay::UPDATED_NUMBER ()` → [`UPDATED_NUMBER`](../../../symbols/40.md#sym-402fac23907d9bdb4460bd7b2170dbad3fa0f679)
- [L262–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L262-L268) `void CAcademyConftDisplay::UPDATE_ALPHA ( const WORD wAlpha )` → [`UPDATE_ALPHA`](../../../symbols/46.md#sym-46655eb1386a5c78080f1dfdecdeead2360c5bd3)
- [L270–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L270-L273) `int CAcademyConftDisplay::GET_MARK_L ()` → [`GET_MARK_L`](../../../symbols/74.md#sym-74c99ae73622232579a0ae642f9b4a1204ab02d0)
- [L275–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L275-L278) `int CAcademyConftDisplay::GET_MARK_R ()` → [`GET_MARK_R`](../../../symbols/6e.md#sym-6ef31162841acfa8f02bded0aa19baa9c94cddd5)
- [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L280-L283) `int CAcademyConftDisplay::GET_NUMBER_L ()` → [`GET_NUMBER_L`](../../../symbols/e8.md#sym-e80f2306b7fe0be2897120f5820ff1cf8e028ba9)
- [L285–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L285-L288) `int CAcademyConftDisplay::GET_NUMBER_R ()` → [`GET_NUMBER_R`](../../../symbols/4e.md#sym-4e6cd25621846a5a6ada89d77b58b9903b430c4e)

### CAcademyConftDisplay::CAcademyConftDisplay — [L11–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L11-L25)

`CAcademyConftDisplay::CAcademyConftDisplay () : m_pNumberLEFT( NULL ), m_pMarkLEFT( NULL ), m_pNumberRIGHT( NULL ), m_pMarkRIGHT( NULL ), m_pd3dDevice ( NULL ), m_NEWID ( BASE_CONTROL_ID ), m_fUpdateNumberTime ( 0.0f ), m_bUSE_UPDATE_ALPHA ( false ), m_nNumberLEFT ( 0 ), m_nNumberRIGHT ( 0 ), m_nMarkLEFT ( INIT_SCHOOL ), m_nMarkRIGHT ( INIT_SCHOOL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CAcademyConftDisplay::~CAcademyConftDisplay — [L27–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L27-L29)

`CAcademyConftDisplay::~CAcademyConftDisplay ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CAcademyConftDisplay::InitDeviceObjects — [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L31-L35)

`HRESULT CAcademyConftDisplay::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L33) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L34) **call_expression** `CUIGroup::InitDeviceObjects ( pd3dDevice )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L34) **return_statement** `return CUIGroup::InitDeviceObjects ( pd3dDevice );`

### CAcademyConftDisplay::REGISTER_NUMBER — [L37–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L37-L56)

`CUIControl* CAcademyConftDisplay::REGISTER_NUMBER ( const int& nNUMBER )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L39) **binary_expression** `8 < nNUMBER`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L39) **binary_expression** `nNUMBER < 1`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L39) **binary_expression** `nNUMBER < 1 \|\| 8 < nNUMBER`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L39) **if_statement** `if ( nNUMBER < 1 \|\| 8 < nNUMBER )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L41) **binary_expression** `0 && "<string>"`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L41) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L42) **return_statement** `return NULL;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L45) **init_declarator** `strNUMBER = "<string>"`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L48) **call_expression** `strCombine.Format ( "<string>", strNUMBER, nNUMBER )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L50) **init_declarator** `* pControl = new CUIControl`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L50) **new_expression** `new CUIControl`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L51) **call_expression** `MAKE_NEWID ()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L51) **call_expression** `pControl->CreateSub ( this, strCombine.GetString (), UI_FLAG_DEFAULT, MAKE_NEWID () )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L51) **call_expression** `strCombine.GetString ()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L52) **call_expression** `pControl->InitDeviceObjects ( m_pd3dDevice )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L53) **call_expression** `pControl->RestoreDeviceObjects ( m_pd3dDevice )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L54) **call_expression** `RegisterControl ( pControl )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L55) **return_statement** `return pControl;`

### CAcademyConftDisplay::REGISTER_MARK — [L58–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L58-L77)

`CUIControl* CAcademyConftDisplay::REGISTER_MARK ( const int& nMARK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L60) **binary_expression** `2 < nMARK`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L60) **binary_expression** `nMARK < 0`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L60) **binary_expression** `nMARK < 0 \|\| 2 < nMARK`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L60) **if_statement** `if ( nMARK < 0 \|\| 2 < nMARK )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L62) **binary_expression** `0 && "<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L62) **call_expression** `GASSERT ( 0 && "<string>" )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L63) **return_statement** `return NULL;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L66) **init_declarator** `strMARK = "<string>"`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L69) **call_expression** `strCombine.Format ( "<string>", strMARK, nMARK )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L71) **init_declarator** `* pControl = new CUIControl`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L71) **new_expression** `new CUIControl`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L72) **call_expression** `MAKE_NEWID ()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L72) **call_expression** `pControl->CreateSub ( this, strCombine.GetString (), UI_FLAG_DEFAULT, MAKE_NEWID () )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L72) **call_expression** `strCombine.GetString ()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L73) **call_expression** `pControl->InitDeviceObjects ( m_pd3dDevice )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L74) **call_expression** `pControl->RestoreDeviceObjects ( m_pd3dDevice )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L75) **call_expression** `RegisterControl ( pControl )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L76) **return_statement** `return pControl;`

### CAcademyConftDisplay::INIT_CONTROL — [L79–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L79-L92)

`bool CAcademyConftDisplay::INIT_CONTROL ( P_CUICONTROL& pControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L81) **if_statement** `if ( !pControl )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L81) **return_statement** `return true;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L81) **unary_expression** `!pControl`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L83) **call_expression** `pControl->GetWndID ()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L83) **init_declarator** `& cID = pControl->GetWndID ()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L85) **init_declarator** `bResult = FALSE`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L86) **assignment_expression** `bResult = DeleteControl ( cID, 0 )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L86) **call_expression** `DeleteControl ( cID, 0 )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L87) **if_statement** `if ( !bResult )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L87) **return_statement** `return false;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L87) **unary_expression** `!bResult`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L89) **assignment_expression** `pControl = NULL`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L91) **return_statement** `return true;`

### CAcademyConftDisplay::SET_MARK_L — [L94–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L94-L107)

`bool CAcademyConftDisplay::SET_MARK_L ( const int& nMARK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L96) **binary_expression** `nMARK != m_nMarkLEFT`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L96) **if_statement** `if ( nMARK != m_nMarkLEFT )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L98) **assignment_expression** `m_nMarkLEFT = nMARK`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L99) **call_expression** `INIT_CONTROL ( m_pMarkLEFT )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L99) **if_statement** `if ( !INIT_CONTROL ( m_pMarkLEFT ) )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L99) **return_statement** `return false;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L99) **unary_expression** `!INIT_CONTROL ( m_pMarkLEFT )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L100) **call_expression** `REGISTER_MARK ( nMARK )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L100) **init_declarator** `* pMark = REGISTER_MARK ( nMARK )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L101) **if_statement** `if ( !pMark )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L101) **return_statement** `return false;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L101) **unary_expression** `!pMark`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L102) **assignment_expression** `m_pMarkLEFT = pMark`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L104) **call_expression** `UPDATE_MARK_POS_L ()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L106) **return_statement** `return true;`

### CAcademyConftDisplay::SET_MARK_R — [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L109-L122)

`bool CAcademyConftDisplay::SET_MARK_R ( const int& nMARK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L111) **binary_expression** `nMARK != m_nMarkRIGHT`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L111) **if_statement** `if ( nMARK != m_nMarkRIGHT )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L113) **assignment_expression** `m_nMarkRIGHT = nMARK`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L114) **call_expression** `INIT_CONTROL ( m_pMarkRIGHT )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L114) **if_statement** `if ( !INIT_CONTROL ( m_pMarkRIGHT ) )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L114) **return_statement** `return false;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L114) **unary_expression** `!INIT_CONTROL ( m_pMarkRIGHT )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L115) **call_expression** `REGISTER_MARK ( nMARK )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L115) **init_declarator** `* pMark = REGISTER_MARK ( nMARK )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L116) **if_statement** `if ( !pMark )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L116) **return_statement** `return false;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L116) **unary_expression** `!pMark`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L117) **assignment_expression** `m_pMarkRIGHT = pMark`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L119) **call_expression** `UPDATE_MARK_POS_R ()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L121) **return_statement** `return true;`

### CAcademyConftDisplay::SET_NUMBER_L — [L124–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L124-L139)

`bool CAcademyConftDisplay::SET_NUMBER_L ( const int& nNUMBER )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L126) **binary_expression** `8 < nNUMBER`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L126) **binary_expression** `nNUMBER < 0`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L126) **binary_expression** `nNUMBER < 0 \|\| 8 < nNUMBER`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L126) **if_statement** `if ( nNUMBER < 0 \|\| 8 < nNUMBER )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L126) **return_statement** `return false;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L128) **binary_expression** `nNUMBER != m_nNumberLEFT`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L128) **if_statement** `if ( nNUMBER != m_nNumberLEFT )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L130) **assignment_expression** `m_nNumberLEFT = nNUMBER`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L131) **call_expression** `INIT_CONTROL ( m_pNumberLEFT )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L131) **if_statement** `if ( !INIT_CONTROL ( m_pNumberLEFT ) )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L131) **return_statement** `return false;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L131) **unary_expression** `!INIT_CONTROL ( m_pNumberLEFT )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L132) **call_expression** `REGISTER_NUMBER ( nNUMBER )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L132) **init_declarator** `* pNumber = REGISTER_NUMBER ( nNUMBER )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L133) **if_statement** `if ( !pNumber )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L133) **return_statement** `return false;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L133) **unary_expression** `!pNumber`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L134) **assignment_expression** `m_pNumberLEFT = pNumber`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L136) **call_expression** `UPDATE_NUMBER_POS_L ()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L138) **return_statement** `return true;`

### CAcademyConftDisplay::SET_NUMBER_R — [L141–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L141-L156)

`bool CAcademyConftDisplay::SET_NUMBER_R ( const int& nNUMBER )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L143) **binary_expression** `8 < nNUMBER`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L143) **binary_expression** `nNUMBER < 0`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L143) **binary_expression** `nNUMBER < 0 \|\| 8 < nNUMBER`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L143) **if_statement** `if ( nNUMBER < 0 \|\| 8 < nNUMBER )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L143) **return_statement** `return false;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L145) **binary_expression** `nNUMBER != m_nNumberRIGHT`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L145) **if_statement** `if ( nNUMBER != m_nNumberRIGHT )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L147) **assignment_expression** `m_nNumberRIGHT = nNUMBER`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L148) **call_expression** `INIT_CONTROL ( m_pNumberRIGHT )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L148) **if_statement** `if ( !INIT_CONTROL ( m_pNumberRIGHT ) )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L148) **return_statement** `return false;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L148) **unary_expression** `!INIT_CONTROL ( m_pNumberRIGHT )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L149) **call_expression** `REGISTER_NUMBER ( nNUMBER )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L149) **init_declarator** `* pNumber = REGISTER_NUMBER ( nNUMBER )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L150) **if_statement** `if ( !pNumber )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L150) **return_statement** `return false;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L150) **unary_expression** `!pNumber`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L151) **assignment_expression** `m_pNumberRIGHT = pNumber`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L153) **call_expression** `UPDATE_NUMBER_POS_R ()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L155) **return_statement** `return true;`

### CAcademyConftDisplay::UPDATE_MARK_POS_L — [L158–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L158-L166)

`void CAcademyConftDisplay::UPDATE_MARK_POS_L ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L160) **if_statement** `if ( m_pMarkLEFT )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L162) **call_expression** `m_pMarkLEFTDummy->GetGlobalPos()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L162) **init_declarator** `& rcPos = m_pMarkLEFTDummy->GetGlobalPos()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L163) **init_declarator** `vPos ( rcPos.left, rcPos.top )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L164) **call_expression** `m_pMarkLEFT->SetGlobalPos ( vPos )`

### CAcademyConftDisplay::UPDATE_MARK_POS_R — [L168–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L168-L176)

`void CAcademyConftDisplay::UPDATE_MARK_POS_R ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L170) **if_statement** `if ( m_pMarkRIGHT )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L172) **call_expression** `m_pMarkRIGHTDummy->GetGlobalPos()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L172) **init_declarator** `& rcPos = m_pMarkRIGHTDummy->GetGlobalPos()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L173) **init_declarator** `vPos ( rcPos.left, rcPos.top )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L174) **call_expression** `m_pMarkRIGHT->SetGlobalPos ( vPos )`

### CAcademyConftDisplay::UPDATE_NUMBER_POS_L — [L178–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L178-L186)

`void CAcademyConftDisplay::UPDATE_NUMBER_POS_L ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L180) **if_statement** `if ( m_pNumberLEFT )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L182) **call_expression** `m_pNumberLEFTDummy->GetGlobalPos()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L182) **init_declarator** `& rcPos = m_pNumberLEFTDummy->GetGlobalPos()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L183) **init_declarator** `vPos ( rcPos.left, rcPos.top )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L184) **call_expression** `m_pNumberLEFT->SetGlobalPos ( vPos )`

### CAcademyConftDisplay::UPDATE_NUMBER_POS_R — [L188–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L188-L196)

`void CAcademyConftDisplay::UPDATE_NUMBER_POS_R ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L190) **if_statement** `if ( m_pNumberRIGHT )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L192) **call_expression** `m_pNumberRIGHTDummy->GetGlobalPos()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L192) **init_declarator** `& rcPos = m_pNumberRIGHTDummy->GetGlobalPos()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L193) **init_declarator** `vPos ( rcPos.left, rcPos.top )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L194) **call_expression** `m_pNumberRIGHT->SetGlobalPos ( vPos )`

### CAcademyConftDisplay::Update — [L198–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L198-L222)

`void CAcademyConftDisplay::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L200) **call_expression** `IsVisible ()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L200) **if_statement** `if ( !IsVisible () )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L200) **return_statement** `return ;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L200) **unary_expression** `!IsVisible ()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L202) **call_expression** `CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L204) **call_expression** `UPDATE_MARK_POS_L ()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L205) **call_expression** `UPDATE_MARK_POS_R ()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L206) **call_expression** `UPDATE_NUMBER_POS_L ()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L207) **call_expression** `UPDATE_NUMBER_POS_R ()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L209) **if_statement** `if ( m_bUSE_UPDATE_ALPHA )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L211) **assignment_expression** `m_fUpdateNumberTime -= fElapsedTime`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L213) **binary_expression** `m_fUpdateNumberTime/fALPHA_FULL_TIME`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L213) **init_declarator** `fPercent = (m_fUpdateNumberTime/fALPHA_FULL_TIME)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L214) **binary_expression** `fPercent < 0.4f`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L214) **if_statement** `if ( fPercent < 0.4f )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L216) **assignment_expression** `m_bUSE_UPDATE_ALPHA = false`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L217) **assignment_expression** `fPercent = 0.4f`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L219) **binary_expression** `UCHAR_MAX * fPercent`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L219) **call_expression** `ceil(UCHAR_MAX * fPercent)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L219) **cast_expression** `(WORD)ceil(UCHAR_MAX * fPercent)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L219) **init_declarator** `wALPHA = (WORD)ceil(UCHAR_MAX * fPercent)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L220) **call_expression** `UPDATE_ALPHA ( wALPHA )`

### CAcademyConftDisplay::CreateSubControl — [L224–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L224-L237)

`void CAcademyConftDisplay::CreateSubControl ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L226) **assignment_expression** `m_pNumberLEFTDummy = CreateControl ( "<string>" )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L226) **call_expression** `CreateControl ( "<string>" )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L227) **call_expression** `m_pNumberLEFTDummy->SetVisibleSingle ( FALSE )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L229) **assignment_expression** `m_pMarkLEFTDummy = CreateControl ( "<string>" )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L229) **call_expression** `CreateControl ( "<string>" )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L230) **call_expression** `m_pMarkLEFTDummy->SetVisibleSingle ( FALSE )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L232) **assignment_expression** `m_pNumberRIGHTDummy = CreateControl ( "<string>" )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L232) **call_expression** `CreateControl ( "<string>" )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L233) **call_expression** `m_pNumberRIGHTDummy->SetVisibleSingle ( FALSE )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L235) **assignment_expression** `m_pMarkRIGHTDummy = CreateControl ( "<string>" )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L235) **call_expression** `CreateControl ( "<string>" )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L236) **call_expression** `m_pMarkRIGHTDummy->SetVisibleSingle ( FALSE )`

### CAcademyConftDisplay::CreateControl — [L239–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L239-L245)

`CUIControl* CAcademyConftDisplay::CreateControl ( char* szControl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L241) **init_declarator** `* pControl = new CUIControl`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L241) **new_expression** `new CUIControl`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L242) **call_expression** `pControl->CreateSub ( this, szControl )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L243) **call_expression** `RegisterControl ( pControl )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L244) **return_statement** `return pControl;`

### CAcademyConftDisplay::MAKE_NEWID — [L247–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L247-L252)

`UIGUID CAcademyConftDisplay::MAKE_NEWID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L249) **update_expression** `m_NEWID++`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L250) **assignment_expression** `m_NEWID = BASE_CONTROL_ID`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L250) **binary_expression** `BASE_CONTROL_ID_END <= m_NEWID`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L250) **if_statement** `if ( BASE_CONTROL_ID_END <= m_NEWID )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L251) **return_statement** `return m_NEWID;`

### CAcademyConftDisplay::UPDATED_NUMBER — [L254–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L254-L260)

`void CAcademyConftDisplay::UPDATED_NUMBER ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L256) **call_expression** `UPDATE_ALPHA ( USHRT_MAX )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L258) **assignment_expression** `m_fUpdateNumberTime = fALPHA_FULL_TIME`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L259) **assignment_expression** `m_bUSE_UPDATE_ALPHA = true`

### CAcademyConftDisplay::UPDATE_ALPHA — [L262–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L262-L268)

`void CAcademyConftDisplay::UPDATE_ALPHA ( const WORD wAlpha )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L264) **call_expression** `m_pMarkLEFT->SetDiffuseAlpha ( wAlpha )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L264) **if_statement** `if ( m_pMarkLEFT )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L265) **call_expression** `m_pMarkRIGHT->SetDiffuseAlpha ( wAlpha )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L265) **if_statement** `if ( m_pMarkRIGHT )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L266) **call_expression** `m_pNumberLEFT->SetDiffuseAlpha ( wAlpha )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L266) **if_statement** `if ( m_pNumberLEFT )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L267) **call_expression** `m_pNumberRIGHT->SetDiffuseAlpha ( wAlpha )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L267) **if_statement** `if ( m_pNumberRIGHT )`

### CAcademyConftDisplay::GET_MARK_L — [L270–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L270-L273)

`int CAcademyConftDisplay::GET_MARK_L ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L272) **return_statement** `return m_nMarkLEFT;`

### CAcademyConftDisplay::GET_MARK_R — [L275–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L275-L278)

`int CAcademyConftDisplay::GET_MARK_R ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L277) **return_statement** `return m_nMarkRIGHT;`

### CAcademyConftDisplay::GET_NUMBER_L — [L280–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L280-L283)

`int CAcademyConftDisplay::GET_NUMBER_L ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L282) **return_statement** `return m_nNumberLEFT;`

### CAcademyConftDisplay::GET_NUMBER_R — [L285–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L285-L288)

`int CAcademyConftDisplay::GET_NUMBER_R ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L287) **return_statement** `return m_nNumberRIGHT;`

## Global, member initializer and inline expression evidence
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L9) **init_declarator** `CAcademyConftDisplay::fALPHA_FULL_TIME = 1.0f`

## Call-name cross-reference candidates
- [`CreateControl`](../../../symbols/61.md#sym-6191166fc370a8911e1cfc03b103687243aa4e25): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L226), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L229), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L232), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L235)
- [`CreateSub`](../../../symbols/ec.md#sym-ec24376aa744dd757e9f9538b3e46a832e890e2b): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L51), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L72), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L242)
- [`DeleteControl`](../../../symbols/1c.md#sym-1c07b4e51397e16b667fc857cf12450fbcad9f7c): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L86)
- [`Format`](../../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L48), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L69)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L41), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L62)
- [`GetGlobalPos`](../../../symbols/e6.md#sym-e69849f3bb7486854069bac6d85de2066fef2209): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L162), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L172), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L182), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L192)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L51), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L72)
- [`GetWndID`](../../../symbols/14.md#sym-149fbbecef691cd96ac569ba3cc48414784363d4): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L83)
- [`INIT_CONTROL`](../../../symbols/e3.md#sym-e31e23aab851cd76906d414a7e43e052e102c412): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L99), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L114), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L131), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L148)
- [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L34), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L52), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L73)
- [`IsVisible`](../../../symbols/bd.md#sym-bd72e7529f7c0c0d21132ca0b4ab87b2920e4236): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L200)
- [`MAKE_NEWID`](../../../symbols/aa.md#sym-aa280914d581b115b3bb190cd1de124a3805dbde): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L51), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L72)
- [`REGISTER_MARK`](../../../symbols/fb.md#sym-fb7ea9df8aabfa9df6c89ba0bd831fee57f1aa03): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L100), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L115)
- [`REGISTER_NUMBER`](../../../symbols/09.md#sym-09a6b06590a84146889970422d0a999c6d289f48): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L132), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L149)
- [`RegisterControl`](../../../symbols/45.md#sym-45b24828088a9cc079ecbea2b49f43733b7fe808): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L54), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L75), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L243)
- [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L53), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L74)
- [`SetDiffuseAlpha`](../../../symbols/a1.md#sym-a12309a5bbd64a7dad898d291da6d19b42bedad7): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L264), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L265), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L266), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L267)
- [`SetGlobalPos`](../../../symbols/e5.md#sym-e5de93b0d2cdba0758ec400b5c032b3562c1c421): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L164), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L174), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L184), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L194)
- [`SetVisibleSingle`](../../../symbols/6a.md#sym-6a89a4a926458422592c69b35cb4b8c61b29a61a): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L227), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L230), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L233), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L236)
- [`UPDATE_ALPHA`](../../../symbols/46.md#sym-46655eb1386a5c78080f1dfdecdeead2360c5bd3): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L220), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L256)
- [`UPDATE_MARK_POS_L`](../../../symbols/61.md#sym-612e740fa7f33a84b6ac024c0bf6dc99f43b6f9c): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L104), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L204)
- [`UPDATE_MARK_POS_R`](../../../symbols/04.md#sym-048cc1302fa51de66aa244d47a0f08a643da7d28): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L119), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L205)
- [`UPDATE_NUMBER_POS_L`](../../../symbols/1a.md#sym-1a8751b9c2d87d5e11e2f3a0691f8730d250401c): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L136), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L206)
- [`UPDATE_NUMBER_POS_R`](../../../symbols/5e.md#sym-5e514f6574de747123226d2917912e8d60e9c740): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L153), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L207)
- [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L202)
- [`ceil`](../../../symbols/61.md#sym-613af80c25dfbc9ef75ce605280571b9a518d632): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L219)

## Lexical fallback (review macro or parser coverage)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L37) `CUIControl* CAcademyConftDisplay::REGISTER_NUMBER ( const int& nNUMBER )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L58) `CUIControl* CAcademyConftDisplay::REGISTER_MARK ( const int& nMARK )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/AcademyConftDisplay.cpp#L239) `CUIControl* CAcademyConftDisplay::CreateControl ( char* szControl )`
