# RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp — part 1

[Back to file index](DxAttBoneRender.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L2) `DxAttBoneRender.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxAttBoneRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L4) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L6) `DxSkinMeshMan.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L7) `DxSkinDefine.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinDefine.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L8) `../DxCommon/DxInputDevice.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L9) `../G-Logic/GLPeriod.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L10) `../DxOctree/DxLandMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L11) `../DxCommon/DxLightMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxLightMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L12) `../DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L13) `../DxCommon/DxDynamicVB.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxDynamicVB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L14) `../DxCommon/EDITMESHS.h` — relative-casefold: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L15) `../DxCommon/COLLISION.h` — relative-casefold: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)


## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L19-L20) **preproc_def** `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L22) **declaration** `DWORD DxAttBoneRender::g_dwLOD = 0;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L23) **declaration** `DWORD DxAttBoneRender::g_dwHIGHDRAW_NUM = 0;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L25) **declaration** `extern BOOL g_bOBJECT100;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L26) **declaration** `extern TSTRING g_strPICK_BONE;`


## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L18) `#ifdef _DEBUG`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L19) `#define new DEBUG_NEW`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L20) `#endif`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L388) `#ifdef USE_SKINMESH_LOD`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L436) `#endif`


## Function list
- [L28–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L28-L36) `DxAttBoneRender::DxAttBoneRender(void) : m_fScale(1.0f), m_fScaleOrig(1.0f), m_fHeight(20.f), m_bWorldObj(FALSE), m_dwVertexNUM(0)` → [`DxAttBoneRender`](../../../symbols/4d.md#sym-4d1a08d1bd4d719f2928d6f126758566196247b4)
- [L38–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L38-L40) `DxAttBoneRender::~DxAttBoneRender(void)` → [`~DxAttBoneRender`](../../../symbols/f7.md#sym-f7fde66a5ab0f36d015b6e3ca53dac1e125e782c)
- [L42–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L42-L61) `HRESULT DxAttBoneRender::ClearAll ()` → [`ClearAll`](../../../symbols/d8.md#sym-d8b49800c6b846b28cc7fc99640f3a5d732d43b1)
- [L63–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L63-L114) `HRESULT DxAttBoneRender::SetPiece ( const TCHAR* szFile, LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwFlag, int nLevel, bool bCharacterData /*= FALSE*/ )` → [`SetPiece`](../../../symbols/55.md#sym-55fc0fd4486560dcb3cf80ca147f1f27157d690f)
- [L116–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L116-L123) `HRESULT DxAttBoneRender::SetPieceGrindLevel ( int nIndex, int nLevel )` → [`SetPieceGrindLevel`](../../../symbols/e3.md#sym-e32329b36c55e0a0cde61cd917b2097df9a7ddb1)
- [L125–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L125-L140) `void DxAttBoneRender::SetHairColor( WORD wColor )` → [`SetHairColor`](../../../symbols/e2.md#sym-e2a6339dda86c4ea756f7e588f8765c728bfbffe)
- [L142–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L142-L155) `WORD DxAttBoneRender::GetHairColor()` → [`GetHairColor`](../../../symbols/5c.md#sym-5c0362a58efb54716c54fc8bd56483a41f3ea648)
- [L157–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L157-L182) `void DxAttBoneRender::SetColor1( int nIndex, WORD wColor )` → [`SetColor1`](../../../symbols/54.md#sym-540d7f2e99d9849f24acb05033b3eb7e7c7b73fd)
- [L184–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L184-L209) `void DxAttBoneRender::SetColor2( int nIndex, WORD wColor )` → [`SetColor2`](../../../symbols/e4.md#sym-e4d8ed451557d9601e209985a57df9810ba8c9e9)
- [L211–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L211-L228) `WORD DxAttBoneRender::GetColor1( int nIndex )` → [`GetColor1`](../../../symbols/36.md#sym-362011db29a42be456c44745a63273cba1e819b5)
- [L230–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L230-L247) `WORD DxAttBoneRender::GetColor2( int nIndex )` → [`GetColor2`](../../../symbols/d3.md#sym-d3ecab243ef60d5d74844db0de3bbfe4a694c37c)
- [L249–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L249-L257) `void DxAttBoneRender::ResetPiece ( int i )` → [`ResetPiece`](../../../symbols/44.md#sym-445bf78a2eff0206c7aabcd8ccddc773ce74e1b0)
- [L259–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L259-L262) `void DxAttBoneRender::SetPartRend ( EMPIECECHAR emPIECE, BOOL bRender )` → [`SetPartRend`](../../../symbols/86.md#sym-868d2ac8d776d9752235c69c14716011b066c21c)
- [L264–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L264-L326) `void DxAttBoneRender::SetCharData ( DxAttBoneData* pCharData, LPDIRECT3DDEVICEQ pd3dDevice, bool bCharacterData /*= FALSE*/ )` → [`SetCharData`](../../../symbols/e5.md#sym-e54137d55745ef389a6e39ee00e629a703eab780)
- [L328–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L328-L333) `void DxAttBoneRender::SetRadiusHeight( DxAttBoneData* pCharData )` → [`SetRadiusHeight`](../../../symbols/39.md#sym-397c08bc013ffea3de76f09b3d4d3fd60fd72128)
- [L335–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L335-L343) `void DxAttBoneRender::CollectVertexNUM()` → [`CollectVertexNUM`](../../../symbols/95.md#sym-9505c9c876e114f8e749d9eb05bdffcee7a3a698)
- [L345–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L345-L347) `void DxAttBoneRender::AvailableVB_InitVB()` → [`AvailableVB_InitVB`](../../../symbols/b8.md#sym-b81efa1c195c6a191af8886d126ca0150dae907e)
- [L349–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L349-L374) `HRESULT DxAttBoneRender::FrameMove ( const float fTime, const float fElapsedTime, const BOOL bContinue, const BOOL bFreeze, const BOOL bAttackMode )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L376–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L376-L591) `HRESULT DxAttBoneRender::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matRot, const BOOL bShadow, const BOOL bEff, const BOOL bReverse )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L593–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L593-L685) `HRESULT DxAttBoneRender::RenderSKIN( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matLocalRot )` → [`RenderSKIN`](../../../symbols/42.md#sym-42f2319e4d62ccedd25b2543107e832ae42329a1)
- [L687–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L687-L707) `HRESULT DxAttBoneRender::RenderShadow( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matRot, const BOOL bDay )` → [`RenderShadow`](../../../symbols/db.md#sym-db506d1a66d0a71779d60b24885a4e9c7f0d7504)
- [L709–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L709-L736) `HRESULT DxAttBoneRender::RenderReflect( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matRot )` → [`RenderReflect`](../../../symbols/15.md#sym-1552fc03855191da16e277fb4d54e948b4da8186)
- [L738–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L738-L772) `void DxAttBoneRender::RenderBone( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderBone`](../../../symbols/46.md#sym-462763548a1955bec05cc3d42a8b69fd87c4e188)
- [L774–777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L774-L777) `HRESULT DxAttBoneRender::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L779–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L779-L789) `HRESULT DxAttBoneRender::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L791–801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L791-L801) `HRESULT DxAttBoneRender::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L803–813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L803-L813) `HRESULT DxAttBoneRender::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L815–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L815-L818) `void DxAttBoneRender::CreateEff( DxEffKeepDataMain* pEff )` → [`CreateEff`](../../../symbols/01.md#sym-01801b892b4adcb2f5e3d0eb4b1351a9212561ad)
- [L820–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L820-L822) `void DxAttBoneRender::DeleteEff( DxEffKeepDataMain* pEff )` → [`DeleteEff`](../../../symbols/47.md#sym-47bfbd75760e45138b9f112465a54808a29fc606)
- [L824–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L824-L827) `void DxAttBoneRender::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)


### DxAttBoneRender::DxAttBoneRender — [L28–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L28-L36)

`DxAttBoneRender::DxAttBoneRender(void) : m_fScale(1.0f), m_fScaleOrig(1.0f), m_fHeight(20.f), m_bWorldObj(FALSE), m_dwVertexNUM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L35) **call_expression** `memset( m_szFileName, 0, FILE_LENGTH )`


### DxAttBoneRender::~DxAttBoneRender — [L38–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L38-L40)

`DxAttBoneRender::~DxAttBoneRender(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxAttBoneRender::ClearAll — [L42–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L42-L61)

`HRESULT DxAttBoneRender::ClearAll ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L44) **assignment_expression** `m_fScale = 1.0f`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L45) **assignment_expression** `m_fScaleOrig = 1.0f`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L46) **assignment_expression** `m_bWorldObj = FALSE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L48) **call_expression** `m_EffAniPlayer.RemoveAllEff()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L50) **binary_expression** `i<PIECE_SIZE`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L50) **for_statement** `for ( int i=0; i<PIECE_SIZE; ++i )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L50) **init_declarator** `i=0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L50) **update_expression** `++i`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L52) **call_expression** `m_PartArray[i].GetFileName()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L52) **if_statement** `if ( m_PartArray[i].GetFileName() )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L54) **call_expression** `m_PartArray[i].ReSetPart ()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L58) **call_expression** `DxSkinAniControl::ClearAll ()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L60) **return_statement** `return S_OK;`


### DxAttBoneRender::SetPiece — [L63–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L63-L114)

`HRESULT DxAttBoneRender::SetPiece ( const TCHAR* szFile, LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwFlag, int nLevel, bool bCharacterData /*= FALSE*/ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L65) **binary_expression** `dwFlag&FG_MUSTNEWLOAD`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L65) **if_statement** `if ( dwFlag&FG_MUSTNEWLOAD )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L67) **binary_expression** `i<PIECE_SIZE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L67) **for_statement** `for ( int i=0; i<PIECE_SIZE; ++i )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L67) **init_declarator** `i=0`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L67) **update_expression** `++i`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L69) **call_expression** `m_PartArray[i].GetFileName()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L69) **if_statement** `if ( m_PartArray[i].GetFileName() )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L71) **call_expression** `_tcscmp(m_PartArray[i].GetFileName(),szFile)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L71) **call_expression** `m_PartArray[i].GetFileName()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L71) **if_statement** `if ( !_tcscmp(m_PartArray[i].GetFileName(),szFile) )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L71) **unary_expression** `!_tcscmp(m_PartArray[i].GetFileName(),szFile)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L73) **call_expression** `m_PartArray[i].ReSetPart ()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L78) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L78) **call_expression** `DxSkinPieceContainer::GetInstance().DeletePiece ( szFile )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L81) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L81) **call_expression** `DxSkinPieceContainer::GetInstance().LoadPiece( szFile, pd3dDevice, TRUE )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L81) **init_declarator** `* pSkinPiece = DxSkinPieceContainer::GetInstance().LoadPiece( szFile, pd3dDevice, TRUE )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L82) **if_statement** `if ( !pSkinPiece )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L82) **return_statement** `return E_FAIL;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L82) **unary_expression** `!pSkinPiece`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L84) **binary_expression** `dwFlag&FG_BONEFILE_CHECK`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L84) **if_statement** `if ( dwFlag&FG_BONEFILE_CHECK )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L86) **call_expression** `_tcscmp(pSkinPiece->m_szSkeleton,m_strSkeleton.c_str())`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L86) **call_expression** `m_strSkeleton.c_str()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L86) **if_statement** `if ( _tcscmp(pSkinPiece->m_szSkeleton,m_strSkeleton.c_str()) )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L86) **return_statement** `return E_DIFFERENT_BONEFILE;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L89) **call_expression** `m_PartArray[pSkinPiece->m_emType].GetFileName()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L89) **if_statement** `if ( m_PartArray[pSkinPiece->m_emType].GetFileName() )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L91) **call_expression** `m_PartArray[pSkinPiece->m_emType].ReSetPart ()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L94) **binary_expression** `pSkinPiece->m_emType == PIECE_HAIR`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L94) **if_statement** `if( pSkinPiece->m_emType == PIECE_HAIR )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L96) **call_expression** `m_PartArray[PIECE_HEADGEAR].GetFileName()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L96) **if_statement** `if( m_PartArray[PIECE_HEADGEAR].GetFileName() )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L98) **call_expression** `m_PartArray[PIECE_HEADGEAR].ReSetPart ()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L100) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L100) **call_expression** `DxSkinPieceContainer::GetInstance().LoadPiece( m_PartArray[PIECE_HEADGEAR].GetFileName(), pd3dDevice, TRUE )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L100) **call_expression** `m_PartArray[PIECE_HEADGEAR].GetFileName()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L100) **init_declarator** `* pSkinPieceHG = DxSkinPieceContainer::GetInstance().LoadPiece( m_PartArray[PIECE_HEADGEAR].GetFileName(), pd3dDevice, TRUE )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L101) **goto_statement** `goto _RETURN;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L101) **if_statement** `if ( !pSkinPieceHG )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L101) **unary_expression** `!pSkinPieceHG`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L102) **call_expression** `m_PartArray[PIECE_HEADGEAR].SetPart( pSkinPieceHG, pd3dDevice, bCharacterData )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L108) **call_expression** `m_PartArray[pSkinPiece->m_emType].SetPart ( pSkinPiece, pd3dDevice, bCharacterData )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L109) **call_expression** `m_PartArray[pSkinPiece->m_emType].SetGrindLevel( nLevel )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L111) **call_expression** `CollectVertexNUM()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L113) **return_statement** `return S_OK;`


