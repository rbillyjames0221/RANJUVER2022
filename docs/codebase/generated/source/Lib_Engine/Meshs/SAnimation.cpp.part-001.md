# RanSource/Lib_Engine/Meshs/SAnimation.cpp — part 1

[Back to file index](SAnimation.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L2) `SAnimation.h` — relative-exact: [RanSource/Lib_Engine/Meshs/SAnimation.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L3) `algorithm` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L5) `../Common/stlfunctions.h` — relative-casefold: [RanSource/Lib_Engine/Common/StlFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StlFunctions.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L6) `../Common/StringUtils.h` — relative-exact: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L7) `../DxCommon/DxMethods.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L8) `../DxEffect/EffAni/DxEffAni.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L10) `DxBoneCollector.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxBoneCollector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxBoneCollector.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L11) `DxSkinAniMan.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinAniMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L12) `DxSkinDefine.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinDefine.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L13) `DxAniBoneScale.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxAniBoneScale.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h)


## Types, fields, declarations, enumerators and macros
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L17-L18) **preproc_def** `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L20) **declaration** `const TCHAR SAnimContainer::szFILETYPE[] = _T("<string>");`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L22-L23) **preproc_def** `#define DIV_1_65535 0.000015259021896f`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L23-L24) **preproc_def** `#define DIV_1_32768 0.000030517578125f`


## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L16) `#ifdef _DEBUG`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L17) `#define new DEBUG_NEW`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L18) `#endif`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L22) `#define DIV_1_65535 0.000015259021896f`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L23) `#define DIV_1_32768 0.000030517578125f`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L503) `#define USE_SQUAD`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L504) `#ifdef USE_SQUAD`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L520) `#else`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L522) `#endif`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1243) `#ifdef USE_ANI_QUATERNION`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1265) `#endif`


## Function list
- [L25–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L25-L48) `void CompressionQuaternion( QUATCOMP& sOut, D3DXQUATERNION& vQuat )` → [`CompressionQuaternion`](../../../symbols/67.md#sym-67f1150dafc433c8c7eaff23877c2ddb8c9bfa87)
- [L50–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L50-L66) `void DecompressionQuaternion( D3DXQUATERNION& vOut, const QUATCOMP& sSrc )` → [`DecompressionQuaternion`](../../../symbols/70.md#sym-708a7b6dd4a48761e97e8f9bb962daae7a1b7f55)
- [L69–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L69-L100) `SMatrixKey* Lower_bound ( SMatrixKey* pFirst, DWORD dwCount, DWORD dwTime )` → [`Lower_bound`](../../../symbols/81.md#sym-81082e785efabe0e12e1c967e378e9c1a57c23d5)
- [L102–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L102-L118) `SQuatPosKey* Lower_bound3312( SQuatPosKey* pFirst, DWORD dwCount, DWORD dwTime )` → [`Lower_bound3312`](../../../symbols/e1.md#sym-e15d7df6128d2830b97aa4d0ff3b092a71e052c9)
- [L120–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L120-L169) `const SMatrixKey* SAnimation::GetMapThisKey ( float fGlobalTime ) const` → [`GetMapThisKey`](../../../symbols/78.md#sym-7869e4c9751868e253ff2edaffaf5f089b758bd6)
- [L173–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L173-L272) `UINT SAnimation::GetThisKey ( float fGlobalTime ) const` → [`GetThisKey`](../../../symbols/4d.md#sym-4dae033f24bdc98320451ca292bbc70330480309)
- [L274–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L274-L278) `void SAnimation::SetMatrix ( UINT iKey )` → [`SetMatrix`](../../../symbols/45.md#sym-450fa0ffcf76613dd4fdadc390c6a1a9e51cedfa)
- [L283–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L283-L292) `BOOL ISDIFFERENT ( D3DXMATRIX *pmatA, D3DXMATRIX *pmatB )` → [`ISDIFFERENT`](../../../symbols/17.md#sym-17bc8510c38c86952968e3a480114b4a7affd870)
- [L295–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L295-L355) `void SAnimation::SetMix ( float fGlobalTime )` → [`SetMix`](../../../symbols/e7.md#sym-e78dc2ec85b2148233f99e131582ad3bbba415f7)
- [L357–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L357-L393) `void SetPosQuat( SQuatPosKey* pQuatPosKeys, DWORD cMatrixKeys, DxBoneTrans* pBoneToAnimate, float fGlobalTime, float fWeight, BOOL bFirst )` → [`SetPosQuat`](../../../symbols/17.md#sym-175870f9fddb7f3b699de83ddbbdf5699b11c723)
- [L395–587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L395-L587) `void SAnimation::SetTime ( float fGlobalTime, float fWeight, BOOL bFirst )` → [`SetTime`](../../../symbols/c8.md#sym-c861da715e5e6132e3ae93ce87a9926d6f068980)
- [L590–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L590-L597) `SAnimContainer::SAnimContainer() : m_dwRefCount(0), m_pSkeleton(NULL), m_bLOAD(false), m_bVALID(false)` → [`SAnimContainer`](../../../symbols/87.md#sym-87e03a189ee38c441226d67da0b2d65dfe32e533)
- [L599–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L599-L606) `SAnimContainer::~SAnimContainer()` → [`~SAnimContainer`](../../../symbols/da.md#sym-da5ac2cb159c4ecdffeb15866f878391e6eacfb4)
- [L610–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L610-L733) `HRESULT SAnimContainer::CreateAnimationData ( SANIMCONINFO &sAnimInfo, LPDIRECT3DDEVICEQ pd3dDevice, bool bREPRESH /*=false*/ )` → [`CreateAnimationData`](../../../symbols/4d.md#sym-4dc653c02477c0835f2bd66e92ffb678f09dc7f0)
- [L738–1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L738-L1091) `HRESULT SAnimContainer::LoadAnimation ( LPDIRECTXFILEDATA pxofobjCur )` → [`LoadAnimation`](../../../symbols/96.md#sym-961efa364a947ed6a22343ee808879aded011ef0)
- [L1095–1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1095-L1134) `HRESULT SAnimContainer::LoadAnimationSet ( LPDIRECTXFILEDATA pxofobjCur )` → [`LoadAnimationSet`](../../../symbols/8f.md#sym-8f1cd335a044998fea49cea6248ef5bc35aee8be)
- [L1136–1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1136-L1149) `BOOL SAnimContainer::IsValidateANI()` → [`IsValidateANI`](../../../symbols/73.md#sym-73732482c286afd8cc5a29955423c339b32a5679)
- [L1151–1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1151-L1206) `bool SAnimContainer::UpdateTime ( float fCurTime, float fWeight, BOOL bFirst, EMBODY emBody )` → [`UpdateTime`](../../../symbols/5a.md#sym-5acaa342acc54ba4c11cb912e5a91e6f6f20f40c)
- [L1208–1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1208-L1234) `bool SAnimContainer::UpdateMix ( float fCurMixTime )` → [`UpdateMix`](../../../symbols/66.md#sym-66483325d5b54c535851eabc1c15ed06edf29b9d)
- [L1236–1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1236-L1239) `void SAnimContainer::UpdateBoneScale( float fWeight, BOOL bFirst, float fTime )` → [`UpdateBoneScale`](../../../symbols/57.md#sym-570c9fa822aa52a83bd8918cc8708948a4e50c28)
- [L1241–1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1241-L1266) `void SAnimation::ConvertMatToQuat()` → [`ConvertMatToQuat`](../../../symbols/32.md#sym-3241e70cfefba217265d366ceff3b67a37479ba1)
- [L1268–1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1268-L1277) `HRESULT SAnimContainer::SetInfo ( SANIMCONINFO &sAnimInfo, LPDIRECT3DDEVICEQ pd3dDevice )` → [`SetInfo`](../../../symbols/f7.md#sym-f71af485c01d0a85dcc1bb2221e98f7f921e6ea0)
- [L1279–1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1279-L1292) `void SAnimContainer::SetAnimFromList ( SANILIST &listANI, SANILIST &listANIUPBODY )` → [`SetAnimFromList`](../../../symbols/33.md#sym-33662bfdbf1a55cff37591c906ede3e3142a95eb)


### CompressionQuaternion — [L25–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L25-L48)

`void CompressionQuaternion( QUATCOMP& sOut, D3DXQUATERNION& vQuat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L27) **binary_expression** `vQuat.w < 0.f`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L27) **if_statement** `if( vQuat.w < 0.f )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L29) **assignment_expression** `vQuat.x = -vQuat.x`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L29) **unary_expression** `-vQuat.x`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L30) **assignment_expression** `vQuat.y = -vQuat.y`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L30) **unary_expression** `-vQuat.y`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L31) **assignment_expression** `vQuat.z = -vQuat.z`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L31) **unary_expression** `-vQuat.z`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L32) **assignment_expression** `vQuat.w = -vQuat.w`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L32) **unary_expression** `-vQuat.w`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L35) **assignment_expression** `vQuat.x += 1.f`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L36) **assignment_expression** `vQuat.y += 1.f`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L37) **assignment_expression** `vQuat.z += 1.f`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L39) **assignment_expression** `vQuat.x *= 0.5f`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L40) **assignment_expression** `vQuat.y *= 0.5f`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L41) **assignment_expression** `vQuat.z *= 0.5f`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L43) **assignment_expression** `sOut.dwFirst = (DWORD)(vQuat.x * 0xffff) << 16`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L43) **binary_expression** `(DWORD)(vQuat.x * 0xffff) << 16`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L43) **binary_expression** `vQuat.x * 0xffff`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L43) **call_expression** `(DWORD)(vQuat.x * 0xffff)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L44) **assignment_expression** `sOut.dwFirst += (DWORD)(vQuat.y * 0xffff)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L44) **binary_expression** `vQuat.y * 0xffff`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L44) **call_expression** `(DWORD)(vQuat.y * 0xffff)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L46) **assignment_expression** `sOut.dwSecond = (DWORD)(vQuat.z * 0xffff) << 16`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L46) **binary_expression** `(DWORD)(vQuat.z * 0xffff) << 16`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L46) **binary_expression** `vQuat.z * 0xffff`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L46) **call_expression** `(DWORD)(vQuat.z * 0xffff)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L47) **assignment_expression** `sOut.dwSecond += (DWORD)(vQuat.w * 0xffff)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L47) **binary_expression** `vQuat.w * 0xffff`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L47) **call_expression** `(DWORD)(vQuat.w * 0xffff)`


### DecompressionQuaternion — [L50–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L50-L66)

`void DecompressionQuaternion( D3DXQUATERNION& vOut, const QUATCOMP& sSrc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L52) **binary_expression** `sSrc.dwFirst >> 16`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L52) **init_declarator** `nTemp = sSrc.dwFirst >> 16`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L53) **assignment_expression** `nTemp -= 32767`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L54) **assignment_expression** `vOut.x = (float)nTemp * DIV_1_32768`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L54) **binary_expression** `(float)nTemp * DIV_1_32768`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L54) **cast_expression** `(float)nTemp`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L56) **assignment_expression** `nTemp = sSrc.dwFirst & 0xffff`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L56) **binary_expression** `sSrc.dwFirst & 0xffff`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L57) **assignment_expression** `nTemp -= 32767`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L58) **assignment_expression** `vOut.y = (float)nTemp * DIV_1_32768`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L58) **binary_expression** `(float)nTemp * DIV_1_32768`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L58) **cast_expression** `(float)nTemp`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L60) **assignment_expression** `nTemp = sSrc.dwSecond >> 16`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L60) **binary_expression** `sSrc.dwSecond >> 16`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L61) **assignment_expression** `nTemp -= 32767`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L62) **assignment_expression** `vOut.z = (float)nTemp * DIV_1_32768`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L62) **binary_expression** `(float)nTemp * DIV_1_32768`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L62) **cast_expression** `(float)nTemp`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L64) **assignment_expression** `nTemp = sSrc.dwSecond & 0xffff`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L64) **binary_expression** `sSrc.dwSecond & 0xffff`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L65) **assignment_expression** `vOut.w = (float)nTemp * DIV_1_65535`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L65) **binary_expression** `(float)nTemp * DIV_1_65535`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L65) **cast_expression** `(float)nTemp`


