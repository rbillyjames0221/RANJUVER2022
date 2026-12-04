# RanSource/Lib_Client/DxGameStage.cpp — part 1

[Back to file index](DxGameStage.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L2) `./DxGameStage.h` — relative-exact: [RanSource/Lib_Client/DxGameStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L4) `./DxGlobalStage.h` — relative-exact: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L5) `./DxParamSet.h` — relative-exact: [RanSource/Lib_Client/DxParamSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L6) `./G-Logic/GLGaeaClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L8) `./G-Logic/GLQUEST.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L9) `./G-Logic/GLQUESTMAN.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLQuestMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestMan.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L10) `../Lib_ClientUI/Interface/UITextControl.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/UITextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/UITextControl.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L12) `../Lib_ClientUI/Interface/GameTextControl.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L13) `../Lib_ClientUI/Interface/InnerInterface.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L14) `../Lib_ClientUI/Interface/OuterInterface.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/OuterInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/OuterInterface.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L15) `../Lib_ClientUI/Interface/WaitServerDialogue.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/WaitServerDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitServerDialogue.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L16) `../Lib_ClientUI/Interface/ModalWindow.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/ModalWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/ModalWindow.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L17) `../Lib_Engine/Common/DXInputString.h` — relative-exact: [RanSource/Lib_Engine/Common/DXInputString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L19) `../Lib_Engine/DxCommon/DxInputDevice.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L21) `../Lib_Engine/DxCommon/DxWeatherMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxWeatherMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L22) `../Lib_Engine/DxCommon/DxEnvironment.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L23) `../Lib_Engine/DxCommon/DxGlowMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxGlowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L24) `../Lib_Engine/DxCommon/DxPostProcess.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxPostProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPostProcess.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L25) `../Lib_Engine/DxCommon/DxCubeMap.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxCubeMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCubeMap.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L26) `../Lib_Engine/DxCommon/DxSkyMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxSkyMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyMan.h)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L27) `../Lib_Engine/DxCommon/DxDynamicVB.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxDynamicVB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.h)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L28) `../Lib_Engine/DxCommon/DxSurfaceTex.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxSurfaceTex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSurfaceTex.h)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L29) `../Lib_Engine/DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L31) `../Lib_Engine/DxEffect/EffProj/DxEffProj.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L32) `../Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L33) `../Lib_Engine/DxEffect/Single/DxEffExtra.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L34) `../Lib_Engine/Meshs/DxSkinAniControl.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinAniControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L36) `../Lib_Engine/Utils/RANPARAM.h` — relative-exact: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L38) `../Lib_Client/G-Logic/GLPVPTyrannyClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyClient.h)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L41) `../Lib_Client/G-Logic/GLPVPSchoolWarsClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsClient.h)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L44) `../Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h)


## Types, fields, declarations, enumerators and macros
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L48-L49) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L47) `#ifdef _DEBUG`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L48) `#define new DEBUG_NEW`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L49) `#endif`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L232) `#if defined( TH_PARAM )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L234) `#endif`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L237) `#if defined( MYE_PARAM ) \|\| defined(MY_PARAM)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L239) `#endif`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L518) `#if defined(VN_PARAM)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L520) `#endif`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L540) `#if defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L542) `#endif`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L591) `#if defined(VN_PARAM)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L609) `#endif`


## Function list
- [L51–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L51-L96) `void DxCharJoinData::ResetData ()` → [`ResetData`](../../symbols/aa.md#sym-aa02a6dbeca24f6251b5a755fe8fc600b2882643)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L98-L101) `DxGameStage::DxGameStage(void) : m_bUseInterface(TRUE)` → [`DxGameStage`](../../symbols/1f.md#sym-1f0622f54fec1d80499abfc2c460752c5f5b5a04)
- [L103–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L103-L105) `DxGameStage::~DxGameStage(void)` → [`~DxGameStage`](../../symbols/d1.md#sym-d1db1da63b81e31a1928b384b7685e9de2be886d)
- [L107–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L107-L120) `HRESULT DxGameStage::ReSizeWindow ( WORD wWidth, WORD wHeight )` → [`ReSizeWindow`](../../symbols/45.md#sym-45021ecaad17c227617247dab11f5167ca0dabb6)
- [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L122-L125) `void DxGameStage::OnInitLogin ()` → [`OnInitLogin`](../../symbols/ed.md#sym-edce58ab6d143bf3339f622c8bddd43aef19274c)
- [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L127-L130) `void DxGameStage::SetSelectChar ( SCHARINFO_LOBBY *pCharInfo )` → [`SetSelectChar`](../../symbols/fc.md#sym-fc8bf9fca4a0a185d3f45b4d8d15d25f51b8720a)
- [L132–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L132-L135) `void DxGameStage::ResetCharJoinData ()` → [`ResetCharJoinData`](../../symbols/f1.md#sym-f10362e14c7a6d5622c81e78a49a0d8ab5ff7bcc)
- [L137–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L137-L147) `HRESULT DxGameStage::OneTimeSceneInit ( HWND hWnd, WORD wWidth, WORD wHeight, const char* szAppPath )` → [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L149–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L149-L261) `HRESULT DxGameStage::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L263–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L263-L288) `HRESULT DxGameStage::RestoreDeviceObjects ()` → [`RestoreDeviceObjects`](../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L290–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L290-L300) `HRESULT DxGameStage::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L302–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L302-L315) `HRESULT DxGameStage::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L317–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L317-L325) `HRESULT DxGameStage::FinalCleanup ()` → [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L327–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L327-L400) `HRESULT DxGameStage::FrameMove ( float m_fTime, float m_fElapsedTime )` → [`FrameMove`](../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L402–492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L402-L492) `HRESULT DxGameStage::Render ()` → [`Render`](../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L494–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L494-L940) `void DxGameStage::MsgProcess ( NET_MSG_GENERIC* nmg )` → [`MsgProcess`](../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8)


### DxCharJoinData::ResetData — [L51–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L51-L96)

`void DxCharJoinData::ResetData ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L53) **assignment_expression** `m_bCharJoin = false`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L54) **assignment_expression** `m_dwCharID = 0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L56) **assignment_expression** `m_dwClientID = 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L57) **assignment_expression** `m_dwGaeaID = 0`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L58) **assignment_expression** `m_sMapID = SNATIVEID(0,0)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L58) **call_expression** `SNATIVEID(0,0)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L59) **assignment_expression** `m_vPos = D3DXVECTOR3(0,0,0)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L59) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L61) **assignment_expression** `m_dwPutOnItems = 0`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L62) **assignment_expression** `m_dwNumInvenItem = 0`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L63) **assignment_expression** `m_dwNumVNInvenItem = 0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L64) **assignment_expression** `m_dwNumSkill = 0`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L65) **assignment_expression** `m_dwNumQuestProc = 0`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L66) **assignment_expression** `m_dwNumQuestEnd = 0`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L67) **assignment_expression** `m_dwChargeItem = 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L68) **assignment_expression** `m_dwClubMember = 0`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L69) **assignment_expression** `m_dwClubAlliance = 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L70) **assignment_expression** `m_dwClubBattle = 0`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L71) **assignment_expression** `m_dwItemCoolTime = 0`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L73) **assignment_expression** `m_dwReceiveInvenItem = 0`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L74) **assignment_expression** `m_dwReceiveVNInvenItem = 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L75) **assignment_expression** `m_dwReceiveSkill = 0`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L76) **assignment_expression** `m_dwReceiveQuestProc = 0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L77) **assignment_expression** `m_dwReceiveQuestEnd = 0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L78) **assignment_expression** `m_dwReceiveChargeItem = 0`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L79) **assignment_expression** `m_dwReceiveClubMember = 0`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L80) **assignment_expression** `m_dwReceiveClubAlliance = 0`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L81) **assignment_expression** `m_dwReceiveClubBattle = 0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L82) **assignment_expression** `m_bReceiveClubInfo = false`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L83) **assignment_expression** `m_dwReceiveItemCoolTime = 0`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L85) **call_expression** `m_cCLUB.RESET()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L86) **call_expression** `SCHARDATA2()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L86) **call_expression** `m_CharData2.Assign ( SCHARDATA2() )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L89) **assignment_expression** `m_bReceiveItemFood = false`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L92) **assignment_expression** `m_dwNumActivityProg = 0`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L93) **assignment_expression** `m_dwNumActivityDone = 0`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L94) **assignment_expression** `m_dwReceiveActivityProg = 0`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L95) **assignment_expression** `m_dwReceiveActivityDone = 0`


### DxGameStage::DxGameStage — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L98-L101)

`DxGameStage::DxGameStage(void) : m_bUseInterface(TRUE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxGameStage::~DxGameStage — [L103–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L103-L105)

`DxGameStage::~DxGameStage(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxGameStage::ReSizeWindow — [L107–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L107-L120)

`HRESULT DxGameStage::ReSizeWindow ( WORD wWidth, WORD wHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L111) **call_expression** `CInnerInterface::GetInstance()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L111) **call_expression** `CInnerInterface::GetInstance().SetResolution (MAKELONG(wHeight,wWidth))`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L111) **call_expression** `MAKELONG(wHeight,wWidth)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L116) **call_expression** `InvalidateDeviceObjects()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L117) **call_expression** `RestoreDeviceObjects()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L119) **return_statement** `return S_OK;`