### DxAttBoneRender::SetPieceGrindLevel — [L116–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L116-L123)

`HRESULT DxAttBoneRender::SetPieceGrindLevel ( int nIndex, int nLevel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L118) **binary_expression** `PIECE_SIZE >= nIndex`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L118) **if_statement** `if ( PIECE_SIZE >= nIndex )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L118) **return_statement** `return E_FAIL;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L120) **call_expression** `m_PartArray[nIndex].SetGrindLevel(nLevel)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L122) **return_statement** `return S_OK;`


### DxAttBoneRender::SetHairColor — [L125–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L125-L140)

`void DxAttBoneRender::SetHairColor( WORD wColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L128) **assignment_expression** `wR = wColor >> 10`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L128) **binary_expression** `wColor >> 10`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L129) **assignment_expression** `wG = wColor >> 5`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L129) **binary_expression** `wColor >> 5`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L130) **assignment_expression** `wG = wG&0x1f`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L130) **binary_expression** `wG&0x1f`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L131) **assignment_expression** `wB = wColor&0x1f`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L131) **binary_expression** `wColor&0x1f`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L133) **assignment_expression** `wR = (WORD)( wR * 8.225806f )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L133) **binary_expression** `wR * 8.225806f`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L133) **call_expression** `(WORD)( wR * 8.225806f )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L134) **assignment_expression** `wG = (WORD)( wG * 8.225806f )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L134) **binary_expression** `wG * 8.225806f`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L134) **call_expression** `(WORD)( wG * 8.225806f )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L135) **assignment_expression** `wB = (WORD)( wB * 8.225806f )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L135) **binary_expression** `wB * 8.225806f`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L135) **call_expression** `(WORD)( wB * 8.225806f )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L137) **binary_expression** `0xff000000 + (wR<<16)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L137) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L137) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L137) **binary_expression** `wG<<8`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L137) **binary_expression** `wR<<16`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L137) **init_declarator** `dwColor = 0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L139) **call_expression** `m_PartArray[PIECE_HAIR].SetHairColor( dwColor )`


### DxAttBoneRender::GetHairColor — [L142–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L142-L155)

`WORD DxAttBoneRender::GetHairColor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L144) **call_expression** `m_PartArray[PIECE_HAIR].GetHairColor()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L144) **init_declarator** `dwColor = m_PartArray[PIECE_HAIR].GetHairColor()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L147) **assignment_expression** `wR = (WORD)((dwColor&0xff0000)>>16)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L147) **binary_expression** `(dwColor&0xff0000)>>16`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L147) **binary_expression** `dwColor&0xff0000`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L147) **call_expression** `(WORD)((dwColor&0xff0000)>>16)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L148) **assignment_expression** `wG = (WORD)((dwColor&0xff00)>>8)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L148) **binary_expression** `(dwColor&0xff00)>>8`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L148) **binary_expression** `dwColor&0xff00`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L148) **call_expression** `(WORD)((dwColor&0xff00)>>8)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L149) **assignment_expression** `wB = (WORD)(dwColor&0xff)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L149) **binary_expression** `dwColor&0xff`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L149) **call_expression** `(WORD)(dwColor&0xff)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L151) **assignment_expression** `wR = wR >> 3`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L151) **binary_expression** `wR >> 3`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L152) **assignment_expression** `wG = wG >> 3`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L152) **binary_expression** `wG >> 3`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L153) **assignment_expression** `wB = wB >> 3`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L153) **binary_expression** `wB >> 3`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L154) **binary_expression** `(wR<<10) + (wG<<5)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L154) **binary_expression** `(wR<<10) + (wG<<5) + wB`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L154) **binary_expression** `wG<<5`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L154) **binary_expression** `wR<<10`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L154) **return_statement** `return (wR<<10) + (wG<<5) + wB;`


### DxAttBoneRender::SetColor1 — [L157–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L157-L182)

`void DxAttBoneRender::SetColor1( int nIndex, WORD wColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L160) **assignment_expression** `wR = wColor >> 10`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L160) **binary_expression** `wColor >> 10`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L161) **assignment_expression** `wG = wColor >> 5`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L161) **binary_expression** `wColor >> 5`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L162) **assignment_expression** `wG = wG&0x1f`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L162) **binary_expression** `wG&0x1f`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L163) **assignment_expression** `wB = wColor&0x1f`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L163) **binary_expression** `wColor&0x1f`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L165) **assignment_expression** `wR = (WORD)( wR * 8.225806f )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L165) **binary_expression** `wR * 8.225806f`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L165) **call_expression** `(WORD)( wR * 8.225806f )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L166) **assignment_expression** `wG = (WORD)( wG * 8.225806f )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L166) **binary_expression** `wG * 8.225806f`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L166) **call_expression** `(WORD)( wG * 8.225806f )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L167) **assignment_expression** `wB = (WORD)( wB * 8.225806f )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L167) **binary_expression** `wB * 8.225806f`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L167) **call_expression** `(WORD)( wB * 8.225806f )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L169) **binary_expression** `0xff000000 + (wR<<16)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L169) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L169) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L169) **binary_expression** `wG<<8`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L169) **binary_expression** `wR<<16`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L169) **init_declarator** `dwColor = 0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L171) **binary_expression** `nIndex >= PIECE_SIZE`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L171) **if_statement** `if ( nIndex >= PIECE_SIZE )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L173) **binary_expression** `i<PIECE_SIZE`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L173) **for_statement** `for ( int i=0; i<PIECE_SIZE; ++i )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L173) **init_declarator** `i=0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L173) **update_expression** `++i`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L175) **call_expression** `m_PartArray[i].SetColor1( dwColor )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L180) **call_expression** `m_PartArray[nIndex].SetColor1( dwColor )`