### Lower_bound — [L69–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L69-L100)

`SMatrixKey* Lower_bound ( SMatrixKey* pFirst, DWORD dwCount, DWORD dwTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L71) **binary_expression** `0 < dwCount`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L71) **for_statement** `for (; 0 < dwCount; )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L74) **binary_expression** `dwCount / 2`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L74) **init_declarator** `dwCount2 = dwCount / 2`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L75) **init_declarator** `*pMiddle = pFirst`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L76) **assignment_expression** `pMiddle += dwCount2`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L78) **binary_expression** `pMiddle->dwTime < dwTime`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L78) **if_statement** `if ( pMiddle->dwTime < dwTime )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L79) **assignment_expression** `dwCount -= dwCount2 + 1`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L79) **assignment_expression** `pFirst = ++pMiddle`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L79) **binary_expression** `dwCount2 + 1`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L79) **update_expression** `++pMiddle`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L81) **assignment_expression** `dwCount = dwCount2`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L99) **return_statement** `return (pFirst);`


### Lower_bound3312 — [L102–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L102-L118)

`SQuatPosKey* Lower_bound3312( SQuatPosKey* pFirst, DWORD dwCount, DWORD dwTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L104) **binary_expression** `0 < dwCount`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L104) **for_statement** `for (; 0 < dwCount; )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L107) **binary_expression** `dwCount / 2`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L107) **init_declarator** `dwCount2 = dwCount / 2`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L108) **init_declarator** `*pMiddle = pFirst`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L109) **assignment_expression** `pMiddle += dwCount2`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L111) **binary_expression** `pMiddle->m_dwTime < dwTime`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L111) **if_statement** `if ( pMiddle->m_dwTime < dwTime )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L112) **assignment_expression** `dwCount -= dwCount2 + 1`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L112) **assignment_expression** `pFirst = ++pMiddle`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L112) **binary_expression** `dwCount2 + 1`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L112) **update_expression** `++pMiddle`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L114) **assignment_expression** `dwCount = dwCount2`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L117) **return_statement** `return (pFirst);`


### SAnimation::GetMapThisKey — [L120–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L120-L169)

`const SMatrixKey* SAnimation::GetMapThisKey ( float fGlobalTime ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L168) **return_statement** `return NULL;`


### SAnimation::GetThisKey — [L173–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L173-L272)

`UINT SAnimation::GetThisKey ( float fGlobalTime ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L194) **if_statement** `if ( m_pMatrixKeys )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L199) **binary_expression** `m_cMatrixKeys-1`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L199) **call_expression** `fmod ( fGlobalTime, static_cast<float>(m_pMatrixKeys[m_cMatrixKeys-1].dwTime) )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L199) **call_expression** `static_cast<float>(m_pMatrixKeys[m_cMatrixKeys-1].dwTime)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L199) **cast_expression** `(float)fmod ( fGlobalTime, static_cast<float>(m_pMatrixKeys[m_cMatrixKeys-1].dwTime) )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L199) **init_declarator** `fTime = (float)fmod ( fGlobalTime, static_cast<float>(m_pMatrixKeys[m_cMatrixKeys-1].dwTime) )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L201) **call_expression** `Lower_bound ( m_pMatrixKeys, m_cMatrixKeys, (DWORD)fTime )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L201) **cast_expression** `(DWORD)fTime`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L201) **init_declarator** `* pFOUND = Lower_bound ( m_pMatrixKeys, m_cMatrixKeys, (DWORD)fTime )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L202) **assignment_expression** `pFOUND = m_pMatrixKeys + (m_cMatrixKeys-1)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L202) **binary_expression** `m_cMatrixKeys-1`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L202) **binary_expression** `m_pMatrixKeys + (m_cMatrixKeys-1)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L202) **if_statement** `if ( !pFOUND )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L202) **unary_expression** `!pFOUND`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L204) **binary_expression** `pFOUND-m_pMatrixKeys`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L204) **return_statement** `return (pFOUND-m_pMatrixKeys);`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L207) **return_statement** `return 0;`


### SAnimation::SetMatrix — [L274–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L274-L278)