### DxGameStage::OnInitLogin — [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L122-L125)

`void DxGameStage::OnInitLogin ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L124) **call_expression** `m_CharJoinData.ResetData ()`


### DxGameStage::SetSelectChar — [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L127-L130)

`void DxGameStage::SetSelectChar ( SCHARINFO_LOBBY *pCharInfo )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L129) **assignment_expression** `m_CharJoinData.m_dwCharID = pCharInfo->m_dwCharID`


### DxGameStage::ResetCharJoinData — [L132–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L132-L135)

`void DxGameStage::ResetCharJoinData ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L134) **call_expression** `m_CharJoinData.ResetData()`


### DxGameStage::OneTimeSceneInit — [L137–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L137-L147)

`HRESULT DxGameStage::OneTimeSceneInit ( HWND hWnd, WORD wWidth, WORD wHeight, const char* szAppPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L139) **call_expression** `GASSERT(hWnd)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L141) **call_expression** `StringCchCopy ( m_szAppPath, MAX_PATH, szAppPath )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L142) **assignment_expression** `m_hWnd = hWnd`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L144) **call_expression** `GLGaeaClient::GetInstance()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L144) **call_expression** `GLGaeaClient::GetInstance().OneTimeSceneInit ( m_szAppPath, hWnd )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L146) **return_statement** `return S_OK;`


### DxGameStage::InitDeviceObjects — [L149–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L149-L261)