### DxAttBoneRender::SetColor2 — [L184–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L184-L209)

`void DxAttBoneRender::SetColor2( int nIndex, WORD wColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L187) **assignment_expression** `wR = wColor >> 10`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L187) **binary_expression** `wColor >> 10`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L188) **assignment_expression** `wG = wColor >> 5`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L188) **binary_expression** `wColor >> 5`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L189) **assignment_expression** `wG = wG&0x1f`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L189) **binary_expression** `wG&0x1f`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L190) **assignment_expression** `wB = wColor&0x1f`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L190) **binary_expression** `wColor&0x1f`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L192) **assignment_expression** `wR = (WORD)( wR * 8.225806f )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L192) **binary_expression** `wR * 8.225806f`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L192) **call_expression** `(WORD)( wR * 8.225806f )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L193) **assignment_expression** `wG = (WORD)( wG * 8.225806f )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L193) **binary_expression** `wG * 8.225806f`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L193) **call_expression** `(WORD)( wG * 8.225806f )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L194) **assignment_expression** `wB = (WORD)( wB * 8.225806f )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L194) **binary_expression** `wB * 8.225806f`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L194) **call_expression** `(WORD)( wB * 8.225806f )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L196) **binary_expression** `0xff000000 + (wR<<16)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L196) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L196) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L196) **binary_expression** `wG<<8`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L196) **binary_expression** `wR<<16`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L196) **init_declarator** `dwColor = 0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L198) **binary_expression** `nIndex >= PIECE_SIZE`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L198) **if_statement** `if ( nIndex >= PIECE_SIZE )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L200) **binary_expression** `i<PIECE_SIZE`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L200) **for_statement** `for ( int i=0; i<PIECE_SIZE; ++i )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L200) **init_declarator** `i=0`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L200) **update_expression** `++i`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L202) **call_expression** `m_PartArray[i].SetColor2( dwColor )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L207) **call_expression** `m_PartArray[nIndex].SetColor2( dwColor )`


### DxAttBoneRender::GetColor1 — [L211–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L211-L228)

`WORD DxAttBoneRender::GetColor1( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L213) **binary_expression** `nIndex >= PIECE_SIZE`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L213) **if_statement** `if ( nIndex >= PIECE_SIZE )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L213) **return_statement** `return 0;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L215) **call_expression** `m_PartArray[nIndex].GetColor1()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L215) **init_declarator** `dwColor = m_PartArray[nIndex].GetColor1()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L219) **assignment_expression** `wR = (WORD)((dwColor&0xff0000)>>16)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L219) **binary_expression** `(dwColor&0xff0000)>>16`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L219) **binary_expression** `dwColor&0xff0000`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L219) **call_expression** `(WORD)((dwColor&0xff0000)>>16)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L220) **assignment_expression** `wG = (WORD)((dwColor&0xff00)>>8)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L220) **binary_expression** `(dwColor&0xff00)>>8`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L220) **binary_expression** `dwColor&0xff00`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L220) **call_expression** `(WORD)((dwColor&0xff00)>>8)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L221) **assignment_expression** `wB = (WORD)(dwColor&0xff)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L221) **binary_expression** `dwColor&0xff`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L221) **call_expression** `(WORD)(dwColor&0xff)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L224) **assignment_expression** `wR = wR >> 3`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L224) **binary_expression** `wR >> 3`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L225) **assignment_expression** `wG = wG >> 3`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L225) **binary_expression** `wG >> 3`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L226) **assignment_expression** `wB = wB >> 3`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L226) **binary_expression** `wB >> 3`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L227) **binary_expression** `(wR<<10) + (wG<<5)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L227) **binary_expression** `(wR<<10) + (wG<<5) + wB`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L227) **binary_expression** `wG<<5`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L227) **binary_expression** `wR<<10`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L227) **return_statement** `return (wR<<10) + (wG<<5) + wB;`


### DxAttBoneRender::GetColor2 — [L230–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L230-L247)