`void SAnimation::SetMatrix ( UINT iKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L277) **call_expression** `memcpy( pBoneToAnimate->matRot, m_pMatrixKeys[iKey].mat, 64 )`


### ISDIFFERENT — [L283–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L283-L292)

`BOOL ISDIFFERENT ( D3DXMATRIX *pmatA, D3DXMATRIX *pmatB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L285) **binary_expression** `i<4`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L285) **for_statement** `for ( int i=0; i<4; ++i )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L285) **init_declarator** `i=0`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L285) **update_expression** `++i`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L286) **binary_expression** `j<4`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L286) **for_statement** `for ( int j=0; j<4; ++j )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L286) **init_declarator** `j=0`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L286) **update_expression** `++j`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L288) **binary_expression** `fabs ( pmatA->m[i][j] - pmatB->m[i][j] ) > 0.01f`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L288) **binary_expression** `pmatA->m[i][j] - pmatB->m[i][j]`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L288) **call_expression** `fabs ( pmatA->m[i][j] - pmatB->m[i][j] )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L288) **if_statement** `if ( fabs ( pmatA->m[i][j] - pmatB->m[i][j] ) > 0.01f )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L288) **return_statement** `return TRUE;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L291) **return_statement** `return FALSE;`


### SAnimation::SetMix — [L295–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L295-L355)

`void SAnimation::SetMix ( float fGlobalTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L297) **binary_expression** `pBoneToAnimate == NULL`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L297) **if_statement** `if ( pBoneToAnimate == NULL )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L297) **return_statement** `return;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L299) **if_statement** `if ( m_pMatrixKeys )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L303) **call_expression** `GetThisKey(fGlobalTime)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L303) **init_declarator** `iKey = GetThisKey(fGlobalTime)`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L304) **init_declarator** `* pMatrixKey = &m_pMatrixKeys[iKey]`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L309) **if_statement** `if ( pMatrixKey )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L314) **call_expression** `D3DXMatrixInverse ( &matInv, NULL, &m_pMatrixKeys[0].mat )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L315) **call_expression** `D3DXMatrixMultiply ( &matInv, &pMatrixKey->mat, &matInv )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L317) **call_expression** `D3DXMatrixMultiply ( &pBoneToAnimate->matRot, &matInv, &pBoneToAnimate->matRot )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L321) **if_statement** `if( m_pQuatPosKeys )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L325) **binary_expression** `m_cQuatPosKeys-1`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L325) **call_expression** `fmod ( fGlobalTime, static_cast<float>(m_pQuatPosKeys[m_cQuatPosKeys-1].m_dwTime) )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L325) **call_expression** `static_cast<float>(m_pQuatPosKeys[m_cQuatPosKeys-1].m_dwTime)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L325) **cast_expression** `(float)fmod ( fGlobalTime, static_cast<float>(m_pQuatPosKeys[m_cQuatPosKeys-1].m_dwTime) )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L325) **init_declarator** `fTime = (float)fmod ( fGlobalTime, static_cast<float>(m_pQuatPosKeys[m_cQuatPosKeys-1].m_dwTime) )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L327) **call_expression** `Lower_bound3312( m_pQuatPosKeys, m_cQuatPosKeys, (DWORD)fGlobalTime )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L327) **cast_expression** `(DWORD)fGlobalTime`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L327) **init_declarator** `* pFOUND = Lower_bound3312( m_pQuatPosKeys, m_cQuatPosKeys, (DWORD)fGlobalTime )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L328) **assignment_expression** `pFOUND = m_pQuatPosKeys + (m_cQuatPosKeys-1)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L328) **binary_expression** `m_cQuatPosKeys-1`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L328) **binary_expression** `m_pQuatPosKeys + (m_cQuatPosKeys-1)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L328) **if_statement** `if ( !pFOUND )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L328) **unary_expression** `!pFOUND`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L329) **binary_expression** `pFOUND-m_pQuatPosKeys`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L329) **init_declarator** `dwKey = pFOUND-m_pQuatPosKeys`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L330) **binary_expression** `dwKey >= m_cQuatPosKeys`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L330) **if_statement** `if( dwKey >= m_cQuatPosKeys )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L332) **assignment_expression** `dwKey = m_cQuatPosKeys-1`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L332) **binary_expression** `m_cQuatPosKeys-1`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L336) **if_statement** `if( !m_pQuatOrigRot )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L336) **unary_expression** `!m_pQuatOrigRot`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L338) **assignment_expression** `m_pQuatOrigRot = new D3DXQUATERNION[m_cQuatPosKeys]`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L338) **new_expression** `new D3DXQUATERNION[m_cQuatPosKeys]`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L342) **binary_expression** `i<m_cQuatPosKeys`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L342) **for_statement** `for( DWORD i=0; i<m_cQuatPosKeys; ++i )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L342) **init_declarator** `i=0`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L342) **update_expression** `++i`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L344) **call_expression** `DecompressionQuaternion( vQuat, m_pQuatPosKeys[0].m_vQuatComp )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L345) **call_expression** `D3DXQuaternionInverse( &vQuatInv, &vQuat )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L347) **call_expression** `DecompressionQuaternion( vQuat, m_pQuatPosKeys[i].m_vQuatComp )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L348) **call_expression** `D3DXQuaternionMultiply( &m_pQuatOrigRot[i], &vQuat, &vQuatInv )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L352) **assignment_expression** `pBoneToAnimate->m_dwFlag \|= USE_ANI_ADD`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L353) **assignment_expression** `pBoneToAnimate->m_vQuatMIX = m_pQuatOrigRot[dwKey]`


### SetPosQuat — [L357–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L357-L393)

`void SetPosQuat( SQuatPosKey* pQuatPosKeys, DWORD cMatrixKeys, DxBoneTrans* pBoneToAnimate, float fGlobalTime, float fWeight, BOOL bFirst )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L359) **if_statement** `if( !pQuatPosKeys )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L359) **return_statement** `return;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L359) **unary_expression** `!pQuatPosKeys`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L363) **binary_expression** `cMatrixKeys-1`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L363) **call_expression** `fmod ( fGlobalTime, static_cast<float>(pQuatPosKeys[cMatrixKeys-1].m_dwTime) )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L363) **call_expression** `static_cast<float>(pQuatPosKeys[cMatrixKeys-1].m_dwTime)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L363) **cast_expression** `(float)fmod ( fGlobalTime, static_cast<float>(pQuatPosKeys[cMatrixKeys-1].m_dwTime) )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L363) **init_declarator** `fTime = (float)fmod ( fGlobalTime, static_cast<float>(pQuatPosKeys[cMatrixKeys-1].m_dwTime) )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L365) **call_expression** `Lower_bound3312( pQuatPosKeys, cMatrixKeys, (DWORD)fTime )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L365) **cast_expression** `(DWORD)fTime`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L365) **init_declarator** `* pFOUND = Lower_bound3312( pQuatPosKeys, cMatrixKeys, (DWORD)fTime )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L366) **assignment_expression** `pFOUND = pQuatPosKeys + (cMatrixKeys-1)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L366) **binary_expression** `cMatrixKeys-1`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L366) **binary_expression** `pQuatPosKeys + (cMatrixKeys-1)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L366) **if_statement** `if ( !pFOUND )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L366) **unary_expression** `!pFOUND`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L367) **binary_expression** `pFOUND-pQuatPosKeys`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L367) **init_declarator** `dwKey = pFOUND-pQuatPosKeys`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L368) **binary_expression** `dwKey >= cMatrixKeys`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L368) **if_statement** `if( dwKey >= cMatrixKeys )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L370) **assignment_expression** `dwKey = cMatrixKeys-1`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L370) **binary_expression** `cMatrixKeys-1`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L376) **if_statement** `if( bFirst )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L378) **assignment_expression** `pBoneToAnimate->m_pQuatPosCUR.m_vPos = pQuatPosKeys[dwKey].m_vPos`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L379) **assignment_expression** `pBoneToAnimate->m_pQuatPosCUR.m_vScale = pQuatPosKeys[dwKey].m_vScale`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L382) **call_expression** `DecompressionQuaternion( pBoneToAnimate->m_pQuatPosCUR.m_vQuat, pQuatPosKeys[dwKey].m_vQuatComp )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L386) **assignment_expression** `pBoneToAnimate->m_dwFlag \|= USE_ANI_BLENDING`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L387) **assignment_expression** `pBoneToAnimate->m_pQuatPosPREV.m_vPos = pQuatPosKeys[dwKey].m_vPos`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L388) **assignment_expression** `pBoneToAnimate->m_pQuatPosPREV.m_vScale = pQuatPosKeys[dwKey].m_vScale`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L391) **call_expression** `DecompressionQuaternion( pBoneToAnimate->m_pQuatPosPREV.m_vQuat, pQuatPosKeys[dwKey].m_vQuatComp )`


### SAnimation::SetTime — [L395–587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L395-L587)