`HRESULT DxGameStage::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L151) **call_expression** `GASSERT(pd3dDevice)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L153) **init_declarator** `hr=S_OK`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L154) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L156) **assignment_expression** `hr = m_pd3dDevice->GetDeviceCaps ( &m_d3dCaps )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L156) **call_expression** `m_pd3dDevice->GetDeviceCaps ( &m_d3dCaps )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L157) **call_expression** `FAILED(hr)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L157) **if_statement** `if ( FAILED(hr) )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L157) **return_statement** `return hr;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L159) **init_declarator** `wWidth = 800`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L160) **init_declarator** `wHeight = 600`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L164) **init_declarator** `pBackBuffer=NULL`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L165) **call_expression** `m_pd3dDevice->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L167) **if_statement** `if ( pBackBuffer )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L169) **call_expression** `pBackBuffer->GetDesc( &m_d3dsdBackBuffer )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L170) **call_expression** `pBackBuffer->Release()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L172) **assignment_expression** `wWidth = static_cast<WORD> ( m_d3dsdBackBuffer.Width )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L172) **call_expression** `static_cast<WORD> ( m_d3dsdBackBuffer.Width )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L173) **assignment_expression** `wHeight = static_cast<WORD> ( m_d3dsdBackBuffer.Height )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L173) **call_expression** `static_cast<WORD> ( m_d3dsdBackBuffer.Height )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L176) **call_expression** `RANPARAM::SETCHARID(m_CharJoinData.m_CharData2.m_szName)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L177) **call_expression** `RANPARAM::LOAD_PLAYERPROFILE ()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L178) **call_expression** `DXPARAMSET::LOADDATA()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L182) **call_expression** `CInnerInterface::GetInstance()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L182) **call_expression** `CInnerInterface::GetInstance().SetResolution(MAKELONG(wHeight,wWidth))`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L182) **call_expression** `MAKELONG(wHeight,wWidth)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L183) **call_expression** `CInnerInterface::GetInstance()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L183) **call_expression** `CInnerInterface::GetInstance().OneTimeSceneInit()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L189) **call_expression** `DxViewPort::GetInstance()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L189) **call_expression** `DxViewPort::GetInstance().SetGameCamera ()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L190) **call_expression** `D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L190) **init_declarator** `vFromPt = D3DXVECTOR3( 0.0f, 70.0f, -70.0f )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L191) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L191) **init_declarator** `vLookatPt = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L192) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L192) **init_declarator** `vUpVec = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L193) **call_expression** `DxViewPort::GetInstance()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L193) **call_expression** `DxViewPort::GetInstance().SetViewTrans ( vFromPt, vLookatPt, vUpVec )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L194) **call_expression** `DxViewPort::GetInstance()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L194) **call_expression** `DxViewPort::GetInstance().SetActiveMap ( &GLGaeaClient::GetInstance() )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L194) **call_expression** `GLGaeaClient::GetInstance()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L196) **assignment_expression** `hr = CInnerInterface::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L196) **call_expression** `CInnerInterface::GetInstance()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L196) **call_expression** `CInnerInterface::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L197) **binary_expression** `!FAILED(hr)&&"<string>"`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L197) **call_expression** `FAILED(hr)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L197) **call_expression** `GASSERT(!FAILED(hr)&&"<string>")`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L197) **unary_expression** `!FAILED(hr)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L198) **call_expression** `FAILED(hr)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L198) **if_statement** `if ( FAILED(hr) )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L198) **return_statement** `return hr;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L203) **assignment_expression** `hr = GLGaeaClient::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L203) **call_expression** `GLGaeaClient::GetInstance()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L203) **call_expression** `GLGaeaClient::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L204) **binary_expression** `!FAILED(hr)&&"<string>"`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L204) **call_expression** `FAILED(hr)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L204) **call_expression** `GASSERT(!FAILED(hr)&&"<string>")`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L204) **unary_expression** `!FAILED(hr)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L205) **call_expression** `FAILED(hr)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L205) **if_statement** `if ( FAILED(hr) )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L205) **return_statement** `return hr;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L209) **init_declarator** `sMapID = m_CharJoinData.m_sMapID`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L210) **assignment_expression** `hr = GLGaeaClient::GetInstance().SetActiveMap ( sMapID, m_CharJoinData.m_vPos )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L210) **call_expression** `GLGaeaClient::GetInstance()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L210) **call_expression** `GLGaeaClient::GetInstance().SetActiveMap ( sMapID, m_CharJoinData.m_vPos )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L211) **binary_expression** `!FAILED(hr)&&"<string>"`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L211) **call_expression** `FAILED(hr)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L211) **call_expression** `GASSERT(!FAILED(hr)&&"<string>")`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L211) **unary_expression** `!FAILED(hr)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L212) **call_expression** `FAILED(hr)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L212) **if_statement** `if ( FAILED(hr) )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L212) **return_statement** `return hr;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L216) **call_expression** `GLGaeaClient::GetInstance()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L216) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L216) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetNaviMesh()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L216) **init_declarator** `* pNavi = GLGaeaClient::GetInstance().GetActiveMap()->GetNaviMesh()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L217) **call_expression** `GLGaeaClient::GetInstance()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L217) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L217) **init_declarator** `* pCharacter = GLGaeaClient::GetInstance().GetCharacter()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L219) **call_expression** `pCharacter->Create ( pNavi, &m_CharJoinData.m_CharData2, &m_CharJoinData.m_vPos, m_CharJoinData.m_dwGaeaID, m_pd3dDevice )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L220) **assignment_expression** `pCharacter->m_sCLUB = m_CharJoinData.m_cCLUB`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L222) **binary_expression** `pCharacter->m_dwUserLvl >= USER_GM3`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L222) **if_statement** `if( pCharacter->m_dwUserLvl >= USER_GM3 )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L223) **call_expression** `RANPARAM::SETZOOMOUTVALUE(450.0f)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L225) **call_expression** `RANPARAM::SETZOOMOUTVALUE(200.0f)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L228) **call_expression** `DxViewPort::GetInstance()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L228) **call_expression** `DxViewPort::GetInstance().SetGameCamera()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L230) **call_expression** `CInnerInterface::GetInstance()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L230) **call_expression** `CInnerInterface::GetInstance().REFRESH_QUEST_WINDOW ()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L233) **call_expression** `CInnerInterface::GetInstance()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L233) **call_expression** `CInnerInterface::GetInstance().SetThaiCCafeClass( pCharacter->m_dwThaiCCafeClass )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L237) **binary_expression** `defined( MYE_PARAM ) \|\| defined(MY_PARAM)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L238) **call_expression** `CInnerInterface::GetInstance()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L238) **call_expression** `CInnerInterface::GetInstance().SetThaiCCafeClass( pCharacter->m_nMyCCafeClass )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L242) **call_expression** `GLGaeaClient::GetInstance()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L242) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L242) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->GetPosition()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L242) **init_declarator** `vCamera = GLGaeaClient::GetInstance().GetCharacter()->GetPosition()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L243) **assignment_expression** `vCamera.y += 10.0f`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L244) **call_expression** `DxViewPort::GetInstance()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L244) **call_expression** `DxViewPort::GetInstance().CameraJump ( vCamera )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L247) **call_expression** `GLGaeaClient::GetInstance()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L247) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L247) **init_declarator** `pLandClient = GLGaeaClient::GetInstance().GetActiveMap()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L248) **if_statement** `if ( pLandClient )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L250) **call_expression** `GLGaeaClient::GetInstance()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L250) **call_expression** `GLGaeaClient::GetInstance().GetMapName ( pLandClient->GetMapID() )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L250) **call_expression** `pLandClient->GetMapID()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L250) **init_declarator** `strText = GLGaeaClient::GetInstance().GetMapName ( pLandClient->GetMapID() )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L251) **call_expression** `CInnerInterface::GetInstance()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L251) **call_expression** `CInnerInterface::GetInstance().SetMiniMapInfo ( pLandClient->GetMapAxisInfo(), strText )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L251) **call_expression** `pLandClient->GetMapAxisInfo()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L254) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L254) **call_expression** `DxEffSinglePropGMan::GetInstance().LoadEffectGProp ( "<string>" )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L258) **call_expression** `DXInputString::GetInstance()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L258) **call_expression** `DXInputString::GetInstance().OffInput()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L260) **return_statement** `return S_OK;`


### DxGameStage::RestoreDeviceObjects — [L263–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L263-L288)

`HRESULT DxGameStage::RestoreDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L267) **call_expression** `m_pd3dDevice->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L269) **call_expression** `pBackBuffer->GetDesc( &m_d3dsdBackBuffer )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L270) **call_expression** `pBackBuffer->Release()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L274) **binary_expression** `D3DX_PI/4`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L274) **call_expression** `DxViewPort::GetInstance()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L274) **cast_expression** `(float)m_d3dsdBackBuffer.Width`
- [L274–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L274-L275) **call_expression** `DxViewPort::GetInstance().SetProjection ( D3DX_PI/4, (float)m_d3dsdBackBuffer.Width, (float)m_d3dsdBackBuffer.Height, 5.0f, 1100.0f )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L275) **cast_expression** `(float)m_d3dsdBackBuffer.Height`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L277) **assignment_expression** `hr = DxViewPort::GetInstance().SetViewPort ()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L277) **call_expression** `DxViewPort::GetInstance()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L277) **call_expression** `DxViewPort::GetInstance().SetViewPort ()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L278) **call_expression** `FAILED(hr)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L278) **if_statement** `if ( FAILED(hr) )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L278) **return_statement** `return hr;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L281) **assignment_expression** `hr = GLGaeaClient::GetInstance().RestoreDeviceObjects ()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L281) **call_expression** `GLGaeaClient::GetInstance()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L281) **call_expression** `GLGaeaClient::GetInstance().RestoreDeviceObjects ()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L282) **call_expression** `FAILED(hr)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L282) **if_statement** `if ( FAILED(hr) )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L282) **return_statement** `return hr;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L284) **assignment_expression** `hr = CInnerInterface::GetInstance().RestoreDeviceObjects(m_pd3dDevice)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L284) **call_expression** `CInnerInterface::GetInstance()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L284) **call_expression** `CInnerInterface::GetInstance().RestoreDeviceObjects(m_pd3dDevice)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L285) **call_expression** `FAILED(hr)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L285) **if_statement** `if ( FAILED(hr) )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L285) **return_statement** `return hr;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L287) **return_statement** `return S_OK;`


### DxGameStage::InvalidateDeviceObjects — [L290–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L290-L300)

`HRESULT DxGameStage::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L293) **assignment_expression** `hr = GLGaeaClient::GetInstance().InvalidateDeviceObjects ()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L293) **call_expression** `GLGaeaClient::GetInstance()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L293) **call_expression** `GLGaeaClient::GetInstance().InvalidateDeviceObjects ()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L294) **call_expression** `FAILED(hr)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L294) **if_statement** `if ( FAILED(hr) )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L294) **return_statement** `return hr;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L296) **assignment_expression** `hr = CInnerInterface::GetInstance().InvalidateDeviceObjects()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L296) **call_expression** `CInnerInterface::GetInstance()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L296) **call_expression** `CInnerInterface::GetInstance().InvalidateDeviceObjects()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L297) **call_expression** `FAILED(hr)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L297) **if_statement** `if ( FAILED(hr) )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L297) **return_statement** `return hr;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L299) **return_statement** `return S_OK;`


### DxGameStage::DeleteDeviceObjects — [L302–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L302-L315)

`HRESULT DxGameStage::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L305) **call_expression** `RANPARAM::SAVE_PLAYERPROFILE ()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L306) **call_expression** `RANPARAM::SAVE_GAMEOPTION ()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L308) **assignment_expression** `hr = GLGaeaClient::GetInstance().DeleteDeviceObjects ()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L308) **call_expression** `GLGaeaClient::GetInstance()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L308) **call_expression** `GLGaeaClient::GetInstance().DeleteDeviceObjects ()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L309) **call_expression** `FAILED(hr)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L309) **if_statement** `if ( FAILED(hr) )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L309) **return_statement** `return hr;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L311) **assignment_expression** `hr = CInnerInterface::GetInstance().DeleteDeviceObjects()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L311) **call_expression** `CInnerInterface::GetInstance()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L311) **call_expression** `CInnerInterface::GetInstance().DeleteDeviceObjects()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L312) **call_expression** `FAILED(hr)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L312) **if_statement** `if ( FAILED(hr) )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L312) **return_statement** `return hr;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L314) **return_statement** `return S_OK;`


### DxGameStage::FinalCleanup — [L317–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L317-L325)

`HRESULT DxGameStage::FinalCleanup ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L321) **assignment_expression** `hr = CInnerInterface::GetInstance().FinalCleanup()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L321) **call_expression** `CInnerInterface::GetInstance()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L321) **call_expression** `CInnerInterface::GetInstance().FinalCleanup()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L322) **call_expression** `FAILED(hr)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L322) **if_statement** `if ( FAILED(hr) )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L322) **return_statement** `return hr;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L324) **return_statement** `return S_OK;`