`WORD DxAttBoneRender::GetColor2( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L232) **binary_expression** `nIndex >= PIECE_SIZE`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L232) **if_statement** `if ( nIndex >= PIECE_SIZE )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L232) **return_statement** `return 0;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L234) **call_expression** `m_PartArray[nIndex].GetColor2()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L234) **init_declarator** `dwColor = m_PartArray[nIndex].GetColor2()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L238) **assignment_expression** `wR = (WORD)((dwColor&0xff0000)>>16)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L238) **binary_expression** `(dwColor&0xff0000)>>16`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L238) **binary_expression** `dwColor&0xff0000`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L238) **call_expression** `(WORD)((dwColor&0xff0000)>>16)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L239) **assignment_expression** `wG = (WORD)((dwColor&0xff00)>>8)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L239) **binary_expression** `(dwColor&0xff00)>>8`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L239) **binary_expression** `dwColor&0xff00`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L239) **call_expression** `(WORD)((dwColor&0xff00)>>8)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L240) **assignment_expression** `wB = (WORD)(dwColor&0xff)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L240) **binary_expression** `dwColor&0xff`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L240) **call_expression** `(WORD)(dwColor&0xff)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L243) **assignment_expression** `wR = wR >> 3`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L243) **binary_expression** `wR >> 3`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L244) **assignment_expression** `wG = wG >> 3`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L244) **binary_expression** `wG >> 3`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L245) **assignment_expression** `wB = wB >> 3`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L245) **binary_expression** `wB >> 3`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L246) **binary_expression** `(wR<<10) + (wG<<5)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L246) **binary_expression** `(wR<<10) + (wG<<5) + wB`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L246) **binary_expression** `wG<<5`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L246) **binary_expression** `wR<<10`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L246) **return_statement** `return (wR<<10) + (wG<<5) + wB;`


### DxAttBoneRender::ResetPiece — [L249–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L249-L257)

`void DxAttBoneRender::ResetPiece ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L251) **binary_expression** `i<PIECE_SIZE`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L251) **call_expression** `GASSERT(i<PIECE_SIZE)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L253) **call_expression** `m_PartArray[i].GetFileName()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L253) **if_statement** `if ( m_PartArray[i].GetFileName() )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L255) **call_expression** `m_PartArray[i].ReSetPart ()`


### DxAttBoneRender::SetPartRend — [L259–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L259-L262)

`void DxAttBoneRender::SetPartRend ( EMPIECECHAR emPIECE, BOOL bRender )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L261) **call_expression** `m_PartArray[emPIECE].SetRender ( bRender )`


### DxAttBoneRender::SetCharData — [L264–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L264-L326)

`void DxAttBoneRender::SetCharData ( DxAttBoneData* pCharData, LPDIRECT3DDEVICEQ pd3dDevice, bool bCharacterData /*= FALSE*/ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L266) **call_expression** `StringCchCopy( m_szFileName, FILE_LENGTH, pCharData->GetFileName() )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L266) **call_expression** `pCharData->GetFileName()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L268) **call_expression** `m_EffAniPlayer.InitDeviceObjects ( pd3dDevice )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L270) **call_expression** `DxSkinAniControl::GETCURMTYPE()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L270) **init_declarator** `MType = DxSkinAniControl::GETCURMTYPE()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L271) **call_expression** `DxSkinAniControl::GETCURSTYPE()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L271) **init_declarator** `SType = DxSkinAniControl::GETCURSTYPE()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L272) **assignment_expression** `MType = AN_GUARD_N`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L272) **binary_expression** `MType == AN_NONE`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L272) **if_statement** `if ( MType == AN_NONE )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L274) **call_expression** `DxSkinAniControl::ClearAll ()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L276) **call_expression** `DxSkinAniControl::GETCURTIME()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L276) **init_declarator** `fCurTime = DxSkinAniControl::GETCURTIME()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L278) **assignment_expression** `m_fScale = pCharData->m_fScale`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L279) **assignment_expression** `m_fScaleOrig = pCharData->m_fScale`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L280) **assignment_expression** `m_vMax = pCharData->m_vMax`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L281) **assignment_expression** `m_vMin = pCharData->m_vMin`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L282) **assignment_expression** `m_fHeight = pCharData->m_fHeight`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L283) **assignment_expression** `m_bWorldObj = pCharData->m_bWorldObj`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L285) **binary_expression** `i<PIECE_SIZE`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L285) **for_statement** `for ( int i=0; i<PIECE_SIZE; ++i )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L285) **init_declarator** `i=0`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L285) **update_expression** `++i`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L287) **call_expression** `pCharData->GetPiece(i)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L287) **if_statement** `if ( pCharData->GetPiece(i) )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L289) **call_expression** `m_PartArray[i].SetPart ( pCharData->GetPiece(i), pd3dDevice, bCharacterData )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L289) **call_expression** `pCharData->GetPiece(i)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L293) **call_expression** `m_PartArray[i].ReSetPart ()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L297) **assignment_expression** `m_strSkeleton = pCharData->GetSkeletonName()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L297) **call_expression** `pCharData->GetSkeletonName()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L298) **assignment_expression** `m_pSkeleton = DxBoneCollector::GetInstance().Load ( m_strSkeleton.c_str(), pd3dDevice )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L298) **call_expression** `DxBoneCollector::GetInstance()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L298) **call_expression** `DxBoneCollector::GetInstance().Load ( m_strSkeleton.c_str(), pd3dDevice )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L298) **call_expression** `m_strSkeleton.c_str()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L300) **call_expression** `pCharData->GetAniList ()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L300) **init_declarator** `& vecANI = pCharData->GetAniList ()`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L301) **call_expression** `vecANI.size()`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L301) **init_declarator** `nSize = vecANI.size()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L302) **binary_expression** `n<nSize`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L302) **for_statement** `for ( size_t n=0; n<nSize; ++n )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L302) **init_declarator** `n=0`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L302) **update_expression** `++n`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L304) **call_expression** `DxSkinAniControl::LoadAnimation ( vecANI[n]->pAnimCont->m_szName, pd3dDevice )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L306) **call_expression** `m_EffAniPlayer.CheckCreateEff( vecANI[n]->pAnimCont )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L309) **call_expression** `DxSkinAniControl::ClassifyAnimation ()`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L310) **call_expression** `DxSkinAniControl::SETCURTIME ( fCurTime )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L311) **call_expression** `DxSkinAniControl::SELECTANI ( MType, SType )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L313) **call_expression** `GETCURANIMNODE()`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L313) **if_statement** `if ( !GETCURANIMNODE() )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L313) **unary_expression** `!GETCURANIMNODE()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L315) **call_expression** `DxSkinAniControl::SELECTANI ( AN_PLACID, SType )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L318) **call_expression** `GETCURANIMNODE()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L318) **if_statement** `if ( !GETCURANIMNODE() )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L318) **unary_expression** `!GETCURANIMNODE()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L320) **call_expression** `CDebugSet::ToLogFile ( _T("<string>"), pCharData->GetFileName(), MType, SType )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L320) **call_expression** `_T("<string>")`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L320) **call_expression** `pCharData->GetFileName()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L322) **call_expression** `DEFAULTANI()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L322) **call_expression** `m_vecAnim.size()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L322) **if_statement** `if( m_vecAnim.size() )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L325) **call_expression** `CollectVertexNUM()`


### DxAttBoneRender::SetRadiusHeight — [L328–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L328-L333)

`void DxAttBoneRender::SetRadiusHeight( DxAttBoneData* pCharData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L330) **assignment_expression** `m_vMin = pCharData->m_vMin`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L331) **assignment_expression** `m_vMax = pCharData->m_vMax`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L332) **assignment_expression** `m_fHeight = pCharData->m_fHeight`


### DxAttBoneRender::CollectVertexNUM — [L335–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L335-L343)