`void SAnimation::SetTime ( float fGlobalTime, float fWeight, BOOL bFirst )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L408) **init_declarator** `bAnimate = false`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L411) **if_statement** `if( !pBoneToAnimate )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L411) **return_statement** `return;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L411) **unary_expression** `!pBoneToAnimate`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L413) **if_statement** `if ( m_pMatrixKeys )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L416) **assignment_expression** `iKey = GetThisKey ( fGlobalTime )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L416) **call_expression** `GetThisKey ( fGlobalTime )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L417) **call_expression** `SetMatrix ( iKey )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L423) **if_statement** `if( m_pQuatPosKeys )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L425) **call_expression** `SetPosQuat( m_pQuatPosKeys, m_cQuatPosKeys, pBoneToAnimate, fGlobalTime, fWeight, bFirst )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L429) **call_expression** `D3DXMatrixIdentity ( &matResult )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L431) **if_statement** `if ( m_pScaleKeys )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L433) **assignment_expression** `dwp2 = dwp3 = 0`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L433) **assignment_expression** `dwp3 = 0`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L435) **assignment_expression** `fTime = (float)fmod(fGlobalTime, static_cast<float>(m_pScaleKeys[m_cScaleKeys-1].dwTime) )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L435) **binary_expression** `m_cScaleKeys-1`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L435) **call_expression** `fmod(fGlobalTime, static_cast<float>(m_pScaleKeys[m_cScaleKeys-1].dwTime) )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L435) **call_expression** `static_cast<float>(m_pScaleKeys[m_cScaleKeys-1].dwTime)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L435) **cast_expression** `(float)fmod(fGlobalTime, static_cast<float>(m_pScaleKeys[m_cScaleKeys-1].dwTime) )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L437) **assignment_expression** `iKey = 0`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L437) **binary_expression** `iKey < m_cScaleKeys`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L437) **for_statement** `for ( iKey = 0 ;iKey < m_cScaleKeys ; iKey++ )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L437) **update_expression** `iKey++`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L439) **binary_expression** `(float)m_pScaleKeys[iKey].dwTime > fTime`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L439) **cast_expression** `(float)m_pScaleKeys[iKey].dwTime`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L439) **if_statement** `if ( (float)m_pScaleKeys[iKey].dwTime > fTime )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L441) **assignment_expression** `dwp3 = iKey`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L443) **binary_expression** `iKey > 0`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L443) **if_statement** `if (iKey > 0)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L445) **assignment_expression** `dwp2= iKey - 1`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L445) **binary_expression** `iKey - 1`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L449) **assignment_expression** `dwp2 = iKey`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L452) **break_statement** `break;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L456) **assignment_expression** `fTime1 = (float)m_pScaleKeys[dwp2].dwTime`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L456) **cast_expression** `(float)m_pScaleKeys[dwp2].dwTime`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L457) **assignment_expression** `fTime2 = (float)m_pScaleKeys[dwp3].dwTime`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L457) **cast_expression** `(float)m_pScaleKeys[dwp3].dwTime`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L459) **binary_expression** `(fTime2 - fTime1) ==0`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L459) **binary_expression** `fTime2 - fTime1`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L459) **if_statement** `if ( (fTime2 - fTime1) ==0 )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L460) **assignment_expression** `fLerpValue = 0`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L462) **assignment_expression** `fLerpValue = (fTime - fTime1) / (fTime2 - fTime1)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L462) **binary_expression** `(fTime - fTime1) / (fTime2 - fTime1)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L462) **binary_expression** `fTime - fTime1`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L462) **binary_expression** `fTime2 - fTime1`
- [L466–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L466-L469) **call_expression** `D3DXVec3Lerp ( &vScale, &m_pScaleKeys[dwp2].vScale, &m_pScaleKeys[dwp3].vScale, fLerpValue )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L471) **call_expression** `D3DXMatrixScaling ( &matTemp, vScale.x, vScale.y, vScale.z )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L472) **call_expression** `D3DXMatrixMultiply ( &matResult, &matResult, &matTemp )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L474) **assignment_expression** `bAnimate = true`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L478) **if_statement** `if ( m_pRotateKeys )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L480) **init_declarator** `i1 = 0`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L481) **init_declarator** `i2 = 0`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L483) **assignment_expression** `fTime = (float)fmod ( fGlobalTime, static_cast<float>(m_pRotateKeys[m_cRotateKeys-1].dwTime) )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L483) **binary_expression** `m_cRotateKeys-1`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L483) **call_expression** `fmod ( fGlobalTime, static_cast<float>(m_pRotateKeys[m_cRotateKeys-1].dwTime) )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L483) **call_expression** `static_cast<float>(m_pRotateKeys[m_cRotateKeys-1].dwTime)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L483) **cast_expression** `(float)fmod ( fGlobalTime, static_cast<float>(m_pRotateKeys[m_cRotateKeys-1].dwTime) )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L485) **assignment_expression** `iKey = 0`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L485) **binary_expression** `iKey < m_cRotateKeys`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L485) **for_statement** `for ( iKey = 0 ;iKey < m_cRotateKeys ; iKey++ )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L485) **update_expression** `iKey++`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L487) **binary_expression** `(float)m_pRotateKeys[iKey].dwTime > fTime`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L487) **cast_expression** `(float)m_pRotateKeys[iKey].dwTime`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L487) **if_statement** `if ( (float)m_pRotateKeys[iKey].dwTime > fTime )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L489) **assignment_expression** `i1 = (iKey > 0) ? iKey - 1 : 0`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L489) **binary_expression** `iKey - 1`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L489) **binary_expression** `iKey > 0`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L489) **conditional_expression** `(iKey > 0) ? iKey - 1 : 0`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L490) **assignment_expression** `i2 = iKey`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L491) **break_statement** `break;`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L495) **assignment_expression** `fTime1 = (float)m_pRotateKeys[i1].dwTime`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L495) **cast_expression** `(float)m_pRotateKeys[i1].dwTime`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L496) **assignment_expression** `fTime2 = (float)m_pRotateKeys[i2].dwTime`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L496) **cast_expression** `(float)m_pRotateKeys[i2].dwTime`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L498) **binary_expression** `(fTime2 - fTime1) == 0`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L498) **binary_expression** `fTime2 - fTime1`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L498) **if_statement** `if ( (fTime2 - fTime1) == 0 )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L499) **assignment_expression** `fLerpValue = 0`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L501) **assignment_expression** `fLerpValue = (fTime - fTime1) / (fTime2 - fTime1)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L501) **binary_expression** `(fTime - fTime1) / (fTime2 - fTime1)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L501) **binary_expression** `fTime - fTime1`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L501) **binary_expression** `fTime2 - fTime1`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L505) **binary_expression** `i1 - 1`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L505) **init_declarator** `i0 = i1 - 1`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L506) **binary_expression** `i2 + 1`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L506) **init_declarator** `i3 = i2 + 1`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L508) **binary_expression** `i0 < 0`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L508) **if_statement** `if ( i0 < 0 )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L509) **assignment_expression** `i0 += m_cRotateKeys`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L511) **binary_expression** `i3 >= (INT) m_cRotateKeys`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L511) **cast_expression** `(INT) m_cRotateKeys`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L511) **if_statement** `if ( i3 >= (INT) m_cRotateKeys )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L512) **assignment_expression** `i3 -= m_cRotateKeys`
- [L515–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L515-L517) **call_expression** `D3DXQuaternionSquadSetup ( &qA, &qB, &qC, &m_pRotateKeys[i0].quatRotate, &m_pRotateKeys[i1].quatRotate, &m_pRotateKeys[i2].quatRotate, &m_pRotateKeys[i3].quatRotate )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L519) **call_expression** `D3DXQuaternionSquad ( &quat, &m_pRotateKeys[i1].quatRotate, &qA, &qB, &qC, fLerpValue )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L521) **call_expression** `D3DXQuaternionSlerp ( &quat, &m_pRotateKeys[i1].quatRotate, &m_pRotateKeys[i2].quatRotate, fLerpValue )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L524) **assignment_expression** `quat.w = -quat.w`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L524) **unary_expression** `-quat.w`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L525) **call_expression** `D3DXMatrixRotationQuaternion ( &matTemp, &quat )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L526) **call_expression** `D3DXMatrixMultiply ( &matResult, &matResult, &matTemp )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L528) **assignment_expression** `bAnimate = true`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L531) **if_statement** `if ( m_pPositionKeys )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L533) **assignment_expression** `dwp2=dwp3=0`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L533) **assignment_expression** `dwp3=0`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L535) **assignment_expression** `fTime = (float)fmod ( fGlobalTime, static_cast<float>(m_pPositionKeys[m_cPositionKeys-1].dwTime) )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L535) **binary_expression** `m_cPositionKeys-1`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L535) **call_expression** `fmod ( fGlobalTime, static_cast<float>(m_pPositionKeys[m_cPositionKeys-1].dwTime) )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L535) **call_expression** `static_cast<float>(m_pPositionKeys[m_cPositionKeys-1].dwTime)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L535) **cast_expression** `(float)fmod ( fGlobalTime, static_cast<float>(m_pPositionKeys[m_cPositionKeys-1].dwTime) )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L537) **assignment_expression** `iKey = 0`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L537) **binary_expression** `iKey < m_cPositionKeys`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L537) **for_statement** `for ( iKey = 0 ;iKey < m_cPositionKeys ; iKey++ )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L537) **update_expression** `iKey++`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L539) **binary_expression** `(float)m_pPositionKeys[iKey].dwTime > fTime`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L539) **cast_expression** `(float)m_pPositionKeys[iKey].dwTime`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L539) **if_statement** `if ( (float)m_pPositionKeys[iKey].dwTime > fTime )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L541) **assignment_expression** `dwp3 = iKey`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L543) **binary_expression** `iKey > 0`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L543) **if_statement** `if (iKey > 0)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L545) **assignment_expression** `dwp2= iKey - 1`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L545) **binary_expression** `iKey - 1`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L549) **assignment_expression** `dwp2 = iKey`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L552) **break_statement** `break;`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L556) **assignment_expression** `fTime1 = (float)m_pPositionKeys[dwp2].dwTime`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L556) **cast_expression** `(float)m_pPositionKeys[dwp2].dwTime`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L557) **assignment_expression** `fTime2 = (float)m_pPositionKeys[dwp3].dwTime`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L557) **cast_expression** `(float)m_pPositionKeys[dwp3].dwTime`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L559) **binary_expression** `(fTime2 - fTime1) ==0`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L559) **binary_expression** `fTime2 - fTime1`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L559) **if_statement** `if ( (fTime2 - fTime1) ==0 )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L560) **assignment_expression** `fLerpValue = 0`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L562) **assignment_expression** `fLerpValue = (fTime - fTime1) / (fTime2 - fTime1)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L562) **binary_expression** `(fTime - fTime1) / (fTime2 - fTime1)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L562) **binary_expression** `fTime - fTime1`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L562) **binary_expression** `fTime2 - fTime1`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L565) **cast_expression** `(D3DXVECTOR3*)&vPos`
- [L565–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L565-L568) **call_expression** `D3DXVec3Lerp ( (D3DXVECTOR3*)&vPos, &m_pPositionKeys[dwp2].vPos, &m_pPositionKeys[dwp3].vPos, fLerpValue )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L570) **call_expression** `D3DXMatrixTranslation ( &matTemp, vPos.x, vPos.y, vPos.z )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L572) **call_expression** `D3DXMatrixMultiply ( &matResult, &matResult, &matTemp )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L573) **assignment_expression** `bAnimate = true`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L577) **call_expression** `D3DXMatrixTranslation ( &matTemp, pBoneToAnimate->matRotOrig._41, pBoneToAnimate->matRotOrig._42, pBoneToAnimate->matRotOrig._43 )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L579) **call_expression** `D3DXMatrixMultiply ( &matResult, &matResult, &matTemp )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L582) **if_statement** `if (bAnimate)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L584) **assignment_expression** `pBoneToAnimate->matRot = matResult`


### SAnimContainer::SAnimContainer — [L590–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L590-L597)

`SAnimContainer::SAnimContainer() : m_dwRefCount(0), m_pSkeleton(NULL), m_bLOAD(false), m_bVALID(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SAnimContainer::~SAnimContainer — [L599–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L599-L606)

`SAnimContainer::~SAnimContainer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L601) **call_expression** `m_listAnimation.begin()`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L601) **call_expression** `m_listAnimation.end()`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L601) **call_expression** `std::for_each( m_listAnimation.begin(), m_listAnimation.end(), std_afunc::DeleteObject() )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L601) **call_expression** `std_afunc::DeleteObject()`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L602) **call_expression** `m_listAnimation.clear()`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L604) **call_expression** `m_listAniUPBODY.begin()`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L604) **call_expression** `m_listAniUPBODY.end()`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L604) **call_expression** `std::for_each( m_listAniUPBODY.begin(), m_listAniUPBODY.end(), std_afunc::DeleteObject() )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L604) **call_expression** `std_afunc::DeleteObject()`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L605) **call_expression** `m_listAniUPBODY.clear()`


### SAnimContainer::CreateAnimationData — [L610–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L610-L733)

`HRESULT SAnimContainer::CreateAnimationData ( SANIMCONINFO &sAnimInfo, LPDIRECT3DDEVICEQ pd3dDevice, bool bREPRESH /*=false*/ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L612) **init_declarator** `bTHREAD = true`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L614) **init_declarator** `hr = S_OK`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L615) **call_expression** `SANIMCONINFO::operator = ( sAnimInfo )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L617) **binary_expression** `!bREPRESH && (m_dwFlag&ACF_NEWINFO)==NULL`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L617) **binary_expression** `(m_dwFlag&ACF_NEWINFO)==NULL`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L617) **binary_expression** `m_dwFlag&ACF_NEWINFO`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L617) **if_statement** `if ( !bREPRESH && (m_dwFlag&ACF_NEWINFO)==NULL )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L617) **unary_expression** `!bREPRESH`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L619) **binary_expression** `bTHREAD && !(m_MainType==AN_GUARD_N\|\|m_MainType==AN_PLACID)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L619) **binary_expression** `m_MainType==AN_GUARD_N`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L619) **binary_expression** `m_MainType==AN_GUARD_N\|\|m_MainType==AN_PLACID`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L619) **binary_expression** `m_MainType==AN_PLACID`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L619) **if_statement** `if ( bTHREAD && !(m_MainType==AN_GUARD_N\|\|m_MainType==AN_PLACID) )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L619) **unary_expression** `!(m_MainType==AN_GUARD_N\|\|m_MainType==AN_PLACID)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L622) **assignment_expression** `m_bLOAD = false`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L623) **assignment_expression** `m_bVALID = false`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L625) **return_statement** `return S_OK;`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L629) **assignment_expression** `m_bLOAD = true`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L630) **assignment_expression** `m_bVALID = true`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L633) **call_expression** `STRUTIL::ChangeExt ( m_szName, _T("<string>"), strBinFile, _T("<string>") )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L633) **call_expression** `_T("<string>")`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L636) **assignment_expression** `strPath += DxSkinAniMan::GetInstance().GetPath ()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L636) **call_expression** `DxSkinAniMan::GetInstance()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L636) **call_expression** `DxSkinAniMan::GetInstance().GetPath ()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L637) **assignment_expression** `strPath += strBinFile.GetString()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L637) **call_expression** `strBinFile.GetString()`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L639) **assignment_expression** `hr = LoadAnimFromFile ( strPath )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L639) **call_expression** `LoadAnimFromFile ( strPath )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L640) **call_expression** `SUCCEEDED(hr)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L640) **if_statement** `if ( SUCCEEDED(hr) )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L640) **return_statement** `return hr;`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L643) **return_statement** `return E_FAIL;`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L647) **assignment_expression** `m_bLOAD = true`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L648) **assignment_expression** `m_bVALID = true`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L650) **call_expression** `m_listAnimation.begin()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L650) **call_expression** `m_listAnimation.end()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L650) **call_expression** `std::for_each( m_listAnimation.begin(), m_listAnimation.end(), std_afunc::DeleteObject() )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L650) **call_expression** `std_afunc::DeleteObject()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L651) **call_expression** `m_listAnimation.clear()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L653) **call_expression** `m_listAniUPBODY.begin()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L653) **call_expression** `m_listAniUPBODY.end()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L653) **call_expression** `std::for_each( m_listAniUPBODY.begin(), m_listAniUPBODY.end(), std_afunc::DeleteObject() )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L653) **call_expression** `std_afunc::DeleteObject()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L654) **call_expression** `m_listAniUPBODY.clear()`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L656) **init_declarator** `pxofapi = NULL`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L657) **init_declarator** `pxofenum = NULL`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L658) **init_declarator** `pxofobjCur = NULL`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L661) **assignment_expression** `m_pSkeleton = DxBoneCollector::GetInstance().Load ( m_szSkeletion, pd3dDevice )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L661) **call_expression** `DxBoneCollector::GetInstance()`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L661) **call_expression** `DxBoneCollector::GetInstance().Load ( m_szSkeletion, pd3dDevice )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L662) **if_statement** `if ( !m_pSkeleton )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L662) **return_statement** `return E_FAIL;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L662) **unary_expression** `!m_pSkeleton`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L666) **assignment_expression** `cchFileName = strlen(m_szName)`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L666) **call_expression** `strlen(m_szName)`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L667) **binary_expression** `cchFileName < 2`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L667) **if_statement** `if (cchFileName < 2)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L669) **assignment_expression** `hr = E_FAIL`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L670) **goto_statement** `goto e_Exit;`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L674) **assignment_expression** `hr = DirectXFileCreate(&pxofapi)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L674) **call_expression** `DirectXFileCreate(&pxofapi)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L675) **call_expression** `FAILED(hr)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L675) **goto_statement** `goto e_Exit;`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L675) **if_statement** `if (FAILED(hr))`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L678) **cast_expression** `(LPVOID)D3DRM_XTEMPLATES`
- [L678–679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L678-L679) **assignment_expression** `hr = pxofapi->RegisterTemplates((LPVOID)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES)`
- [L678–679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L678-L679) **call_expression** `pxofapi->RegisterTemplates((LPVOID)D3DRM_XTEMPLATES, D3DRM_XTEMPLATE_BYTES)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L680) **call_expression** `FAILED(hr)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L680) **if_statement** `if (FAILED(hr))`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L681) **goto_statement** `goto e_Exit;`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L684) **init_declarator** `szPath[MAX_PATH] = "<string>"`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L685) **call_expression** `DxSkinAniMan::GetInstance()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L685) **call_expression** `DxSkinAniMan::GetInstance().GetPath ()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L685) **call_expression** `StringCchCopy( szPath, MAX_PATH, DxSkinAniMan::GetInstance().GetPath () )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L686) **call_expression** `StringCchCat( szPath, MAX_PATH, m_szName )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L689) **cast_expression** `(LPVOID)szPath`
- [L689–691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L689-L691) **assignment_expression** `hr = pxofapi->CreateEnumObject((LPVOID)szPath, DXFILELOAD_FROMFILE, &pxofenum)`
- [L689–691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L689-L691) **call_expression** `pxofapi->CreateEnumObject((LPVOID)szPath, DXFILELOAD_FROMFILE, &pxofenum)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L692) **call_expression** `FAILED(hr)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L692) **goto_statement** `goto e_Exit;`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L692) **if_statement** `if (FAILED(hr))`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L696) **call_expression** `SUCCEEDED(pxofenum->GetNextDataObject(&pxofobjCur))`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L696) **call_expression** `pxofenum->GetNextDataObject(&pxofobjCur)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L696) **while_statement** `while (SUCCEEDED(pxofenum->GetNextDataObject(&pxofobjCur)))`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L700) **assignment_expression** `hr = pxofobjCur->GetType(&type)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L700) **call_expression** `pxofobjCur->GetType(&type)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L701) **call_expression** `FAILED(hr)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L701) **goto_statement** `goto e_Exit;`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L701) **if_statement** `if (FAILED(hr))`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L705) **binary_expression** `*type == TID_D3DRMAnimationSet`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L705) **if_statement** `if ( *type == TID_D3DRMAnimationSet )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L707) **call_expression** `LoadAnimationSet ( pxofobjCur )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L709) **binary_expression** `*type == TID_D3DRMAnimation`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L709) **if_statement** `if ( *type == TID_D3DRMAnimation )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L711) **call_expression** `LoadAnimation ( pxofobjCur )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L714) **call_expression** `GXRELEASE(pxofobjCur)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L716) **call_expression** `FAILED(hr)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L716) **goto_statement** `goto e_Exit;`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L716) **if_statement** `if (FAILED(hr))`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L720) **binary_expression** `m_dwFlag & ACF_NEWINFO`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L720) **if_statement** `if ( m_dwFlag & ACF_NEWINFO )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L722) **assignment_expression** `m_dwFlag &= ~ACF_NEWINFO`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L722) **unary_expression** `~ACF_NEWINFO`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L725) **call_expression** `SaveToFile ()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L728) **call_expression** `GXRELEASE(pxofobjCur)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L729) **call_expression** `GXRELEASE(pxofenum)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L730) **call_expression** `GXRELEASE(pxofapi)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L732) **return_statement** `return hr;`