### DxGameStage::FrameMove — [L327–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L327-L400)

`HRESULT DxGameStage::FrameMove ( float m_fTime, float m_fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L354) **call_expression** `CheckControlfp()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L356) **binary_expression** `DxInputDevice::GetInstance().GetKeyState(DIK_F12)&DXKEY_DOWN`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L356) **call_expression** `DxInputDevice::GetInstance()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L356) **call_expression** `DxInputDevice::GetInstance().GetKeyState(DIK_F12)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L356) **if_statement** `if ( DxInputDevice::GetInstance().GetKeyState(DIK_F12)&DXKEY_DOWN )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L358) **assignment_expression** `m_bUseInterface = !m_bUseInterface`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L358) **unary_expression** `!m_bUseInterface`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L363) **call_expression** `PROFILE_BEGIN("<string>")`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L364) **if_statement** `if( m_bUseInterface )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L366) **call_expression** `CInnerInterface::GetInstance()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L366) **call_expression** `CInnerInterface::GetInstance().FrameMove(m_pd3dDevice, m_fTime, m_fElapsedTime)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L368) **call_expression** `PROFILE_END("<string>")`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L370) **assignment_expression** `hr = GLGaeaClient::GetInstance().FrameMove ( m_fTime, m_fElapsedTime )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L370) **call_expression** `GLGaeaClient::GetInstance()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L370) **call_expression** `GLGaeaClient::GetInstance().FrameMove ( m_fTime, m_fElapsedTime )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L371) **call_expression** `FAILED(hr)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L371) **if_statement** `if ( FAILED(hr) )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L371) **return_statement** `return hr;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L374) **call_expression** `PROFILE_BEGIN("<string>")`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L375) **call_expression** `GLPVPTyrannyClient::GetInstance()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L375) **call_expression** `GLPVPTyrannyClient::GetInstance().FrameMove( m_fTime, m_fElapsedTime )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L376) **call_expression** `PROFILE_END("<string>")`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L379) **call_expression** `PROFILE_BEGIN("<string>")`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L380) **call_expression** `GLPVPSchoolWarsClient::GetInstance()`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L380) **call_expression** `GLPVPSchoolWarsClient::GetInstance().FrameMove( m_fTime, m_fElapsedTime )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L381) **call_expression** `PROFILE_END("<string>")`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L384) **call_expression** `PROFILE_BEGIN("<string>")`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L385) **call_expression** `GLPVPCaptureTheFlagClient::GetInstance()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L385) **call_expression** `GLPVPCaptureTheFlagClient::GetInstance().FrameMove( m_fTime, m_fElapsedTime )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L386) **call_expression** `PROFILE_END("<string>")`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L390) **call_expression** `GLGaeaClient::GetInstance()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L390) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L390) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()->GetPosition()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L390) **init_declarator** `vCamera = GLGaeaClient::GetInstance().GetCharacter()->GetPosition()`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L391) **assignment_expression** `vCamera.y += 10.0f`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L392) **call_expression** `DxViewPort::GetInstance()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L392) **call_expression** `DxViewPort::GetInstance().CameraJump ( vCamera )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L395) **call_expression** `DxEffProjMan::GetInstance()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L395) **call_expression** `DxEffProjMan::GetInstance().FrameMove( m_fElapsedTime )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L399) **return_statement** `return S_OK;`


### DxGameStage::Render — [L402–492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L402-L492)

`HRESULT DxGameStage::Render ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L405) **call_expression** `DxViewPort::GetInstance()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L405) **call_expression** `DxViewPort::GetInstance().GetClipVolume ()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L405) **init_declarator** `&CV = DxViewPort::GetInstance().GetClipVolume ()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L409) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L410) **call_expression** `DxWeatherMan::GetInstance()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L410) **call_expression** `DxWeatherMan::GetInstance()->Render_Prev ( m_pd3dDevice )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L411) **call_expression** `PROFILE_END2("<string>")`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L413) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L414) **call_expression** `DxEnvironment::GetInstance()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L414) **call_expression** `DxEnvironment::GetInstance().Render ( m_pd3dDevice, NULL, GLGaeaClient::GetInstance().GetActiveMap()->GetLandMan() )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L414) **call_expression** `GLGaeaClient::GetInstance()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L414) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L414) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap()->GetLandMan()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L415) **call_expression** `PROFILE_END2("<string>")`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L419) **binary_expression** `m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L419) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, TRUE )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L419) **if_statement** `if ( m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L422) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L423) **assignment_expression** `hr = GLGaeaClient::GetInstance().Render ( CV )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L423) **call_expression** `GLGaeaClient::GetInstance()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L423) **call_expression** `GLGaeaClient::GetInstance().Render ( CV )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L424) **call_expression** `PROFILE_END2("<string>")`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L425) **call_expression** `FAILED(hr)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L425) **if_statement** `if ( FAILED(hr) )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L425) **return_statement** `return hr;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L428) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L429) **call_expression** `GLGaeaClient::GetInstance()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L429) **call_expression** `GLGaeaClient::GetInstance().RenderEff ( CV )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L430) **call_expression** `PROFILE_END2("<string>")`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L433) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L434) **call_expression** `DxEffGroupPlayer::GetInstance()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L434) **call_expression** `DxEffGroupPlayer::GetInstance().Render ( m_pd3dDevice )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L435) **call_expression** `PROFILE_END2("<string>")`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L437) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L438) **call_expression** `DxEffExtra::GetInstance()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L438) **call_expression** `DxEffExtra::GetInstance().Render ( m_pd3dDevice )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L439) **call_expression** `PROFILE_END2("<string>")`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L442) **call_expression** `OPTMManager::GetInstance()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L442) **call_expression** `OPTMManager::GetInstance().Render( m_pd3dDevice )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L444) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L445) **call_expression** `GLGaeaClient::GetInstance()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L445) **call_expression** `GLGaeaClient::GetInstance().RenderPickAlpha()`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L446) **call_expression** `PROFILE_END2("<string>")`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L448) **binary_expression** `m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L448) **call_expression** `m_pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, FALSE )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L448) **if_statement** `if ( m_d3dCaps.RasterCaps & D3DPRASTERCAPS_FOGVERTEX )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L452) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L453) **call_expression** `DxWeatherMan::GetInstance()`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L453) **call_expression** `DxWeatherMan::GetInstance()->Render ( m_pd3dDevice )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L454) **call_expression** `PROFILE_END2("<string>")`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L458) **call_expression** `DxCubeMap::GetInstance()`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L458) **call_expression** `DxCubeMap::GetInstance().Render ( m_pd3dDevice )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L464) **call_expression** `DxGlowMan::GetInstance()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L464) **call_expression** `DxGlowMan::GetInstance().RenderTex ( m_pd3dDevice )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L465) **call_expression** `DxGlowMan::GetInstance()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L465) **call_expression** `DxGlowMan::GetInstance().Render ( m_pd3dDevice )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L466) **call_expression** `DxGlowMan::GetInstance()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L466) **call_expression** `DxGlowMan::GetInstance().RenderBURN( m_pd3dDevice )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L470) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L471) **call_expression** `DxEnvironment::GetInstance()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L471) **call_expression** `DxEnvironment::GetInstance().UserToRefraction ( m_pd3dDevice )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L472) **call_expression** `PROFILE_END2("<string>")`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L474) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L475) **call_expression** `DxEffectMan::GetInstance()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L475) **call_expression** `DxEffectMan::GetInstance().GetBumpTexture()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L475) **call_expression** `DxEnvironment::GetInstance()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L475) **call_expression** `DxEnvironment::GetInstance().RenderWave ( m_pd3dDevice, DxEffectMan::GetInstance().GetBumpTexture() )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L476) **call_expression** `PROFILE_END2("<string>")`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L479) **call_expression** `DxPostProcess::GetInstance()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L479) **call_expression** `DxPostProcess::GetInstance().Render( m_pd3dDevice )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L482) **call_expression** `DxEffProjMan::GetInstance()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L482) **call_expression** `DxEffProjMan::GetInstance().Render( m_pd3dDevice )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L484) **call_expression** `PROFILE_BEGIN2("<string>")`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L485) **if_statement** `if( m_bUseInterface )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L487) **call_expression** `CInnerInterface::GetInstance()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L487) **call_expression** `CInnerInterface::GetInstance().Render ( m_pd3dDevice )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L489) **call_expression** `PROFILE_END2("<string>")`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L491) **return_statement** `return S_OK;`