`void DxAttBoneRender::CollectVertexNUM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L337) **assignment_expression** `m_dwVertexNUM = 0`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L339) **binary_expression** `i<PIECE_SIZE`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L339) **for_statement** `for( int i=0; i<PIECE_SIZE; ++i )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L339) **init_declarator** `i=0`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L339) **update_expression** `++i`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L341) **assignment_expression** `m_dwVertexNUM += m_PartArray[i].GetVertexNUM()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L341) **call_expression** `m_PartArray[i].GetVertexNUM()`


### DxAttBoneRender::AvailableVB_InitVB — [L345–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L345-L347)

`void DxAttBoneRender::AvailableVB_InitVB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxAttBoneRender::FrameMove — [L349–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L349-L374)

`HRESULT DxAttBoneRender::FrameMove ( const float fTime, const float fElapsedTime, const BOOL bContinue, const BOOL bFreeze, const BOOL bAttackMode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L351) **call_expression** `DxSkinAniControl::GetPrevKeyFrame()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L351) **init_declarator** `nPrevKeyTime = DxSkinAniControl::GetPrevKeyFrame()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L353) **call_expression** `DxSkinAniControl::FrameMove ( 0.0f, bContinue )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L353) **if_statement** `if ( bFreeze )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L354) **call_expression** `DxSkinAniControl::FrameMove ( fElapsedTime, bContinue )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L356) **call_expression** `DxSkinAniControl::SetPrevKeyFrame()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L358) **call_expression** `m_sSkinEffData.Reset()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L360) **binary_expression** `i<PIECE_REV01`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L360) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L360) **init_declarator** `i=0`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L360) **update_expression** `++i`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L362) **call_expression** `GETCURKEYTIME()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L362) **call_expression** `GETCURMTYPE()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L362) **call_expression** `GETCURSTYPE()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L362) **call_expression** `m_PartArray[i].FrameMove ( fTime, fElapsedTime, GETCURMTYPE(), GETCURSTYPE(), GETCURKEYTIME() )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L365) **call_expression** `m_PartArray[PIECE_RHAND].SetAttackMode ( bAttackMode )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L366) **call_expression** `m_PartArray[PIECE_LHAND].SetAttackMode ( bAttackMode )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L368) **call_expression** `DxSkinAniControl::GETCURANIM()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L368) **call_expression** `m_EffAniPlayer.FrameMove ( DxSkinAniControl::GETCURANIM(), fTime, fElapsedTime, m_sSkinEffData )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L369) **call_expression** `DxSkinAniControl::GETCURANIM()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L369) **call_expression** `DxSkinAniControl::GETCURKEYTIME()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L369) **call_expression** `m_EffAniPlayer.CheckCreateEff ( DxSkinAniControl::GETCURANIM(), nPrevKeyTime, DxSkinAniControl::GETCURKEYTIME() )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L371) **call_expression** `m_EffKeepPlayer.FrameMove( fElapsedTime, m_sSkinEffData )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L373) **return_statement** `return S_OK;`


### DxAttBoneRender::Render — [L376–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L376-L591)