### SAnimContainer::LoadAnimation — [L738–1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L738-L1091)

`HRESULT SAnimContainer::LoadAnimation ( LPDIRECTXFILEDATA pxofobjCur )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L740) **init_declarator** `hr = S_OK`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L746) **init_declarator** `pxofobjChild = NULL`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L747) **init_declarator** `pxofChild = NULL`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L748) **init_declarator** `pxofobjChildRef = NULL`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L760) **assignment_expression** `pAnimationCur = new SAnimation()`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L760) **new_expression** `new SAnimation()`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L761) **binary_expression** `pAnimationCur == NULL`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L761) **if_statement** `if (pAnimationCur == NULL)`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L763) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L764) **goto_statement** `goto e_Exit;`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L770) **call_expression** `SUCCEEDED(pxofobjCur->GetNextObject(&pxofChild))`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L770) **call_expression** `pxofobjCur->GetNextObject(&pxofChild)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L770) **while_statement** `while ( SUCCEEDED(pxofobjCur->GetNextObject(&pxofChild)) )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L774) **assignment_expression** `hr = pxofChild->QueryInterface ( IID_IDirectXFileDataReference, (LPVOID *)&pxofobjChildRef )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L774) **call_expression** `pxofChild->QueryInterface ( IID_IDirectXFileDataReference, (LPVOID *)&pxofobjChildRef )`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L774) **cast_expression** `(LPVOID *)&pxofobjChildRef`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L775) **call_expression** `SUCCEEDED(hr)`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L775) **if_statement** `if (SUCCEEDED(hr))`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L777) **assignment_expression** `hr = pxofobjChildRef->Resolve (&pxofobjChild)`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L777) **call_expression** `pxofobjChildRef->Resolve (&pxofobjChild)`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L778) **call_expression** `SUCCEEDED(hr)`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L778) **if_statement** `if (SUCCEEDED(hr))`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L780) **assignment_expression** `hr = pxofobjChild->GetType(&type)`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L780) **call_expression** `pxofobjChild->GetType(&type)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L781) **call_expression** `FAILED(hr)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L781) **if_statement** `if (FAILED(hr))`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L782) **goto_statement** `goto e_Exit;`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L786) **binary_expression** `TID_D3DRMFrame == *type`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L786) **if_statement** `if ( TID_D3DRMFrame == *type )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L788) **binary_expression** `pAnimationCur->pBoneToAnimate != NULL`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L788) **if_statement** `if ( pAnimationCur->pBoneToAnimate != NULL )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L790) **assignment_expression** `hr = E_INVALIDARG`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L791) **goto_statement** `goto e_Exit;`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L796) **assignment_expression** `hr = pxofobjChild->GetName ( NULL, &cchName )`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L796) **call_expression** `pxofobjChild->GetName ( NULL, &cchName )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L797) **call_expression** `FAILED(hr)`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L797) **if_statement** `if (FAILED(hr))`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L798) **goto_statement** `goto e_Exit;`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L800) **binary_expression** `cchName == 0`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L800) **if_statement** `if (cchName == 0)`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L802) **assignment_expression** `hr = E_INVALIDARG`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L803) **goto_statement** `goto e_Exit;`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L806) **assignment_expression** `szBoneName = (TCHAR*)_alloca(cchName)`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L806) **call_expression** `_alloca(cchName)`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L806) **cast_expression** `(TCHAR*)_alloca(cchName)`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L807) **binary_expression** `szBoneName == NULL`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L807) **if_statement** `if (szBoneName == NULL)`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L809) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L810) **goto_statement** `goto e_Exit;`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L813) **assignment_expression** `hr = pxofobjChild->GetName ( szBoneName, &cchName )`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L813) **call_expression** `pxofobjChild->GetName ( szBoneName, &cchName )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L814) **call_expression** `FAILED(hr)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L814) **if_statement** `if (FAILED(hr))`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L815) **goto_statement** `goto e_Exit;`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L819) **assignment_expression** `pAnimationCur->pBoneToAnimate = m_pSkeleton->FindBone ( szBoneName )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L819) **call_expression** `m_pSkeleton->FindBone ( szBoneName )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L820) **if_statement** `if ( !pAnimationCur->pBoneToAnimate )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L820) **unary_expression** `!pAnimationCur->pBoneToAnimate`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L822) **assignment_expression** `hr = E_INVALIDARG`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L823) **goto_statement** `goto e_Exit;`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L828) **assignment_expression** `pAnimationCur->m_strBone = szBoneName`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L831) **call_expression** `GXRELEASE(pxofobjChild)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L835) **call_expression** `GXRELEASE(pxofobjChildRef)`
- [L842–843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L842-L843) **assignment_expression** `hr = pxofChild->QueryInterface(IID_IDirectXFileData, (LPVOID *)&pxofobjChild)`
- [L842–843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L842-L843) **call_expression** `pxofChild->QueryInterface(IID_IDirectXFileData, (LPVOID *)&pxofobjChild)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L843) **cast_expression** `(LPVOID *)&pxofobjChild`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L844) **call_expression** `SUCCEEDED(hr)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L844) **if_statement** `if (SUCCEEDED(hr))`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L846) **assignment_expression** `hr = pxofobjChild->GetType(&type)`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L846) **call_expression** `pxofobjChild->GetType(&type)`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L847) **call_expression** `FAILED(hr)`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L847) **if_statement** `if (FAILED(hr))`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L849) **goto_statement** `goto e_Exit;`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L852) **binary_expression** `TID_D3DRMAnimationKey == *type`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L852) **if_statement** `if ( TID_D3DRMAnimationKey == *type )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L854) **assignment_expression** `hr = pxofobjChild->GetData ( NULL, &dwSize, (PVOID*)&pData )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L854) **call_expression** `pxofobjChild->GetData ( NULL, &dwSize, (PVOID*)&pData )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L854) **cast_expression** `(PVOID*)&pData`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L855) **call_expression** `FAILED(hr)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L855) **if_statement** `if (FAILED(hr))`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L857) **goto_statement** `goto e_Exit;`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L860) **assignment_expression** `dwKeyType = ((DWORD*)pData)[0]`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L860) **cast_expression** `(DWORD*)pData`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L861) **assignment_expression** `cKeys = ((DWORD*)pData)[1]`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L861) **cast_expression** `(DWORD*)pData`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L863) **init_declarator** `dwEndTime = 0`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L864) **init_declarator** `dwUnitKey = UINT_MAX`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L868) **binary_expression** `dwKeyType == 0`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L868) **if_statement** `if ( dwKeyType == 0 )`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L870) **binary_expression** `pAnimationCur->m_pRotateKeys != NULL`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L870) **if_statement** `if ( pAnimationCur->m_pRotateKeys != NULL )`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L872) **assignment_expression** `hr = E_INVALIDARG`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L873) **goto_statement** `goto e_Exit;`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L878) **assignment_expression** `pAnimationCur->m_pRotateKeys = new SRotateKey[cKeys]`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L878) **new_expression** `new SRotateKey[cKeys]`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L879) **binary_expression** `pAnimationCur->m_pRotateKeys == NULL`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L879) **if_statement** `if ( pAnimationCur->m_pRotateKeys == NULL )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L881) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L882) **goto_statement** `goto e_Exit;`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L886) **assignment_expression** `pAnimationCur->m_cRotateKeys = cKeys`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L890) **assignment_expression** `pFileRotateKey = (SRotateKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L890) **binary_expression** `pData + (sizeof(DWORD) * 2)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L890) **binary_expression** `sizeof(DWORD) * 2`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L890) **cast_expression** `(SRotateKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L890) **sizeof_expression** `sizeof(DWORD)`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L891) **assignment_expression** `iKey = 0`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L891) **binary_expression** `iKey < cKeys`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L891) **for_statement** `for (iKey = 0;iKey < cKeys; iKey++)`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L891) **update_expression** `iKey++`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L894) **assignment_expression** `pAnimationCur->m_pRotateKeys[iKey].dwTime = pFileRotateKey->dwTime`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L896) **assignment_expression** `pAnimationCur->m_pRotateKeys[iKey].quatRotate.x = pFileRotateKey->x`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L897) **assignment_expression** `pAnimationCur->m_pRotateKeys[iKey].quatRotate.y = pFileRotateKey->y`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L898) **assignment_expression** `pAnimationCur->m_pRotateKeys[iKey].quatRotate.z = pFileRotateKey->z`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L899) **assignment_expression** `pAnimationCur->m_pRotateKeys[iKey].quatRotate.w = pFileRotateKey->w`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L901) **binary_expression** `iKey!=0`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L901) **if_statement** `if ( iKey!=0 )`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L903) **binary_expression** `iKey-1`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L903) **binary_expression** `pAnimationCur->m_pRotateKeys[iKey].dwTime - pAnimationCur->m_pRotateKeys[iKey-1].dwTime`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L903) **init_declarator** `dxTime = pAnimationCur->m_pRotateKeys[iKey].dwTime - pAnimationCur->m_pRotateKeys[iKey-1].dwTime`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L904) **binary_expression** `dxTime < dwUnitKey`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L904) **if_statement** `if ( dxTime < dwUnitKey )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L905) **assignment_expression** `dwUnitKey = dxTime`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L908) **assignment_expression** `pFileRotateKey += 1`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L911) **assignment_expression** `dwEndTime = pAnimationCur->m_pRotateKeys[cKeys-1].dwTime`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L911) **binary_expression** `cKeys-1`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L915) **binary_expression** `dwKeyType == 1`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L915) **if_statement** `if (dwKeyType == 1)`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L917) **binary_expression** `pAnimationCur->m_pScaleKeys != NULL`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L917) **if_statement** `if (pAnimationCur->m_pScaleKeys != NULL)`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L919) **assignment_expression** `hr = E_INVALIDARG`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L920) **goto_statement** `goto e_Exit;`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L925) **assignment_expression** `pAnimationCur->m_pScaleKeys = new SScaleKey[cKeys]`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L925) **new_expression** `new SScaleKey[cKeys]`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L926) **binary_expression** `pAnimationCur->m_pScaleKeys == NULL`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L926) **if_statement** `if (pAnimationCur->m_pScaleKeys == NULL)`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L928) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L929) **goto_statement** `goto e_Exit;`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L933) **assignment_expression** `pAnimationCur->m_cScaleKeys = cKeys`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L937) **assignment_expression** `pFileScaleKey = (SScaleKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L937) **binary_expression** `pData + (sizeof(DWORD) * 2)`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L937) **binary_expression** `sizeof(DWORD) * 2`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L937) **cast_expression** `(SScaleKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L937) **sizeof_expression** `sizeof(DWORD)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L938) **assignment_expression** `iKey = 0`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L938) **binary_expression** `iKey < cKeys`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L938) **for_statement** `for (iKey = 0;iKey < cKeys; iKey++)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L938) **update_expression** `iKey++`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L941) **assignment_expression** `pAnimationCur->m_pScaleKeys[iKey].dwTime = pFileScaleKey->dwTime`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L943) **assignment_expression** `pAnimationCur->m_pScaleKeys[iKey].vScale = pFileScaleKey->vScale`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L945) **binary_expression** `iKey!=0`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L945) **if_statement** `if ( iKey!=0 )`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L947) **binary_expression** `iKey-1`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L947) **binary_expression** `pAnimationCur->m_pScaleKeys[iKey].dwTime - pAnimationCur->m_pScaleKeys[iKey-1].dwTime`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L947) **init_declarator** `dxTime = pAnimationCur->m_pScaleKeys[iKey].dwTime - pAnimationCur->m_pScaleKeys[iKey-1].dwTime`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L948) **binary_expression** `dxTime < dwUnitKey`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L948) **if_statement** `if ( dxTime < dwUnitKey )`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L949) **assignment_expression** `dwUnitKey = dxTime`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L952) **assignment_expression** `pFileScaleKey += 1`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L955) **assignment_expression** `dwEndTime = pAnimationCur->m_pScaleKeys[cKeys-1].dwTime`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L955) **binary_expression** `cKeys-1`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L959) **binary_expression** `dwKeyType == 2`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L959) **if_statement** `if (dwKeyType == 2)`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L961) **binary_expression** `pAnimationCur->m_pPositionKeys != NULL`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L961) **if_statement** `if (pAnimationCur->m_pPositionKeys != NULL)`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L963) **assignment_expression** `hr = E_INVALIDARG`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L964) **goto_statement** `goto e_Exit;`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L969) **assignment_expression** `pAnimationCur->m_pPositionKeys = new SPositionKey[cKeys]`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L969) **new_expression** `new SPositionKey[cKeys]`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L970) **binary_expression** `pAnimationCur->m_pPositionKeys == NULL`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L970) **if_statement** `if (pAnimationCur->m_pPositionKeys == NULL)`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L972) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L973) **goto_statement** `goto e_Exit;`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L977) **assignment_expression** `pAnimationCur->m_cPositionKeys = cKeys`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L981) **assignment_expression** `pFilePosKey = (SPositionKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L981) **binary_expression** `pData + (sizeof(DWORD) * 2)`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L981) **binary_expression** `sizeof(DWORD) * 2`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L981) **cast_expression** `(SPositionKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L981) **sizeof_expression** `sizeof(DWORD)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L982) **assignment_expression** `iKey = 0`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L982) **binary_expression** `iKey < cKeys`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L982) **for_statement** `for (iKey = 0;iKey < cKeys; iKey++)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L982) **update_expression** `iKey++`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L985) **assignment_expression** `pAnimationCur->m_pPositionKeys[iKey].dwTime = pFilePosKey->dwTime`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L987) **assignment_expression** `pAnimationCur->m_pPositionKeys[iKey].vPos = pFilePosKey->vPos`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L989) **binary_expression** `iKey!=0`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L989) **if_statement** `if ( iKey!=0 )`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L991) **binary_expression** `iKey-1`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L991) **binary_expression** `pAnimationCur->m_pPositionKeys[iKey].dwTime - pAnimationCur->m_pPositionKeys[iKey-1].dwTime`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L991) **init_declarator** `dxTime = pAnimationCur->m_pPositionKeys[iKey].dwTime - pAnimationCur->m_pPositionKeys[iKey-1].dwTime`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L992) **binary_expression** `dxTime < dwUnitKey`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L992) **if_statement** `if ( dxTime < dwUnitKey )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L993) **assignment_expression** `dwUnitKey = dxTime`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L996) **assignment_expression** `pFilePosKey += 1`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L999) **assignment_expression** `dwEndTime = pAnimationCur->m_pPositionKeys[cKeys-1].dwTime`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L999) **binary_expression** `cKeys-1`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1003) **binary_expression** `dwKeyType == 4`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1003) **if_statement** `if (dwKeyType == 4)`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1005) **binary_expression** `pAnimationCur->m_pMatrixKeys!=NULL`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1005) **if_statement** `if ( pAnimationCur->m_pMatrixKeys!=NULL )`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1007) **assignment_expression** `hr = E_INVALIDARG`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1008) **goto_statement** `goto e_Exit;`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1013) **assignment_expression** `pAnimationCur->m_pMatrixKeys = new SMatrixKey[cKeys]`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1013) **new_expression** `new SMatrixKey[cKeys]`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1014) **binary_expression** `pAnimationCur->m_pMatrixKeys == NULL`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1014) **if_statement** `if (pAnimationCur->m_pMatrixKeys == NULL)`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1016) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1017) **goto_statement** `goto e_Exit;`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1021) **assignment_expression** `pAnimationCur->m_cMatrixKeys = cKeys`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1025) **assignment_expression** `pFileMatrixKey = (SMatrixKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1025) **binary_expression** `pData + (sizeof(DWORD) * 2)`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1025) **binary_expression** `sizeof(DWORD) * 2`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1025) **cast_expression** `(SMatrixKeyXFile*)(pData + (sizeof(DWORD) * 2))`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1025) **sizeof_expression** `sizeof(DWORD)`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1026) **assignment_expression** `iKey = 0`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1026) **binary_expression** `iKey < cKeys`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1026) **for_statement** `for (iKey = 0;iKey < cKeys; iKey++)`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1026) **update_expression** `iKey++`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1029) **assignment_expression** `pAnimationCur->m_pMatrixKeys[iKey].dwTime = pFileMatrixKey->dwTime`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1031) **assignment_expression** `pAnimationCur->m_pMatrixKeys[iKey].mat = pFileMatrixKey->mat`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1033) **binary_expression** `iKey!=0`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1033) **if_statement** `if ( iKey!=0 )`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1035) **binary_expression** `iKey-1`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1035) **binary_expression** `pAnimationCur->m_pMatrixKeys[iKey].dwTime - pAnimationCur->m_pMatrixKeys[iKey-1].dwTime`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1035) **init_declarator** `dwTime = pAnimationCur->m_pMatrixKeys[iKey].dwTime - pAnimationCur->m_pMatrixKeys[iKey-1].dwTime`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1036) **binary_expression** `dwTime < dwUnitKey`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1036) **if_statement** `if ( dwTime < dwUnitKey )`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1037) **assignment_expression** `dwUnitKey = dwTime`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1040) **assignment_expression** `pFileMatrixKey += 1`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1044) **assignment_expression** `pAnimationCur->m_fDivFullTime = 1.f/pAnimationCur->m_pMatrixKeys[cKeys-1].dwTime`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1044) **binary_expression** `1.f/pAnimationCur->m_pMatrixKeys[cKeys-1].dwTime`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1044) **binary_expression** `cKeys-1`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1045) **assignment_expression** `pAnimationCur->m_fMatrixKeys = (float)pAnimationCur->m_cMatrixKeys`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1045) **cast_expression** `(float)pAnimationCur->m_cMatrixKeys`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1047) **assignment_expression** `dwEndTime = pAnimationCur->m_pMatrixKeys[cKeys-1].dwTime`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1047) **binary_expression** `cKeys-1`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1050) **call_expression** `pAnimationCur->ConvertMatToQuat()`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1054) **assignment_expression** `hr = E_INVALIDARG`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1055) **goto_statement** `goto e_Exit;`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1058) **assignment_expression** `m_dwETimeOrig = dwEndTime`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1059) **assignment_expression** `m_UNITTIME = dwUnitKey`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1061) **binary_expression** `m_dwETime>m_dwETimeOrig`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1061) **binary_expression** `m_dwFlag&ACF_NEWINFO`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1061) **binary_expression** `m_dwFlag&ACF_NEWINFO \|\| m_dwETime>m_dwETimeOrig`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1061) **if_statement** `if ( m_dwFlag&ACF_NEWINFO \|\| m_dwETime>m_dwETimeOrig )`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1063) **assignment_expression** `m_dwETime = m_dwETimeOrig`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1064) **assignment_expression** `m_dwSTime = m_dwETime`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1064) **binary_expression** `m_dwSTime > m_dwETime`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1064) **if_statement** `if ( m_dwSTime > m_dwETime )`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1068) **call_expression** `GXRELEASE(pxofobjChild)`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1072) **call_expression** `GXRELEASE(pxofChild)`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1076) **switch_statement** `switch( pAnimationCur->pBoneToAnimate->m_emBody )`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1078) **case_statement** `case EMBODY_DEFAULT`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1079) **call_expression** `m_listAnimation.push_back ( pAnimationCur )`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1080) **break_statement** `break;`
- [L1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1081) **case_statement** `case EMBODY_UPBODY`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1082) **call_expression** `m_listAniUPBODY.push_back ( pAnimationCur )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1083) **break_statement** `break;`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1087) **call_expression** `GXRELEASE(pxofobjChild)`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1088) **call_expression** `GXRELEASE(pxofChild)`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1089) **call_expression** `GXRELEASE(pxofobjChildRef)`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1090) **return_statement** `return hr;`


### SAnimContainer::LoadAnimationSet — [L1095–1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1095-L1134)

`HRESULT SAnimContainer::LoadAnimationSet ( LPDIRECTXFILEDATA pxofobjCur )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1098) **init_declarator** `hr = S_OK`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1099) **init_declarator** `pxofobjChild = NULL`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1100) **init_declarator** `pxofChild = NULL`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1106) **call_expression** `SUCCEEDED(pxofobjCur->GetNextObject(&pxofChild))`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1106) **call_expression** `pxofobjCur->GetNextObject(&pxofChild)`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1106) **while_statement** `while (SUCCEEDED(pxofobjCur->GetNextObject(&pxofChild)))`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1109) **assignment_expression** `hr = pxofChild->QueryInterface ( IID_IDirectXFileData, (LPVOID *)&pxofobjChild )`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1109) **call_expression** `pxofChild->QueryInterface ( IID_IDirectXFileData, (LPVOID *)&pxofobjChild )`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1109) **cast_expression** `(LPVOID *)&pxofobjChild`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1111) **call_expression** `SUCCEEDED(hr)`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1111) **if_statement** `if (SUCCEEDED(hr))`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1113) **assignment_expression** `hr = pxofobjChild->GetType(&type)`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1113) **call_expression** `pxofobjChild->GetType(&type)`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1114) **call_expression** `FAILED(hr)`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1114) **if_statement** `if (FAILED(hr))`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1115) **goto_statement** `goto e_Exit;`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1117) **binary_expression** `TID_D3DRMAnimation == *type`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1117) **if_statement** `if( TID_D3DRMAnimation == *type )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1119) **assignment_expression** `hr = LoadAnimation ( pxofobjChild )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1119) **call_expression** `LoadAnimation ( pxofobjChild )`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1120) **call_expression** `FAILED(hr)`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1120) **if_statement** `if (FAILED(hr))`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1121) **goto_statement** `goto e_Exit;`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1124) **call_expression** `GXRELEASE(pxofobjChild)`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1127) **call_expression** `GXRELEASE(pxofChild)`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1131) **call_expression** `GXRELEASE(pxofobjChild)`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1132) **call_expression** `GXRELEASE(pxofChild)`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1133) **return_statement** `return hr;`


### SAnimContainer::IsValidateANI — [L1136–1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1136-L1149)

`BOOL SAnimContainer::IsValidateANI()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1138) **if_statement** `if ( !m_pSkeleton )`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1138) **return_statement** `return FALSE;`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1138) **unary_expression** `!m_pSkeleton`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1140) **if_statement** `if ( !m_bLOAD ) // 로드 요청을 안 했다면 요청을 한다.`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1140) **unary_expression** `!m_bLOAD`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1142) **assignment_expression** `m_bLOAD = true`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1143) **call_expression** `DxSkinAniMan::GetInstance()`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1143) **call_expression** `DxSkinAniMan::GetInstance().AddBinFIleLoad ( m_szName, m_pSkeleton )`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1144) **return_statement** `return FALSE;`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp#L1147) **if_statement** `if( m_bVALID )`