### DxGameStage::MsgProcess — [L494–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L494-L940)

`void DxGameStage::MsgProcess ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L496) **switch_statement** `switch ( nmg->nType )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L498) **case_statement** `case NET_MSG_LOBBY_CHAR_JOIN`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L500) **cast_expression** `(GLMSG::SNETLOBBY_CHARJOIN *) nmg`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L500) **init_declarator** `*pCharJoin = (GLMSG::SNETLOBBY_CHARJOIN *) nmg`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L501) **binary_expression** `m_CharJoinData.m_dwCharID != pCharJoin->Data.m_dwCharID`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L501) **if_statement** `if ( m_CharJoinData.m_dwCharID != pCharJoin->Data.m_dwCharID )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L501) **return_statement** `return;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L503) **assignment_expression** `m_CharJoinData.m_bCharJoin = true`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L504) **assignment_expression** `m_CharJoinData.m_dwClientID = pCharJoin->dwClientID`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L505) **assignment_expression** `m_CharJoinData.m_dwGaeaID = pCharJoin->dwGaeaID`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L506) **assignment_expression** `m_CharJoinData.m_sMapID = pCharJoin->sMapID`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L507) **assignment_expression** `m_CharJoinData.m_vPos = pCharJoin->vPos`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L509) **assignment_expression** `m_CharJoinData.m_CharData2.GETCHARDATA() = pCharJoin->Data`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L509) **call_expression** `m_CharJoinData.m_CharData2.GETCHARDATA()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L511) **binary_expression** `USR_ID_LENGTH+1`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L511) **call_expression** `StringCchCopy ( m_CharJoinData.m_CharData2.m_szUID , USR_ID_LENGTH+1, pCharJoin->szUserID )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L513) **assignment_expression** `m_CharJoinData.m_CharData2.m_wSKILLQUICK_ACT = pCharJoin->wSKILLQUICK_ACT`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L514) **binary_expression** `sizeof(SNATIVEID)*EMSKILLQUICK_SIZE`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L514) **call_expression** `memcpy ( m_CharJoinData.m_CharData2.m_sSKILLQUICK, pCharJoin->sSKILLQUICK, sizeof(SNATIVEID)*EMSKILLQUICK_SIZE )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L514) **sizeof_expression** `sizeof(SNATIVEID)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L515) **binary_expression** `sizeof(SACTION_SLOT)*EMACTIONQUICK_SIZE`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L515) **call_expression** `memcpy ( m_CharJoinData.m_CharData2.m_sACTIONQUICK, pCharJoin->sACTIONQUICK, sizeof(SACTION_SLOT)*EMACTIONQUICK_SIZE )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L515) **sizeof_expression** `sizeof(SACTION_SLOT)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L517) **assignment_expression** `m_CharJoinData.m_dwNumInvenItem = pCharJoin->dwNumInvenItems`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L519) **assignment_expression** `m_CharJoinData.m_dwNumVNInvenItem = pCharJoin->dwNumVNInvenItems`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L522) **assignment_expression** `m_CharJoinData.m_dwNumSkill = pCharJoin->dwNumSkill`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L523) **assignment_expression** `m_CharJoinData.m_dwNumQuestProc = pCharJoin->dwNumQuestProc`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L524) **assignment_expression** `m_CharJoinData.m_dwNumQuestEnd = pCharJoin->dwNumQuestEnd`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L525) **assignment_expression** `m_CharJoinData.m_dwChargeItem = pCharJoin->dwChargeItem`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L526) **assignment_expression** `m_CharJoinData.m_dwItemCoolTime = pCharJoin->dwItemCoolTime`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L529) **assignment_expression** `m_CharJoinData.m_dwNumActivityProg = pCharJoin->dwNumActivityProg`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L530) **assignment_expression** `m_CharJoinData.m_dwNumActivityDone = pCharJoin->dwNumActivityDone`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L533) **assignment_expression** `m_CharJoinData.m_CharData2.m_sStartMapID = pCharJoin->sStartMapID`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L534) **assignment_expression** `m_CharJoinData.m_CharData2.m_dwStartGate = pCharJoin->dwStartGate`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L535) **assignment_expression** `m_CharJoinData.m_CharData2.m_sLastCallMapID = pCharJoin->sLastCallMapID`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L536) **assignment_expression** `m_CharJoinData.m_CharData2.m_vLastCallPos = pCharJoin->vLastCallPos`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L537) **assignment_expression** `m_CharJoinData.m_CharData2.m_dwThaiCCafeClass = pCharJoin->dwThaiCCafeClass`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L538) **assignment_expression** `m_CharJoinData.m_CharData2.m_nMyCCafeClass = pCharJoin->nMyCCafeClass`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L540) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L540) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L540) **binary_expression** `defined(_RELEASED) \|\| defined(TW_PARAM) \|\| defined(TH_PARAM) \|\| defined(HK_PARAM)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L541) **assignment_expression** `m_CharJoinData.m_CharData2.m_bTracingUser = pCharJoin->bTracingChar`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L544) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L546) **call_expression** `m_CharJoinData.CheckReceive()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L546) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L548) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L548) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L549) **call_expression** `COuterInterface::GetInstance()`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L549) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L552) **assignment_expression** `DxSkinAniControl::m_bBIGHEAD = pCharJoin->bBIGHEAD`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L554) **break_statement** `break;`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L556) **case_statement** `case NET_MSG_LOBBY_CHAR_PUTON`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L558) **cast_expression** `(GLMSG::SNETLOBBY_CHARPUTON *) nmg`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L558) **init_declarator** `*pCharJoin = (GLMSG::SNETLOBBY_CHARPUTON *) nmg`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L560) **assignment_expression** `m_CharJoinData.m_dwPutOnItems = SLOT_TSIZE`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L561) **binary_expression** `sizeof(SITEMCUSTOM)*SLOT_TSIZE`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L561) **call_expression** `memcpy ( m_CharJoinData.m_CharData2.m_PutOnItems, pCharJoin->PutOnItems, sizeof(SITEMCUSTOM)*SLOT_TSIZE )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L561) **sizeof_expression** `sizeof(SITEMCUSTOM)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L563) **break_statement** `break;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L564) **case_statement** `case NET_MSG_LOBBY_CHAR_PUTON_EX`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L566) **cast_expression** `(GLMSG::SNETLOBBY_CHARPUTON_EX *) nmg`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L566) **init_declarator** `*pCharJoin = (GLMSG::SNETLOBBY_CHARPUTON_EX *) nmg`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L568) **update_expression** `m_CharJoinData.m_dwPutOnItems++`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L569) **assignment_expression** `m_CharJoinData.m_CharData2.m_PutOnItems[pCharJoin->nSlot] = pCharJoin->PutOnItem`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L571) **break_statement** `break;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L573) **case_statement** `case NET_MSG_LOBBY_CHAR_ITEM`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L575) **cast_expression** `(GLMSG::SNETLOBBY_INVENITEM *) nmg`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L575) **init_declarator** `*pNetInvenItem = (GLMSG::SNETLOBBY_INVENITEM *) nmg`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L576) **init_declarator** `&InvenItem = pNetInvenItem->Data`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L578) **update_expression** `++m_CharJoinData.m_dwReceiveInvenItem`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L579) **init_declarator** `&cInventory = m_CharJoinData.m_CharData2.m_cInventory`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L580) **call_expression** `cInventory.InsertItem ( InvenItem.sItemCustom, InvenItem.wPosX, InvenItem.wPosY, true )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L580) **init_declarator** `bOk = cInventory.InsertItem ( InvenItem.sItemCustom, InvenItem.wPosX, InvenItem.wPosY, true )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L582) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L583) **call_expression** `m_CharJoinData.CheckReceive()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L583) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L585) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L585) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L586) **call_expression** `COuterInterface::GetInstance()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L586) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L589) **break_statement** `break;`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L592) **case_statement** `case NET_MSG_LOBBY_CHAR_VIETNAM_ITEM`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L594) **cast_expression** `(GLMSG::SNETLOBBY_VIETNAM_INVENITEM *) nmg`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L594) **init_declarator** `*pNetInvenItem = (GLMSG::SNETLOBBY_VIETNAM_INVENITEM *) nmg`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L595) **init_declarator** `&InvenItem = pNetInvenItem->Data`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L597) **update_expression** `++m_CharJoinData.m_dwReceiveVNInvenItem`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L598) **init_declarator** `&cInventory = m_CharJoinData.m_CharData2.m_cVietnamInventory`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L599) **call_expression** `cInventory.InsertItem ( InvenItem.sItemCustom, InvenItem.wPosX, InvenItem.wPosY, true )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L599) **init_declarator** `bOk = cInventory.InsertItem ( InvenItem.sItemCustom, InvenItem.wPosX, InvenItem.wPosY, true )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L601) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L602) **call_expression** `m_CharJoinData.CheckReceive()`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L602) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L604) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L604) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L605) **call_expression** `COuterInterface::GetInstance()`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L605) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L608) **break_statement** `break;`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L611) **case_statement** `case NET_MSG_LOBBY_CHAR_SKILL`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L613) **cast_expression** `(GLMSG::SNETLOBBY_CHARSKILL *) nmg`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L613) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_CHARSKILL *) nmg`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L615) **assignment_expression** `m_CharJoinData.m_dwReceiveSkill += pNetMsg->wNum`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L616) **binary_expression** `i<pNetMsg->wNum`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L616) **for_statement** `for ( WORD i=0; i<pNetMsg->wNum; ++i )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L616) **init_declarator** `i=0`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L616) **update_expression** `++i`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L618) **call_expression** `m_CharJoinData.m_CharData2.m_ExpSkills.insert ( std::make_pair ( pNetMsg->sSKILL[i].sNativeID.dwID, pNetMsg->sSKILL[i] ) )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L618) **call_expression** `std::make_pair ( pNetMsg->sSKILL[i].sNativeID.dwID, pNetMsg->sSKILL[i] )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L621) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L622) **call_expression** `m_CharJoinData.CheckReceive()`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L622) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L624) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L624) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L625) **call_expression** `COuterInterface::GetInstance()`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L625) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L628) **break_statement** `break;`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L630) **case_statement** `case NET_MSG_LOBBY_QUEST_END`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L632) **cast_expression** `(GLMSG::SNETLOBBY_QUEST_END *) nmg`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L632) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_QUEST_END *) nmg`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L637) **call_expression** `sByteStream.WriteBuffer ( pNetMsg->arraySTREAM, pNetMsg->dwLengthStream )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L642) **call_expression** `sQUEST_PROG_END.GET_BYBUFFER ( sByteStream )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L647) **call_expression** `m_CharJoinData.m_CharData2.m_cQuestPlay.GetQuestEnd()`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L647) **init_declarator** `& mapQUEST = m_CharJoinData.m_CharData2.m_cQuestPlay.GetQuestEnd()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L648) **call_expression** `m_CharJoinData.m_CharData2.m_cQuestPlay.InsertEnd ( sQUEST_PROG_END )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L648) **if_statement** `if ( m_CharJoinData.m_CharData2.m_cQuestPlay.InsertEnd ( sQUEST_PROG_END ) )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L651) **update_expression** `++m_CharJoinData.m_dwReceiveQuestEnd`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L654) **call_expression** `m_CharJoinData.CheckReceive()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L654) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L656) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L656) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L657) **call_expression** `COuterInterface::GetInstance()`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L657) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L660) **break_statement** `break;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L662) **case_statement** `case NET_MSG_LOBBY_QUEST_PROG`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L664) **cast_expression** `(GLMSG::SNETLOBBY_QUEST_PROG *) nmg`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L664) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_QUEST_PROG *) nmg`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L667) **call_expression** `sByteStream.WriteBuffer ( pNetMsg->arraySTREAM, pNetMsg->dwLengthStream )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L672) **call_expression** `sQUEST_PROG_NEW.GET_BYBUFFER ( sByteStream )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L677) **call_expression** `m_CharJoinData.m_CharData2.m_cQuestPlay.GetQuestProc()`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L677) **init_declarator** `& mapQUEST = m_CharJoinData.m_CharData2.m_cQuestPlay.GetQuestProc()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L678) **call_expression** `m_CharJoinData.m_CharData2.m_cQuestPlay.InsertProc ( sQUEST_PROG_NEW )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L678) **if_statement** `if ( m_CharJoinData.m_CharData2.m_cQuestPlay.InsertProc ( sQUEST_PROG_NEW ) )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L680) **update_expression** `++m_CharJoinData.m_dwReceiveQuestProc`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L683) **call_expression** `m_CharJoinData.CheckReceive()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L683) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L685) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L685) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L686) **call_expression** `COuterInterface::GetInstance()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L686) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L689) **break_statement** `break;`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L691) **case_statement** `case NET_MSG_LOBBY_CHARGE_ITEM`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L693) **cast_expression** `(GLMSG::SNETLOBBY_CHARGE_ITEM *) nmg`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L693) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_CHARGE_ITEM *) nmg`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L695) **update_expression** `++m_CharJoinData.m_dwReceiveChargeItem`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L696) **call_expression** `m_CharJoinData.m_CharData2.ADDSHOPPURCHASE ( pNetMsg->szPurKey, pNetMsg->nidITEM )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L698) **call_expression** `m_CharJoinData.CheckReceive()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L698) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L700) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L700) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L701) **call_expression** `COuterInterface::GetInstance()`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L701) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L704) **break_statement** `break;`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L706) **case_statement** `case NET_MSG_LOBBY_ITEM_COOLTIME`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L708) **cast_expression** `(GLMSG::SNETLOBBY_ITEM_COOLTIME *) nmg`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L708) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_ITEM_COOLTIME *) nmg`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L710) **assignment_expression** `m_CharJoinData.m_dwReceiveItemCoolTime += pNetMsg->dwNum`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L711) **binary_expression** `i<pNetMsg->dwNum`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L711) **for_statement** `for ( WORD i=0; i<pNetMsg->dwNum; ++i )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L711) **init_declarator** `i=0`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L711) **update_expression** `++i`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L713) **init_declarator** `& sCoolTime = pNetMsg->sItemCoolTime[i]`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L714) **binary_expression** `pNetMsg->emCoolType == EMCOOL_ITEMID`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L714) **if_statement** `if ( pNetMsg->emCoolType == EMCOOL_ITEMID )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L716) **assignment_expression** `m_CharJoinData.m_CharData2.m_mapCoolTimeID[sCoolTime.dwCoolID] = sCoolTime`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L718) **binary_expression** `pNetMsg->emCoolType == EMCOOL_ITEMTYPE`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L718) **if_statement** `if ( pNetMsg->emCoolType == EMCOOL_ITEMTYPE )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L720) **assignment_expression** `m_CharJoinData.m_CharData2.m_mapCoolTimeType[sCoolTime.dwCoolID] = sCoolTime`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L724) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L725) **call_expression** `m_CharJoinData.CheckReceive()`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L725) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L727) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L727) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L728) **call_expression** `COuterInterface::GetInstance()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L728) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L731) **break_statement** `break;`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L733) **case_statement** `case NET_MSG_LOBBY_CLUB_INFO`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L735) **cast_expression** `(GLMSG::SNETLOBBY_CLUB_INFO *) nmg`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L735) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_CLUB_INFO *) nmg`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L736) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwID = pNetMsg->dwClubID`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L737) **call_expression** `StringCchCopy ( m_CharJoinData.m_cCLUB.m_szName, CHAR_SZNAME, pNetMsg->szClubName )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L739) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwMasterID = pNetMsg->dwMasterID`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L740) **call_expression** `StringCchCopy ( m_CharJoinData.m_cCLUB.m_szMasterName, CHAR_SZNAME, pNetMsg->szMasterName )`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L741) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwCDCertifior = pNetMsg->dwCDCertifior`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L743) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwRank = pNetMsg->dwRank`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L744) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwMarkVER = pNetMsg->dwMarkVER`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L746) **assignment_expression** `m_CharJoinData.m_cCLUB.m_tOrganize = pNetMsg->tOrganize`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L747) **assignment_expression** `m_CharJoinData.m_cCLUB.m_tDissolution = pNetMsg->tDissolution`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L749) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L749) **call_expression** `StringCchCopy ( m_CharJoinData.m_cCLUB.m_szNotice, EMCLUB_NOTICE_LEN+1, pNetMsg->szNotice )`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L751) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwBattleWin = pNetMsg->dwBattleWin`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L752) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwBattleLose = pNetMsg->dwBattleLose`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L753) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwBattleDraw = pNetMsg->dwBattleDraw`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L755) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwAllianceBattleWin = pNetMsg->dwAllianceBattleWin`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L756) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwAllianceBattleLose = pNetMsg->dwAllianceBattleLose`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L757) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwAllianceBattleDraw = pNetMsg->dwAllianceBattleDraw`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L760) **assignment_expression** `m_CharJoinData.m_bReceiveClubInfo = true`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L761) **assignment_expression** `m_CharJoinData.m_dwClubMember = pNetMsg->dwMEMBER_NUM`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L762) **assignment_expression** `m_CharJoinData.m_dwClubAlliance = pNetMsg->dwALLIANCE_NUM`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L763) **assignment_expression** `m_CharJoinData.m_dwClubBattle = pNetMsg->dwBATTLE_NUM`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L765) **assignment_expression** `m_CharJoinData.m_cCLUB.m_dwAlliance = pNetMsg->dwAlliance`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L767) **call_expression** `m_CharJoinData.CheckReceive()`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L767) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L769) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L769) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L770) **call_expression** `COuterInterface::GetInstance()`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L770) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L773) **break_statement** `break;`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L775) **case_statement** `case NET_MSG_LOBBY_CLUB_MEMBER`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L777) **cast_expression** `(GLMSG::SNETLOBBY_CLUB_MEMBER *) nmg`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L777) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_CLUB_MEMBER *) nmg`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L779) **assignment_expression** `m_CharJoinData.m_dwReceiveClubMember += pNetMsg->dwMemberNum`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L780) **binary_expression** `i<pNetMsg->dwMemberNum`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L780) **for_statement** `for ( DWORD i=0; i<pNetMsg->dwMemberNum; ++i )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L780) **init_declarator** `i=0`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L780) **update_expression** `++i`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L782) **call_expression** `m_CharJoinData.m_cCLUB.AddMember ( pNetMsg->sMEMBER[i].dwID, pNetMsg->sMEMBER[i].szMember, pNetMsg->sMEMBER[i].dwFlag )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L785) **call_expression** `m_CharJoinData.CheckReceive()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L785) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L787) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L787) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L788) **call_expression** `COuterInterface::GetInstance()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L788) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L791) **break_statement** `break;`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L793) **case_statement** `case NET_MSG_LOBBY_CLUB_ALLIANCE`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L795) **cast_expression** `(GLMSG::SNETLOBY_CLUB_ANCE_2CLT *) nmg`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L795) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBY_CLUB_ANCE_2CLT *) nmg`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L797) **assignment_expression** `m_CharJoinData.m_dwReceiveClubAlliance += pNetMsg->dwAllianceNum`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L798) **binary_expression** `i<pNetMsg->dwAllianceNum`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L798) **for_statement** `for ( DWORD i=0; i<pNetMsg->dwAllianceNum; ++i )`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L798) **init_declarator** `i=0`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L798) **update_expression** `++i`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L800) **call_expression** `m_CharJoinData.m_cCLUB.AddAlliance ( pNetMsg->sALLIANCE[i].m_dwID, pNetMsg->sALLIANCE[i].m_szName )`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L803) **call_expression** `m_CharJoinData.CheckReceive()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L803) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L805) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L805) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L806) **call_expression** `COuterInterface::GetInstance()`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L806) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L809) **break_statement** `break;`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L811) **case_statement** `case NET_MSG_LOBBY_CLUB_BATTLE`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L813) **cast_expression** `(GLMSG::SNETLOBBY_CLUB_BATTLE *) nmg`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L813) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_CLUB_BATTLE *) nmg`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L815) **assignment_expression** `m_CharJoinData.m_dwReceiveClubBattle += pNetMsg->dwBattleNum`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L818) **binary_expression** `i<pNetMsg->dwBattleNum`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L818) **for_statement** `for ( DWORD i=0; i<pNetMsg->dwBattleNum; ++i )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L818) **init_declarator** `i=0`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L818) **update_expression** `++i`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L820) **assignment_expression** `sBattle = pNetMsg->sBATTLE[i]`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L821) **call_expression** `m_CharJoinData.m_cCLUB.ADDBATTLECLUB ( sBattle )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L824) **call_expression** `m_CharJoinData.CheckReceive()`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L824) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L826) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L826) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L827) **call_expression** `COuterInterface::GetInstance()`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L827) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L830) **break_statement** `break;`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L833) **case_statement** `case NET_MSG_LOBBY_CHAR_ITEMFOOD`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L835) **cast_expression** `(GLMSG::SNETLOBBY_ITEMFOOD *) nmg`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L835) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_ITEMFOOD *) nmg`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L837) **binary_expression** `i<FITEMFACT_SIZE`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L837) **for_statement** `for( int i=0; i<FITEMFACT_SIZE; ++i )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L837) **init_declarator** `i=0`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L837) **update_expression** `++i`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L839) **assignment_expression** `m_CharJoinData.m_CharData2.m_sFITEMFACT[i] = pNetMsg->sFITEMFACT[i]`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L842) **assignment_expression** `m_CharJoinData.m_bReceiveItemFood = true`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L844) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L845) **call_expression** `m_CharJoinData.CheckReceive()`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L845) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L847) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L847) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L848) **call_expression** `COuterInterface::GetInstance()`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L848) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L850) **break_statement** `break;`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L853) **case_statement** `case NET_MSG_LOBBY_CHAR_ACTIVITY_PROG`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L855) **cast_expression** `(GLMSG::SNETLOBBY_ACTIVITY_PROG *) nmg`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L855) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_ACTIVITY_PROG *) nmg`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L857) **assignment_expression** `m_CharJoinData.m_dwReceiveActivityProg += pNetMsg->dwNum`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L858) **binary_expression** `i<pNetMsg->dwNum`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L858) **for_statement** `for ( DWORD i=0; i<pNetMsg->dwNum; ++i )`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L858) **init_declarator** `i=0`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L858) **update_expression** `++i`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L860) **call_expression** `m_CharJoinData.m_CharData2.m_mapActivityProg.insert ( std::make_pair ( pNetMsg->sActivity[i].dwActivityID, pNetMsg->sActivity[i] ) )`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L860) **call_expression** `std::make_pair ( pNetMsg->sActivity[i].dwActivityID, pNetMsg->sActivity[i] )`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L863) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L864) **call_expression** `m_CharJoinData.CheckReceive()`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L864) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L866) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L866) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L867) **call_expression** `COuterInterface::GetInstance()`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L867) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L869) **break_statement** `break;`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L872) **case_statement** `case NET_MSG_LOBBY_CHAR_ACTIVITY_DONE`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L874) **cast_expression** `(GLMSG::SNETLOBBY_ACTIVITY_DONE *) nmg`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L874) **init_declarator** `*pNetMsg = (GLMSG::SNETLOBBY_ACTIVITY_DONE *) nmg`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L876) **assignment_expression** `m_CharJoinData.m_dwReceiveActivityDone += pNetMsg->dwNum`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L877) **binary_expression** `i<pNetMsg->dwNum`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L877) **for_statement** `for ( DWORD i=0; i<pNetMsg->dwNum; ++i )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L877) **init_declarator** `i=0`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L877) **update_expression** `++i`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L879) **call_expression** `m_CharJoinData.m_CharData2.m_mapActivityDone.insert ( std::make_pair ( pNetMsg->sActivity[i].dwActivityID, pNetMsg->sActivity[i] ) )`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L879) **call_expression** `std::make_pair ( pNetMsg->sActivity[i].dwActivityID, pNetMsg->sActivity[i] )`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L882) **call_expression** `CDebugSet::ToListView ( "<string>" )`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L883) **call_expression** `m_CharJoinData.CheckReceive()`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L883) **if_statement** `if ( m_CharJoinData.CheckReceive() )`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L885) **init_declarator** `nmg = { sizeof(NET_MSG_GENERIC), NET_MSG_LOBBY_GAME_COMPLETE }`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L885) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L886) **call_expression** `COuterInterface::GetInstance()`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L886) **call_expression** `COuterInterface::GetInstance().MsgProcess ( &nmg )`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L888) **break_statement** `break;`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L891) **case_statement** `case NET_MSG_CHAT_FB`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L892) **case_statement** `case NET_MSG_CHAT_CTRL_FB`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L893) **case_statement** `case NET_MSG_SERVER_GENERALCHAT`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L894) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_BEGIN`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L895) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_BEGIN_REFUSE`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L896) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_ARMISTICE`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L897) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_ARMISTICE_RESULT`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L898) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_DRAW`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L899) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_SUBMISSION`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L900) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_OVER_WIN`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L901) **case_statement** `case NET_MSG_ALLIANCE_BATTLE_RESULT`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L902) **case_statement** `case NET_MSG_CLUB_BATTLE_BEGIN`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L903) **case_statement** `case NET_MSG_CLUB_BATTLE_BEGIN_REFUSE`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L904) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_ARMISTICE`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L905) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_ARMISTICE_RESULT`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L906) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_DRAW`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L907) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_SUBMISSION`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L908) **case_statement** `case NET_MSG_CLUB_BATTLE_OVER_WIN`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L909) **case_statement** `case NET_MSG_CLUB_BATTLE_RESULT`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L910) **case_statement** `case NET_MSG_CLUB_DEATHMATCH_END_RANKING`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L911) **case_statement** `case NET_MSG_EMCONFRONT_END_CDRAWN`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L912) **case_statement** `case NET_MSG_EMCONFRONT_END_CWIN`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L913) **case_statement** `case NET_MSG_EMCONFRONT_END_PDRAWN`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L914) **case_statement** `case NET_MSG_EMCONFRONT_END_PWIN`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L915) **case_statement** `case NET_MSG_EMCONFRONT_START_PARTY`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L916) **case_statement** `case NET_MSG_EMCROWACT_KNOCK`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L917) **case_statement** `case NET_MSG_EMCROWACT_REPULSE`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L918) **case_statement** `case NET_MSG_EMGUIDCLUB_CERTIFIED`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L919) **case_statement** `case NET_MSG_BRIGHT_EVENT_MSG`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L920) **case_statement** `case NET_MSG_CHAT_PRIVATE_FAIL`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L921) **case_statement** `case NET_MSG_CHAT_BLOCK`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L922) **case_statement** `case NET_MSG_APEX_ANSWER`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L923) **case_statement** `case NET_MSG_GCTRL_REQ_TAKE_FB`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L924) **case_statement** `case NET_MSG_GCTRL_DROP_OUT_FORCED`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L925) **case_statement** `case NET_MSG_GCTRL_PARTY_LURE_TAR`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L926) **case_statement** `case NET_MSG_GCTRL_TRADE_TAR`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L927) **case_statement** `case NET_MSG_GCTRL_CONFRONT_TAR`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L928) **case_statement** `case NET_MSG_EVENT_LOTTERY_FB`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L929) **case_statement** `case NET_MSG_GCTRL_PASSENGER_TAR`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L930) **binary_expression** `DxGlobalStage::GetInstance().GetActiveStage() == DxGlobalStage::GetInstance().GetGameStage()`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L930) **call_expression** `DxGlobalStage::GetInstance()`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L930) **call_expression** `DxGlobalStage::GetInstance().GetActiveStage()`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L930) **call_expression** `DxGlobalStage::GetInstance().GetGameStage()`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L930) **if_statement** `if ( DxGlobalStage::GetInstance().GetActiveStage() == DxGlobalStage::GetInstance().GetGameStage() )`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L932) **call_expression** `CInnerInterface::GetInstance()`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L932) **call_expression** `CInnerInterface::GetInstance().MsgProcess ( nmg )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L934) **break_statement** `break;`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L936) **case_statement** `default`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L937) **call_expression** `CDebugSet::ToListView ( "<string>", nmg->nType )`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L938) **break_statement** `break;`


## Call-name cross-reference candidates
- [`ADDBATTLECLUB`](../../symbols/ce.md#sym-cebf7220a5b8c1e7a5510319d215bdcb6a9fc291): [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L821)
- [`ADDSHOPPURCHASE`](../../symbols/14.md#sym-147ee81483f8056438eda0618d5c058383ef56e9): [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L696)
- [`AddAlliance`](../../symbols/8f.md#sym-8fa155397fee6a5e7d91192bd7e90e7b5fa6d513): [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L800)
- [`AddMember`](../../symbols/e6.md#sym-e6773d0408cf404eb9e7d5798b4cf472faf6a9da): [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L782)
- [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L86)
- [`CameraJump`](../../symbols/f8.md#sym-f803d67a3cb302d5cf306c5c305ba14eb7d44e4c): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L244), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L392)
- [`CheckControlfp`](../../symbols/59.md#sym-599ca372abf6ee40f9a3c46277d6dd7d4f787775): [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L354)
- [`CheckReceive`](../../symbols/71.md#sym-71a2b68708eb2461f2b471f2def9e60cc1bbe6de): [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L546), [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L583), [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L602), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L622), [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L654), [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L683), [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L698), [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L725), [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L767), [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L785), [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L803), [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L824), [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L845), [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L864), [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L883)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L219)
- [`D3DXVECTOR3`](../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L59), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L190), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L191), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L192)
- [`DeleteDeviceObjects`](../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L308), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGameStage.cpp#L311)