`HRESULT DxAttBoneRender::Render ( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matRot, const BOOL bShadow, const BOOL bEff, const BOOL bReverse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L379) **call_expression** `D3DXMatrixIdentity( &matScale )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L380) **assignment_expression** `matScale._11 = m_fScale`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L381) **assignment_expression** `matScale._22 = m_fScale`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L382) **assignment_expression** `matScale._33 = m_fScale`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L383) **call_expression** `D3DXMatrixMultiply( &matLocalRot, &matScale, &matRot )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L385) **call_expression** `DxSkinAniControl::Render ( matLocalRot )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L387) **assignment_expression** `g_dwLOD = 0`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L389) **if_statement** `if( bShadow )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L391) **assignment_expression** `g_dwLOD = 1`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L393) **binary_expression** `g_dwHIGHDRAW_NUM > 10`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L393) **if_statement** `if( g_dwHIGHDRAW_NUM > 10 )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L396) **call_expression** `DxViewPort::GetInstance()`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L396) **call_expression** `DxViewPort::GetInstance().GetFromPt()`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L396) **init_declarator** `& vFromPt = DxViewPort::GetInstance().GetFromPt()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L397) **assignment_expression** `vPos.x = matLocalRot._41`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L398) **assignment_expression** `vPos.y = matLocalRot._42`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L399) **assignment_expression** `vPos.z = matLocalRot._43`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L401) **call_expression** `DxViewPort::GetInstance()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L401) **call_expression** `DxViewPort::GetInstance().GetDistance()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L401) **init_declarator** `fLengthSRC = DxViewPort::GetInstance().GetDistance()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L402) **assignment_expression** `fLengthSRC += 30.f`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L403) **assignment_expression** `fLengthSRC = fLengthSRC*fLengthSRC`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L403) **binary_expression** `fLengthSRC*fLengthSRC`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L405) **binary_expression** `vPos - vFromPt`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L405) **init_declarator** `vDir = vPos - vFromPt`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L406) **binary_expression** `vDir.x*vDir.x`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L406) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L406) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L406) **binary_expression** `vDir.y*vDir.y`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L406) **binary_expression** `vDir.z*vDir.z`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L406) **init_declarator** `fLength = vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L407) **binary_expression** `fLength > fLengthSRC`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L407) **if_statement** `if( fLength > fLengthSRC )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L409) **assignment_expression** `g_dwLOD = 1`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L415) **call_expression** `DxViewPort::GetInstance()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L415) **call_expression** `DxViewPort::GetInstance().GetFromPt()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L415) **init_declarator** `& vFromPt = DxViewPort::GetInstance().GetFromPt()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L416) **assignment_expression** `vPos.x = matLocalRot._41`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L417) **assignment_expression** `vPos.y = matLocalRot._42`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L418) **assignment_expression** `vPos.z = matLocalRot._43`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L420) **call_expression** `DxViewPort::GetInstance()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L420) **call_expression** `DxViewPort::GetInstance().GetDistance()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L420) **init_declarator** `fLengthSRC = DxViewPort::GetInstance().GetDistance()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L421) **assignment_expression** `fLengthSRC += 150.f`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L422) **assignment_expression** `fLengthSRC = fLengthSRC*fLengthSRC`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L422) **binary_expression** `fLengthSRC*fLengthSRC`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L424) **binary_expression** `vPos - vFromPt`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L424) **init_declarator** `vDir = vPos - vFromPt`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L425) **binary_expression** `vDir.x*vDir.x`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L425) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L425) **binary_expression** `vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L425) **binary_expression** `vDir.y*vDir.y`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L425) **binary_expression** `vDir.z*vDir.z`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L425) **init_declarator** `fLength = vDir.x*vDir.x + vDir.y*vDir.y + vDir.z*vDir.z`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L426) **binary_expression** `fLength > fLengthSRC`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L426) **if_statement** `if( fLength > fLengthSRC )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L428) **assignment_expression** `g_dwLOD = 1`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L432) **binary_expression** `g_dwLOD==0`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L432) **if_statement** `if( g_dwLOD==0 )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L434) **update_expression** `++g_dwHIGHDRAW_NUM`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L438) **init_declarator** `nAdd = 0`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L438) **init_declarator** `nEnd = 0`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L438) **init_declarator** `nStart=0`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L440) **if_statement** `if ( bReverse )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L442) **assignment_expression** `nStart = PIECE_REVERSE_RENDER_LAST`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L443) **assignment_expression** `nEnd = -1`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L444) **assignment_expression** `nAdd = -1`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L448) **assignment_expression** `nStart = 0`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L449) **assignment_expression** `nEnd = PIECE_REV01`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L450) **assignment_expression** `nAdd = 1`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L453) **init_declarator** `i = nStart`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L456) **if_statement** `if( m_bWorldObj )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L459) **call_expression** `pd3dDevice->GetRenderState( D3DRS_NORMALIZENORMALS, &dwNormalizeNormals )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L460) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, TRUE )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L462) **call_expression** `AvailableVB_InitVB()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L464) **assignment_expression** `i = nStart`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L465) **binary_expression** `i != nEnd`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L465) **while_statement** `while ( i != nEnd )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L467) **call_expression** `m_PartArray[i].Render ( pd3dDevice, m_pSkeleton, m_sSkinEffData, bShadow, bEff )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L468) **assignment_expression** `i += nAdd`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L471) **assignment_expression** `i = nStart`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L472) **binary_expression** `i != nEnd`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L472) **while_statement** `while ( i != nEnd )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L474) **call_expression** `m_PartArray[i].RenderGhosting ( pd3dDevice, this, matLocalRot )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L475) **assignment_expression** `i += nAdd`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L479) **call_expression** `m_EffAniPlayer.Render ( pd3dDevice, this, matLocalRot )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L481) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, dwNormalizeNormals )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L483) **binary_expression** `i<PIECE_REV01`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L483) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L483) **init_declarator** `i=0`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L483) **update_expression** `++i`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L485) **call_expression** `m_PartArray[i].RenderGlow( pd3dDevice, m_pSkeleton )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L488) **binary_expression** `i<PIECE_REV01`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L488) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L488) **init_declarator** `i=0`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L488) **update_expression** `++i`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L490) **call_expression** `m_PartArray[i].RenderEff( pd3dDevice, m_pSkeleton, m_fScale )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L493) **return_statement** `return S_OK;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L499) **call_expression** `pd3dDevice->GetLight ( 0, &sSrcLight00 )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L501) **assignment_expression** `sDestLight00 = sSrcLight00`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L503) **assignment_expression** `sDestLight00.Ambient.r += sSrcLight00.Diffuse.r * 0.2f`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L503) **binary_expression** `sSrcLight00.Diffuse.r * 0.2f`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L504) **assignment_expression** `sDestLight00.Ambient.g += sSrcLight00.Diffuse.g * 0.2f`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L504) **binary_expression** `sSrcLight00.Diffuse.g * 0.2f`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L505) **assignment_expression** `sDestLight00.Ambient.b += sSrcLight00.Diffuse.b * 0.2f`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L505) **binary_expression** `sSrcLight00.Diffuse.b * 0.2f`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L506) **assignment_expression** `sDestLight00.Ambient.r += sSrcLight00.Ambient.r * 0.2f`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L506) **binary_expression** `sSrcLight00.Ambient.r * 0.2f`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L507) **assignment_expression** `sDestLight00.Ambient.g += sSrcLight00.Ambient.g * 0.2f`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L507) **binary_expression** `sSrcLight00.Ambient.g * 0.2f`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L508) **assignment_expression** `sDestLight00.Ambient.b += sSrcLight00.Ambient.b * 0.2f`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L508) **binary_expression** `sSrcLight00.Ambient.b * 0.2f`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L509) **assignment_expression** `sDestLight00.Diffuse.r = sSrcLight00.Diffuse.r * 0.6f`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L509) **binary_expression** `sSrcLight00.Diffuse.r * 0.6f`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L510) **assignment_expression** `sDestLight00.Diffuse.g = sSrcLight00.Diffuse.g * 0.6f`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L510) **binary_expression** `sSrcLight00.Diffuse.g * 0.6f`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L511) **assignment_expression** `sDestLight00.Diffuse.b = sSrcLight00.Diffuse.b * 0.6f`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L511) **binary_expression** `sSrcLight00.Diffuse.b * 0.6f`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L513) **call_expression** `pd3dDevice->SetLight ( 0, &sDestLight00 )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L515) **call_expression** `pd3dDevice->LightEnable( 1, FALSE )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L516) **call_expression** `pd3dDevice->LightEnable( 2, FALSE )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L517) **call_expression** `pd3dDevice->LightEnable( 3, FALSE )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L518) **call_expression** `pd3dDevice->LightEnable( 4, FALSE )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L519) **call_expression** `pd3dDevice->LightEnable( 5, FALSE )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L520) **call_expression** `pd3dDevice->LightEnable( 6, FALSE )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L521) **call_expression** `pd3dDevice->LightEnable( 7, FALSE )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L523) **init_declarator** `vCharPos( matLocalRot._41, matLocalRot._42, matLocalRot._43 )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L524) **call_expression** `DxLightMan::GetInstance()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L524) **call_expression** `DxLightMan::GetInstance()->SetCharStaticPLight( pd3dDevice, vCharPos )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L525) **call_expression** `DxLightMan::GetInstance()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L525) **call_expression** `DxLightMan::GetInstance()->SetCharDynamicPLight( pd3dDevice, vCharPos )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L528) **call_expression** `pd3dDevice->GetRenderState( D3DRS_FOGENABLE, &dwFogEnable )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L529) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, FALSE )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L533) **call_expression** `pd3dDevice->GetRenderState( D3DRS_NORMALIZENORMALS, &dwNormalizeNormals )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L534) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, TRUE )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L536) **call_expression** `AvailableVB_InitVB()`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L538) **switch_statement** `switch( m_sSkinEffData.m_bNewHeadDRAW )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L540) **case_statement** `case TRUE`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L542) **assignment_expression** `i = nStart`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L543) **binary_expression** `i != nEnd`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L543) **while_statement** `while ( i != nEnd )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L545) **call_expression** `m_PartArray[i].Render( pd3dDevice, m_pSkeleton, m_sSkinEffData, bShadow, bEff )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L546) **assignment_expression** `i += nAdd`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L548) **break_statement** `break;`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L550) **case_statement** `case FALSE`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L551) **assignment_expression** `i = nStart`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L552) **binary_expression** `i != nEnd`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L552) **while_statement** `while ( i != nEnd )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L554) **call_expression** `m_PartArray[i].Render( pd3dDevice, m_pSkeleton, m_sSkinEffData, bShadow, bEff )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L555) **assignment_expression** `i += nAdd`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L557) **break_statement** `break;`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L560) **binary_expression** `i<PIECE_REV01`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L560) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L560) **init_declarator** `i=0`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L560) **update_expression** `++i`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L562) **call_expression** `m_PartArray[i].RenderGhosting ( pd3dDevice, this, matLocalRot )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L564) **call_expression** `m_EffAniPlayer.Render( pd3dDevice, this, matLocalRot )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L565) **call_expression** `m_EffKeepPlayer.Render( pd3dDevice )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L567) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, dwNormalizeNormals )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L570) **binary_expression** `i<PIECE_REV01`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L570) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L570) **init_declarator** `i=0`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L570) **update_expression** `++i`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L572) **call_expression** `m_PartArray[i].RenderGlow( pd3dDevice, m_pSkeleton )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L575) **binary_expression** `i<PIECE_REV01`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L575) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L575) **init_declarator** `i=0`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L575) **update_expression** `++i`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L577) **call_expression** `m_PartArray[i].RenderEff( pd3dDevice, m_pSkeleton, m_fScale )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L580) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, dwFogEnable )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L582) **call_expression** `pd3dDevice->SetLight ( 0, &sSrcLight00 )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L584) **call_expression** `pd3dDevice->LightEnable( 1, FALSE )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L585) **call_expression** `pd3dDevice->LightEnable( 2, FALSE )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L586) **call_expression** `pd3dDevice->LightEnable( 3, FALSE )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L587) **call_expression** `pd3dDevice->LightEnable( 4, FALSE )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L588) **call_expression** `pd3dDevice->LightEnable( 5, FALSE )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L590) **return_statement** `return S_OK;`


### DxAttBoneRender::RenderSKIN — [L593–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L593-L685)

`HRESULT DxAttBoneRender::RenderSKIN( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matLocalRot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L598) **call_expression** `pd3dDevice->GetLight ( 0, &sSrcLight00 )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L600) **assignment_expression** `sDestLight00 = sSrcLight00`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L602) **assignment_expression** `sDestLight00.Ambient.r += sSrcLight00.Diffuse.r * 0.2f`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L602) **binary_expression** `sSrcLight00.Diffuse.r * 0.2f`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L603) **assignment_expression** `sDestLight00.Ambient.g += sSrcLight00.Diffuse.g * 0.2f`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L603) **binary_expression** `sSrcLight00.Diffuse.g * 0.2f`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L604) **assignment_expression** `sDestLight00.Ambient.b += sSrcLight00.Diffuse.b * 0.2f`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L604) **binary_expression** `sSrcLight00.Diffuse.b * 0.2f`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L605) **assignment_expression** `sDestLight00.Ambient.r += sSrcLight00.Ambient.r * 0.2f`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L605) **binary_expression** `sSrcLight00.Ambient.r * 0.2f`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L606) **assignment_expression** `sDestLight00.Ambient.g += sSrcLight00.Ambient.g * 0.2f`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L606) **binary_expression** `sSrcLight00.Ambient.g * 0.2f`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L607) **assignment_expression** `sDestLight00.Ambient.b += sSrcLight00.Ambient.b * 0.2f`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L607) **binary_expression** `sSrcLight00.Ambient.b * 0.2f`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L608) **assignment_expression** `sDestLight00.Diffuse.r = sSrcLight00.Diffuse.r * 0.6f`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L608) **binary_expression** `sSrcLight00.Diffuse.r * 0.6f`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L609) **assignment_expression** `sDestLight00.Diffuse.g = sSrcLight00.Diffuse.g * 0.6f`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L609) **binary_expression** `sSrcLight00.Diffuse.g * 0.6f`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L610) **assignment_expression** `sDestLight00.Diffuse.b = sSrcLight00.Diffuse.b * 0.6f`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L610) **binary_expression** `sSrcLight00.Diffuse.b * 0.6f`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L612) **call_expression** `pd3dDevice->SetLight ( 0, &sDestLight00 )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L614) **call_expression** `pd3dDevice->LightEnable( 1, FALSE )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L615) **call_expression** `pd3dDevice->LightEnable( 2, FALSE )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L616) **call_expression** `pd3dDevice->LightEnable( 3, FALSE )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L617) **call_expression** `pd3dDevice->LightEnable( 4, FALSE )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L618) **call_expression** `pd3dDevice->LightEnable( 5, FALSE )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L619) **call_expression** `pd3dDevice->LightEnable( 6, FALSE )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L620) **call_expression** `pd3dDevice->LightEnable( 7, FALSE )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L622) **init_declarator** `vCharPos( matLocalRot._41, matLocalRot._42, matLocalRot._43 )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L623) **call_expression** `DxLightMan::GetInstance()`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L623) **call_expression** `DxLightMan::GetInstance()->SetCharStaticPLight( pd3dDevice, vCharPos )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L624) **call_expression** `DxLightMan::GetInstance()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L624) **call_expression** `DxLightMan::GetInstance()->SetCharDynamicPLight( pd3dDevice, vCharPos )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L627) **call_expression** `pd3dDevice->GetRenderState( D3DRS_FOGENABLE, &dwFogEnable )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L628) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, FALSE )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L632) **call_expression** `pd3dDevice->GetRenderState( D3DRS_NORMALIZENORMALS, &dwNormalizeNormals )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L633) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, TRUE )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L635) **call_expression** `AvailableVB_InitVB()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L637) **switch_statement** `switch( m_sSkinEffData.m_bNewHeadDRAW )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L639) **case_statement** `case TRUE`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L640) **binary_expression** `i<PIECE_REV01`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L640) **for_statement** `for ( int i=1; i<PIECE_REV01; ++i )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L640) **init_declarator** `i=1`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L640) **update_expression** `++i`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L642) **call_expression** `m_PartArray[i].Render( pd3dDevice, m_pSkeleton, m_sSkinEffData, FALSE, TRUE )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L644) **break_statement** `break;`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L646) **case_statement** `case FALSE`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L647) **binary_expression** `i<PIECE_REV01`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L647) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L647) **init_declarator** `i=0`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L647) **update_expression** `++i`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L649) **call_expression** `m_PartArray[i].Render( pd3dDevice, m_pSkeleton, m_sSkinEffData, FALSE, TRUE )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L651) **break_statement** `break;`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L654) **binary_expression** `i<PIECE_REV01`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L654) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L654) **init_declarator** `i=0`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L654) **update_expression** `++i`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L656) **call_expression** `m_PartArray[i].RenderGhosting ( pd3dDevice, this, matLocalRot )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L658) **call_expression** `m_EffAniPlayer.Render( pd3dDevice, this, matLocalRot )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L659) **call_expression** `m_EffKeepPlayer.Render( pd3dDevice )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L661) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, dwNormalizeNormals )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L664) **binary_expression** `i<PIECE_REV01`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L664) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L664) **init_declarator** `i=0`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L664) **update_expression** `++i`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L666) **call_expression** `m_PartArray[i].RenderGlow( pd3dDevice, m_pSkeleton )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L669) **binary_expression** `i<PIECE_REV01`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L669) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L669) **init_declarator** `i=0`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L669) **update_expression** `++i`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L671) **call_expression** `m_PartArray[i].RenderEff( pd3dDevice, m_pSkeleton, m_fScale )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L674) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, dwFogEnable )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L676) **call_expression** `pd3dDevice->SetLight ( 0, &sSrcLight00 )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L678) **call_expression** `pd3dDevice->LightEnable( 1, FALSE )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L679) **call_expression** `pd3dDevice->LightEnable( 2, FALSE )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L680) **call_expression** `pd3dDevice->LightEnable( 3, FALSE )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L681) **call_expression** `pd3dDevice->LightEnable( 4, FALSE )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L682) **call_expression** `pd3dDevice->LightEnable( 5, FALSE )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L684) **return_statement** `return S_OK;`


### DxAttBoneRender::RenderShadow — [L687–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L687-L707)

`HRESULT DxAttBoneRender::RenderShadow( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matRot, const BOOL bDay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L690) **call_expression** `pd3dDevice->GetRenderState( D3DRS_FOGENABLE, &dwFogEnable )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L691) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, FALSE )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L693) **init_declarator** `fHeight=0.f`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L694) **if_statement** `if( !bDay )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L694) **unary_expression** `!bDay`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L696) **assignment_expression** `fHeight = -matRot._42`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L696) **unary_expression** `-matRot._42`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L699) **binary_expression** `i<PIECE_REV01`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L699) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L699) **init_declarator** `i=0`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L699) **update_expression** `++i`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L701) **call_expression** `m_PartArray[i].RenderShadow( pd3dDevice, m_pSkeleton, fHeight )`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L704) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, dwFogEnable )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L706) **return_statement** `return S_OK;`


### DxAttBoneRender::RenderReflect — [L709–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L709-L736)

`HRESULT DxAttBoneRender::RenderReflect( const LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matRot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L712) **call_expression** `D3DXMatrixIdentity( &matScale )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L713) **assignment_expression** `matScale._11 = m_fScale`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L714) **assignment_expression** `matScale._22 = m_fScale`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L715) **assignment_expression** `matScale._33 = m_fScale`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L716) **call_expression** `D3DXMatrixMultiply( &matLocalRot, &matScale, &matRot )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L718) **call_expression** `DxSkinAniControl::Render ( matLocalRot )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L722) **call_expression** `pd3dDevice->GetRenderState( D3DRS_NORMALIZENORMALS, &dwNormalizeNormals )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L723) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, TRUE )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L724) **call_expression** `pd3dDevice->GetRenderState( D3DRS_FOGENABLE, &dwFogEnable )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L725) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, FALSE )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L727) **binary_expression** `i<PIECE_REV01`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L727) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L727) **init_declarator** `i=0`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L727) **update_expression** `++i`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L729) **call_expression** `m_PartArray[i].Render( pd3dDevice, m_pSkeleton, m_sSkinEffData, FALSE, FALSE )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L732) **call_expression** `pd3dDevice->SetRenderState( D3DRS_NORMALIZENORMALS, dwNormalizeNormals )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L733) **call_expression** `pd3dDevice->SetRenderState( D3DRS_FOGENABLE, dwFogEnable )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L735) **return_statement** `return S_OK;`


### DxAttBoneRender::RenderBone — [L738–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L738-L772)

`void DxAttBoneRender::RenderBone( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L740) **if_statement** `if( !m_pSkeleton )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L740) **return_statement** `return;`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L740) **unary_expression** `!m_pSkeleton`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L742) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZENABLE, FALSE )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L743) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZWRITEENABLE, FALSE )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L745) **call_expression** `m_pSkeleton->EditLineSphere( pd3dDevice )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L747) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZENABLE, TRUE )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L748) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZWRITEENABLE, TRUE )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L750) **binary_expression** `DxInputDevice::GetInstance().GetMouseState(DXMOUSE_LEFT)&DXKEY_UP`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L750) **call_expression** `DxInputDevice::GetInstance()`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L750) **call_expression** `DxInputDevice::GetInstance().GetMouseState(DXMOUSE_LEFT)`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L750) **if_statement** `if( DxInputDevice::GetInstance().GetMouseState(DXMOUSE_LEFT)&DXKEY_UP )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L753) **assignment_expression** `vFromPt = DxViewPort::GetInstance().GetFromPt ()`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L753) **call_expression** `DxViewPort::GetInstance()`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L753) **call_expression** `DxViewPort::GetInstance().GetFromPt ()`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L754) **call_expression** `DxViewPort::GetInstance()`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L754) **call_expression** `DxViewPort::GetInstance().GetMouseTargetPosWnd ( vTargetPt )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L754) **init_declarator** `bTargetted = DxViewPort::GetInstance().GetMouseTargetPosWnd ( vTargetPt )`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L755) **if_statement** `if ( bTargetted )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L757) **binary_expression** `0.006f*DxViewPort::GetInstance().GetDistance()`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L757) **call_expression** `DxViewPort::GetInstance()`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L757) **call_expression** `DxViewPort::GetInstance().GetDistance()`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L757) **call_expression** `m_pSkeleton->IsCollision( vFromPt, vTargetPt, g_strPICK_BONE, 0.006f*DxViewPort::GetInstance().GetDistance() )`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L758) **call_expression** `CDebugSet::ToView( 9, _T("<string>"), g_strPICK_BONE.c_str() )`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L758) **call_expression** `_T("<string>")`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L758) **call_expression** `g_strPICK_BONE.c_str()`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L762) **binary_expression** `m_pSkeleton && !g_bOBJECT100`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L762) **if_statement** `if( m_pSkeleton && !g_bOBJECT100 )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L762) **unary_expression** `!g_bOBJECT100`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L764) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZENABLE, FALSE )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L765) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZWRITEENABLE, FALSE )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L767) **call_expression** `g_strPICK_BONE.c_str()`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L767) **call_expression** `m_pSkeleton->CheckSphere( pd3dDevice, g_strPICK_BONE.c_str() )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L769) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZENABLE, TRUE )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L770) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ZWRITEENABLE, TRUE )`


### DxAttBoneRender::InitDeviceObjects — [L774–777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L774-L777)

`HRESULT DxAttBoneRender::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L776) **return_statement** `return S_OK;`


### DxAttBoneRender::RestoreDeviceObjects — [L779–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L779-L789)

`HRESULT DxAttBoneRender::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L781) **binary_expression** `i<PIECE_REV01`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L781) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L781) **init_declarator** `i=0`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L781) **update_expression** `++i`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L783) **call_expression** `m_PartArray[i].RestoreDeviceObjects ( pd3dDevice )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L786) **call_expression** `m_EffAniPlayer.RestoreDeviceObjects ()`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L788) **return_statement** `return S_OK;`


### DxAttBoneRender::InvalidateDeviceObjects — [L791–801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L791-L801)

`HRESULT DxAttBoneRender::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L793) **binary_expression** `i<PIECE_REV01`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L793) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L793) **init_declarator** `i=0`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L793) **update_expression** `++i`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L795) **call_expression** `m_PartArray[i].InvalidateDeviceObjects ()`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L798) **call_expression** `m_EffAniPlayer.InvalidateDeviceObjects ()`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L800) **return_statement** `return S_OK;`


### DxAttBoneRender::DeleteDeviceObjects — [L803–813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L803-L813)

`HRESULT DxAttBoneRender::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L805) **binary_expression** `i<PIECE_REV01`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L805) **for_statement** `for ( int i=0; i<PIECE_REV01; ++i )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L805) **init_declarator** `i=0`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L805) **update_expression** `++i`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L807) **call_expression** `m_PartArray[i].DeleteDeviceObjects ()`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L810) **call_expression** `m_EffAniPlayer.DeleteDeviceObjects ()`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L812) **return_statement** `return S_OK;`


### DxAttBoneRender::CreateEff — [L815–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L815-L818)

`void DxAttBoneRender::CreateEff( DxEffKeepDataMain* pEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L817) **call_expression** `m_EffKeepPlayer.CreateEff( pEff )`


### DxAttBoneRender::DeleteEff — [L820–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L820-L822)

`void DxAttBoneRender::DeleteEff( DxEffKeepDataMain* pEff )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxAttBoneRender::Reset — [L824–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L824-L827)

`void DxAttBoneRender::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L826) **call_expression** `m_EffKeepPlayer.Reset()`


## Global, member initializer and inline expression evidence
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L22) **init_declarator** `DxAttBoneRender::g_dwLOD = 0`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L23) **init_declarator** `DxAttBoneRender::g_dwHIGHDRAW_NUM = 0`


## Call-name cross-reference candidates
- [`AvailableVB_InitVB`](../../../symbols/b8.md#sym-b81efa1c195c6a191af8886d126ca0150dae907e): [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L462), [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L536), [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L635)
- [`CheckCreateEff`](../../../symbols/26.md#sym-26584d8c5288b0133962844952cdfba4d75d9e9f): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L306), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L369)
- [`CheckSphere`](../../../symbols/b7.md#sym-b72b2e4c5a0d3fbc5599ccf52f4799dd118430ac): [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L767)
- [`ClassifyAnimation`](../../../symbols/91.md#sym-91fefcc560f2d9e05dc99a24fc90f5d6bd4869c0): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L309)
- [`ClearAll`](../../../symbols/d8.md#sym-d8b49800c6b846b28cc7fc99640f3a5d732d43b1): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L58), [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L274)
- [`CollectVertexNUM`](../../../symbols/95.md#sym-9505c9c876e114f8e749d9eb05bdffcee7a3a698): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L111), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L325)
- [`CreateEff`](../../../symbols/01.md#sym-01801b892b4adcb2f5e3d0eb4b1351a9212561ad): [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L817)
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L379), [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L712)
- [`D3DXMatrixMultiply`](../../../symbols/24.md#sym-249bdaa27ba4d76a1094804d2dd509339bb0fc29): [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L383), [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L716)
- [`DEFAULTANI`](../../../symbols/8c.md#sym-8c2158d28990c491cc279e7c7222de81cea513ac): [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L322)
- [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L807), [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp#L810)
