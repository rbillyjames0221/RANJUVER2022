# RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp — part 1

[Back to file index](DxEffectMultiTex.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L6) `../DxCommon/TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L8) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L9) `./DxEffectDefine.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectDefine.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L10) `../DxCommon/Collision.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L11) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L12) `./DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L14) `./DxShadowMap.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxShadowMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L15) `../DxCommon/DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L17) `../DxCommon/DxRenderStates.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxRenderStates.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L18) `./DxEffectMultiTex.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.h)


## Types, fields, declarations, enumerators and macros
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L22-L23) **preproc_def** `#define new DEBUG_NEW`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L25) **declaration** `const DWORD DxEffectMultiTex::TYPEID = DEF_EFFECT_MULTITEX;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L26) **declaration** `const DWORD DxEffectMultiTex::VERSION = 0x00000101;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L27) **declaration** `const char DxEffectMultiTex::NAME[] = "<string>";`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L28) **declaration** `const DWORD DxEffectMultiTex::FLAG = _EFF_REPLACE;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L30) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectMultiTex::m_pSB_Tex2 = NULL;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L31) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectMultiTex::m_pSB_Tex2_SAVE = NULL;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L32) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectMultiTex::m_pSB_Tex3 = NULL;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L33) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectMultiTex::m_pSB_Tex3_SAVE = NULL;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L34) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectMultiTex::m_pSB_Tex23 = NULL;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L35) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectMultiTex::m_pSB_Tex23_SAVE = NULL;`


## Conditional compilation and directives
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L21) `#ifdef _DEBUG`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L22) `#define new DEBUG_NEW`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L23) `#endif`


## Function list
- [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L37-L42) `void DxEffectMultiTex::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L44–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L44-L97) `void DxEffectMultiTex::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L103–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L103-L158) `DxEffectMultiTex::DxEffectMultiTex () : m_bTex1(TRUE), m_bTex2(FALSE), m_bTex3(FALSE), m_bSequence2(FALSE), m_bSequence3(FALSE), m_bSequenceLoop2(FALSE), m_bSequenceLoop3(FALSE), m_fAlphaAVG(0.5f), m_fAlphaDelta(0.2f), m_fAlphaSpeed(10.f), m_fAniTime01(0.03f), m_nCol01(4), m_nRow01(4), m_fAniTime02(0.03f), m_nCol02(4), m_nRow02(4), m_SrcBlend(D3DBLEND_SRCALPHA), m_DestBlend(D3DBLEND_INVSRCALPHA), m_vMoveTex1(0.f,0.f), m_vMoveTex2(0.1f,0.f), m_vMoveTex3(0.1f,0.f), m_vScaleTex2( 1.f, 1.f ), m_vScaleTex3( 1.f, 1.f ), m_vColor(0xffffffff), m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_pddsTexture2(NULL), m_pddsTexture3(NULL), m_fTime(0.f), m_pSrcVB(NULL), m_pColorVB(NULL), m_pIB(NULL), m_vAddTex1(0,0), m_vAddTex2(0,0), m_vAddTex3(0,0), m_dwVertices(0), m_dwAttribTableSize(0), m_pAttribTable(NULL), m_cMaterials(0), m_pMaterials(NULL), m_vCenter(0.f,0.f,0.f), m_pTexUV(NULL)` → [`DxEffectMultiTex`](../../../symbols/ef.md#sym-effd3746c349545a06acdbe5c9e934c226a32b49)
- [L160–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L160-L168) `DxEffectMultiTex::~DxEffectMultiTex ()` → [`~DxEffectMultiTex`](../../../symbols/59.md#sym-59feff714a997d296792968b04e22cec5b1b2370)
- [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L170-L173) `DXMATERIAL_MULTITEX::~DXMATERIAL_MULTITEX()` → [`~DXMATERIAL_MULTITEX`](../../../symbols/37.md#sym-37f9ae0edb2eddc21023fb8f91c3947ce83c89fc)
- [L175–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L175-L196) `HRESULT DxEffectMultiTex::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrameChild`](../../../symbols/53.md#sym-5337b44d3f90da77b652a4a8a81542886770914a)
- [L200–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L200-L218) `HRESULT DxEffectMultiTex::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrame`](../../../symbols/69.md#sym-6992f3a9dc72d196c937f018edfee4142436b173)
- [L220–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L220-L234) `HRESULT DxEffectMultiTex::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToEffList`](../../../symbols/28.md#sym-289344593b5a9a34cce4b7009d856a4015745fad)
- [L236–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L236-L320) `HRESULT DxEffectMultiTex::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateDevice`](../../../symbols/de.md#sym-de276deff051fa8de7db996639006882912c22cb)
- [L322–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L322-L334) `HRESULT DxEffectMultiTex::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ReleaseDevice`](../../../symbols/f9.md#sym-f949418f7280417adfaf7ab0ddc3a64d3d8a5daa)
- [L336–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L336-L343) `HRESULT DxEffectMultiTex::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L345–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L345-L348) `HRESULT DxEffectMultiTex::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L350–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L350-L359) `HRESULT DxEffectMultiTex::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L361–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L361-L368) `HRESULT DxEffectMultiTex::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L370–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L370-L382) `void DxEffectMultiTex::ResetTexture ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ResetTexture`](../../../symbols/50.md#sym-5035619de48a2504dfa88e3c3199cda9d7698aa8)
- [L384–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L384-L408) `HRESULT DxEffectMultiTex::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L410–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L410-L504) `HRESULT DxEffectMultiTex::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L506–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L506-L528) `VOID DxEffectMultiTex::UpdateDiffuse ()` → [`UpdateDiffuse`](../../../symbols/80.md#sym-805b1754a2d87c4e2b3555b406a0564a4938b349)
- [L530–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L530-L574) `VOID DxEffectMultiTex::UpdateUV()` → [`UpdateUV`](../../../symbols/18.md#sym-18dc39ba86c5e6a65ee74bfd6a2f902d1656363d)
- [L582–798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L582-L798) `HRESULT DxEffectMultiTex::CreateObject( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs )` → [`CreateObject`](../../../symbols/5a.md#sym-5a795de02de514988abd9ce119095f3ccc843660)
- [L800–849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L800-L849) `HRESULT DxEffectMultiTex::ChangeObject ( VERTEX* pSrcVert, VERTEXCOLORTEX2* pDestVert, WORD* pIndices, DWORD dwVert, DWORD dwFaces, float fScale )` → [`ChangeObject`](../../../symbols/9d.md#sym-9da00ba2e0013f9f46cf0a9fd6e3c5e447f21cd6)
- [L855–893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L855-L893) `void DxEffectMultiTex::SaveBuffer ( CSerialFile &SFile )` → [`SaveBuffer`](../../../symbols/25.md#sym-2548dab62d65c365a02b6dcd1a7d43ae1883799e)
- [L895–989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L895-L989) `void DxEffectMultiTex::LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )` → [`LoadBufferSet`](../../../symbols/0e.md#sym-0e0f2a8897ed1bb85dd2d37cedd550cfd02053b5)
- [L991–1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L991-L1079) `void DxEffectMultiTex::LoadBuffer ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )` → [`LoadBuffer`](../../../symbols/e5.md#sym-e55cb03c22c824b15885b92c98bef547f38ae5c8)
- [L1081–1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L1081-L1206) `HRESULT DxEffectMultiTex::CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice )` → [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9)
- [L1208–1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L1208-L1229) `HRESULT DxEffectMultiTex::SetBoundBox ()` → [`SetBoundBox`](../../../symbols/06.md#sym-0688a755f413232239d8478fa699f1b27d6f68c9)
- [L1231–1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L1231-L1240) `void DxEffectMultiTex::GetAABBSize( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6)
- [L1243–1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L1243-L1251) `BOOL DxEffectMultiTex::IsDetectDivision( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)


### DxEffectMultiTex::GetProperty — [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L37-L42)

`void DxEffectMultiTex::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L39) **assignment_expression** `pProp = (PBYTE) &m_Property`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L39) **binary_expression** `(PBYTE) &m_Property`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L40) **assignment_expression** `dwSize = sizeof(MULTITEX_PROPERTY)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L40) **sizeof_expression** `sizeof(MULTITEX_PROPERTY)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L41) **assignment_expression** `dwVer = VERSION`


### DxEffectMultiTex::SetProperty — [L44–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L44-L97)

`void DxEffectMultiTex::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L46) **binary_expression** `dwSize==sizeof(MULTITEX_PROPERTY)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L46) **binary_expression** `dwVer==VERSION`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L46) **binary_expression** `dwVer==VERSION && dwSize==sizeof(MULTITEX_PROPERTY)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L46) **if_statement** `if ( dwVer==VERSION && dwSize==sizeof(MULTITEX_PROPERTY) )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L46) **sizeof_expression** `sizeof(MULTITEX_PROPERTY)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L48) **call_expression** `memcpy ( &m_Property, pProp, dwSize )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L50) **binary_expression** `dwSize==sizeof(MULTITEX_PROPERTY_100)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L50) **binary_expression** `dwVer==100`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L50) **binary_expression** `dwVer==100 && dwSize==sizeof(MULTITEX_PROPERTY_100)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L50) **if_statement** `if ( dwVer==100 && dwSize==sizeof(MULTITEX_PROPERTY_100) )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L50) **sizeof_expression** `sizeof(MULTITEX_PROPERTY_100)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L54) **assignment_expression** `m_bTex1 = pProp.m_bTex1`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L55) **assignment_expression** `m_bTex2 = pProp.m_bTex2`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L56) **assignment_expression** `m_bTex3 = pProp.m_bTex3`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L57) **assignment_expression** `m_bSequence2 = pProp.m_bSequence2`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L58) **assignment_expression** `m_bSequence3 = pProp.m_bSequence3`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L59) **assignment_expression** `m_bSequenceLoop2 = pProp.m_bSequenceLoop2`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L60) **assignment_expression** `m_bSequenceLoop3 = pProp.m_bSequenceLoop3`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L62) **assignment_expression** `m_fAlphaAVG = pProp.m_fAlphaAVG`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L63) **assignment_expression** `m_fAlphaDelta = pProp.m_fAlphaDelta`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L64) **assignment_expression** `m_fAlphaSpeed = pProp.m_fAlphaSpeed`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L66) **assignment_expression** `m_fAniTime01 = pProp.m_fAniTime01`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L67) **assignment_expression** `m_nCol01 = pProp.m_nCol01`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L68) **assignment_expression** `m_nRow01 = pProp.m_nRow01`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L69) **assignment_expression** `m_fAniTime02 = pProp.m_fAniTime02`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L70) **assignment_expression** `m_nCol02 = pProp.m_nCol02`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L71) **assignment_expression** `m_nRow02 = pProp.m_nRow02`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L73) **assignment_expression** `m_SrcBlend = pProp.m_SrcBlend`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L74) **assignment_expression** `m_DestBlend = pProp.m_DestBlend`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L76) **assignment_expression** `m_vMoveTex1 = pProp.m_vMoveTex1`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L77) **assignment_expression** `m_vMoveTex2 = pProp.m_vMoveTex2`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L78) **assignment_expression** `m_vMoveTex3 = pProp.m_vMoveTex3`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L80) **assignment_expression** `m_vColor = pProp.m_vColor`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L81) **assignment_expression** `m_matFrameComb = pProp.m_matFrameComb`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L83) **assignment_expression** `m_vMax = pProp.m_vMax`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L84) **assignment_expression** `m_vMin = pProp.m_vMin`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L86) **call_expression** `StringCchCopy( m_szTexture2, MAX_PATH, pProp.m_szTexture2 )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L87) **call_expression** `StringCchCopy( m_szTexture3, MAX_PATH, pProp.m_szTexture3 )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L89) **assignment_expression** `m_vScaleTex2 = D3DXVECTOR2 ( 1.f, 1.f )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L89) **call_expression** `D3DXVECTOR2 ( 1.f, 1.f )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L90) **assignment_expression** `m_vScaleTex3 = D3DXVECTOR2 ( 1.f, 1.f )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L90) **call_expression** `D3DXVECTOR2 ( 1.f, 1.f )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L94) **call_expression** `CDebugSet::ErrorVersion( "<string>", dwVer )`


### DxEffectMultiTex::DxEffectMultiTex — [L103–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L103-L158)

`DxEffectMultiTex::DxEffectMultiTex () : m_bTex1(TRUE), m_bTex2(FALSE), m_bTex3(FALSE), m_bSequence2(FALSE), m_bSequence3(FALSE), m_bSequenceLoop2(FALSE), m_bSequenceLoop3(FALSE), m_fAlphaAVG(0.5f), m_fAlphaDelta(0.2f), m_fAlphaSpeed(10.f), m_fAniTime01(0.03f), m_nCol01(4), m_nRow01(4), m_fAniTime02(0.03f), m_nCol02(4), m_nRow02(4), m_SrcBlend(D3DBLEND_SRCALPHA), m_DestBlend(D3DBLEND_INVSRCALPHA), m_vMoveTex1(0.f,0.f), m_vMoveTex2(0.1f,0.f), m_vMoveTex3(0.1f,0.f), m_vScaleTex2( 1.f, 1.f ), m_vScaleTex3( 1.f, 1.f ), m_vColor(0xffffffff), m_vMax(0.f,0.f,0.f), m_vMin(0.f,0.f,0.f), m_pddsTexture2(NULL), m_pddsTexture3(NULL), m_fTime(0.f), m_pSrcVB(NULL), m_pColorVB(NULL), m_pIB(NULL), m_vAddTex1(0,0), m_vAddTex2(0,0), m_vAddTex3(0,0), m_dwVertices(0), m_dwAttribTableSize(0), m_pAttribTable(NULL), m_cMaterials(0), m_pMaterials(NULL), m_vCenter(0.f,0.f,0.f), m_pTexUV(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L156) **call_expression** `StringCchCopy( m_szTexture2, MAX_PATH, "<string>" )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L157) **call_expression** `StringCchCopy( m_szTexture3, MAX_PATH, "<string>" )`


### DxEffectMultiTex::~DxEffectMultiTex — [L160–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L160-L168)

`DxEffectMultiTex::~DxEffectMultiTex ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L162) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L163) **call_expression** `SAFE_DELETE_ARRAY ( m_pAttribTable )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L164) **call_expression** `SAFE_DELETE_ARRAY ( m_pMaterials )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L165) **call_expression** `SAFE_RELEASE ( m_pSrcVB )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L166) **call_expression** `SAFE_RELEASE ( m_pColorVB )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L167) **call_expression** `SAFE_RELEASE ( m_pIB )`


### DXMATERIAL_MULTITEX::~DXMATERIAL_MULTITEX — [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L170-L173)

`DXMATERIAL_MULTITEX::~DXMATERIAL_MULTITEX()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L172) **call_expression** `TextureManager::ReleaseTexture( szTexture, pTexture )`


### DxEffectMultiTex::AdaptToDxFrameChild — [L175–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L175-L196)

`HRESULT DxEffectMultiTex::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L177) **init_declarator** `hr = S_OK`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L180) **binary_expression** `pframeCur->pmsMeshs != NULL`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L180) **if_statement** `if ( pframeCur->pmsMeshs != NULL )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L182) **assignment_expression** `pmsMeshs = pframeCur->pmsMeshs`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L184) **binary_expression** `pmsMeshs != NULL`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L184) **while_statement** `while ( pmsMeshs != NULL )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L186) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L188) **call_expression** `CreateObject( pd3dDevice, pmsMeshs )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L189) **call_expression** `SetBoundBox ()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L191) **assignment_expression** `pmsMeshs = pmsMeshs->pMeshNext`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L195) **return_statement** `return hr;`


### DxEffectMultiTex::AdaptToDxFrame — [L200–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L200-L218)

`HRESULT DxEffectMultiTex::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L202) **if_statement** `if ( !pFrame )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L202) **return_statement** `return S_OK;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L202) **unary_expression** `!pFrame`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L204) **assignment_expression** `this->pLocalFrameEffNext = pFrame->pEffect`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L205) **assignment_expression** `pFrame->pEffect = this`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L207) **call_expression** `GASSERT(pFrame->szName)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L208) **if_statement** `if ( pFrame->szName )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L210) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L211) **binary_expression** `strlen(pFrame->szName)+1`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L211) **call_expression** `strlen(pFrame->szName)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L211) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L212) **assignment_expression** `m_szAdaptFrame = new char[nStrLen]`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L212) **new_expression** `new char[nStrLen]`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L214) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L217) **call_expression** `AdaptToDxFrameChild ( pFrame, pd3dDevice )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L217) **return_statement** `return AdaptToDxFrameChild ( pFrame, pd3dDevice );`


### DxEffectMultiTex::AdaptToEffList — [L220–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L220-L234)

`HRESULT DxEffectMultiTex::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L222) **call_expression** `GASSERT ( pFrame )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L224) **if_statement** `if ( pFrame->szName )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L226) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L227) **binary_expression** `strlen(pFrame->szName)+1`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L227) **call_expression** `strlen(pFrame->szName)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L227) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L228) **assignment_expression** `m_szAdaptFrame = new char[nStrLen]`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L228) **new_expression** `new char[nStrLen]`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L230) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L233) **return_statement** `return S_OK;`


### DxEffectMultiTex::CreateDevice — [L236–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L236-L320)

`HRESULT DxEffectMultiTex::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L238) **binary_expression** `which<2`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L238) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L238) **init_declarator** `which=0`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L238) **update_expression** `which++`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L240) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L242) **init_declarator** `fBias = -0.0001f`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L243) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DEPTHBIAS, *((DWORD*)&fBias) )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L243) **cast_expression** `(DWORD*)&fBias`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L244) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L245) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZWRITEENABLE, FALSE )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L246) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L248) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L249) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L250) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L252) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLORARG1, D3DTA_CURRENT )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L253) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLOROP, D3DTOP_SELECTARG1 )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L255) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L256) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1 )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L258) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_ALPHAARG1, D3DTA_CURRENT )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L259) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1 )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L261) **binary_expression** `which==0`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L261) **call_expression** `pd3dDevice->EndStateBlock( &m_pSB_Tex2_SAVE )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L261) **if_statement** `if( which==0 )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L262) **call_expression** `pd3dDevice->EndStateBlock( &m_pSB_Tex2 )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L265) **binary_expression** `which<2`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L265) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L265) **init_declarator** `which=0`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L265) **update_expression** `which++`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L267) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L269) **init_declarator** `fBias = -0.0001f`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L270) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DEPTHBIAS, *((DWORD*)&fBias) )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L270) **cast_expression** `(DWORD*)&fBias`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L271) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L272) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZWRITEENABLE, FALSE )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L273) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L275) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_DISABLE )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L277) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L278) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L279) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L281) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1 )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L283) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L284) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1 )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L286) **binary_expression** `which==0`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L286) **call_expression** `pd3dDevice->EndStateBlock( &m_pSB_Tex3_SAVE )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L286) **if_statement** `if( which==0 )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L287) **call_expression** `pd3dDevice->EndStateBlock( &m_pSB_Tex3 )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L290) **binary_expression** `which<2`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L290) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L290) **init_declarator** `which=0`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L290) **update_expression** `which++`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L292) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L294) **init_declarator** `fBias = -0.0001f`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L295) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DEPTHBIAS, *((DWORD*)&fBias) )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L295) **cast_expression** `(DWORD*)&fBias`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L296) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L297) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZWRITEENABLE, FALSE )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L298) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L300) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L301) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L302) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L304) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L305) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLORARG2, D3DTA_CURRENT )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L306) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L308) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L309) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1 )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L311) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L312) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_ALPHAARG2, D3DTA_CURRENT )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L313) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_ALPHAOP, D3DTOP_MODULATE )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L315) **binary_expression** `which==0`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L315) **call_expression** `pd3dDevice->EndStateBlock( &m_pSB_Tex23_SAVE )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L315) **if_statement** `if( which==0 )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L316) **call_expression** `pd3dDevice->EndStateBlock( &m_pSB_Tex23 )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L319) **return_statement** `return S_OK;`


### DxEffectMultiTex::ReleaseDevice — [L322–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L322-L334)

`HRESULT DxEffectMultiTex::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L325) **call_expression** `SAFE_RELEASE( m_pSB_Tex2 )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L326) **call_expression** `SAFE_RELEASE( m_pSB_Tex3 )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L327) **call_expression** `SAFE_RELEASE( m_pSB_Tex23 )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L329) **call_expression** `SAFE_RELEASE( m_pSB_Tex2_SAVE )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L330) **call_expression** `SAFE_RELEASE( m_pSB_Tex3_SAVE )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L331) **call_expression** `SAFE_RELEASE( m_pSB_Tex23_SAVE )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L333) **return_statement** `return S_OK;`


### DxEffectMultiTex::RestoreDeviceObjects — [L336–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L336-L343)

`HRESULT DxEffectMultiTex::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L338) **assignment_expression** `m_vAddTex1 = D3DXVECTOR2( 0.f, 0.f )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L338) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L339) **assignment_expression** `m_vAddTex2 = D3DXVECTOR2( 0.f, 0.f )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L339) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L340) **assignment_expression** `m_vAddTex3 = D3DXVECTOR2( 0.f, 0.f )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L340) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L342) **return_statement** `return S_OK;`


### DxEffectMultiTex::InvalidateDeviceObjects — [L345–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L345-L348)

`HRESULT DxEffectMultiTex::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L347) **return_statement** `return S_OK;`


### DxEffectMultiTex::InitDeviceObjects — [L350–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L350-L359)

`HRESULT DxEffectMultiTex::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L354) **call_expression** `TextureManager::LoadTexture( m_szTexture2, pd3dDevice, m_pddsTexture2, 0, 0, TRUE )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L356) **call_expression** `TextureManager::LoadTexture( m_szTexture3, pd3dDevice, m_pddsTexture3, 0, 0, TRUE )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L358) **return_statement** `return S_OK;`


### DxEffectMultiTex::DeleteDeviceObjects — [L361–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L361-L368)

`HRESULT DxEffectMultiTex::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L364) **call_expression** `TextureManager::ReleaseTexture( m_szTexture2, m_pddsTexture2 )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L365) **call_expression** `TextureManager::ReleaseTexture( m_szTexture3, m_pddsTexture3 )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L367) **return_statement** `return S_OK;`


### DxEffectMultiTex::ResetTexture — [L370–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L370-L382)

`void DxEffectMultiTex::ResetTexture ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L372) **init_declarator** `* pTex = NULL`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L373) **binary_expression** `i<m_cMaterials`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L373) **for_statement** `for ( DWORD i=0; i<m_cMaterials; i++ )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L373) **init_declarator** `i=0`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L373) **update_expression** `i++`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L375) **call_expression** `TextureManager::ReleaseTexture( m_pMaterials[i].szTexture, m_pMaterials[i].pTexture )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L378) **binary_expression** `i<m_cMaterials`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L378) **for_statement** `for ( DWORD i=0; i<m_cMaterials; i++ )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L378) **init_declarator** `i=0`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L378) **update_expression** `i++`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L380) **call_expression** `TextureManager::LoadTexture( m_pMaterials[i].szTexture, pd3dDevice, m_pMaterials[i].pTexture, 0, 0, TRUE )`


### DxEffectMultiTex::FrameMove — [L384–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L384-L408)

`HRESULT DxEffectMultiTex::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L386) **assignment_expression** `m_fTime = fTime`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L388) **assignment_expression** `m_vAddTex1 += m_vMoveTex1*fElapsedTime`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L388) **binary_expression** `m_vMoveTex1*fElapsedTime`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L389) **assignment_expression** `m_vAddTex2 += m_vMoveTex2*fElapsedTime`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L389) **binary_expression** `m_vMoveTex2*fElapsedTime`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L390) **assignment_expression** `m_vAddTex3 += m_vMoveTex3*fElapsedTime`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L390) **binary_expression** `m_vMoveTex3*fElapsedTime`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L392) **if_statement** `if( !m_pSrcVB )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L392) **unary_expression** `!m_pSrcVB`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L394) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L395) **return_statement** `return S_OK;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L397) **if_statement** `if( !m_pColorVB )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L397) **unary_expression** `!m_pColorVB`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L399) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L400) **return_statement** `return S_OK;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L404) **call_expression** `UpdateDiffuse()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L405) **call_expression** `UpdateUV()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L407) **return_statement** `return S_OK;`


### DxEffectMultiTex::Render — [L410–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L410-L504)

`HRESULT DxEffectMultiTex::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L412) **call_expression** `PROFILE_BEGIN("<string>")`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L414) **init_declarator** `hr = S_OK`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L420) **assignment_expression** `m_matFrameComb = pframeCur->matCombined`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L420) **if_statement** `if ( pframeCur )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L421) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L423) **assignment_expression** `hr = pd3dDevice->SetTransform ( D3DTS_WORLD, &m_matFrameComb )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L423) **call_expression** `pd3dDevice->SetTransform ( D3DTS_WORLD, &m_matFrameComb )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L425) **if_statement** `if ( m_bTex1 )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L427) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pSrcVB, 0, sizeof(VERTEX) )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L427) **sizeof_expression** `sizeof(VERTEX)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L428) **call_expression** `pd3dDevice->SetIndices ( m_pIB )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L429) **call_expression** `pd3dDevice->SetFVF ( VERTEX::FVF )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L431) **binary_expression** `i<m_dwAttribTableSize`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L431) **for_statement** `for ( DWORD i=0; i<m_dwAttribTableSize ; i++ )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L431) **init_declarator** `i=0`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L431) **update_expression** `i++`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L433) **call_expression** `pd3dDevice->SetMaterial ( &m_pMaterials[m_pAttribTable[i].AttribId].rgMaterial )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L436) **if_statement** `if( !m_pMaterials[m_pAttribTable[i].AttribId].pTexture )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L436) **unary_expression** `!m_pMaterials[m_pAttribTable[i].AttribId].pTexture`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L438) **call_expression** `TextureManager::GetTexture( m_pMaterials[m_pAttribTable[i].AttribId].szTexture, m_pMaterials[m_pAttribTable[i].AttribId].pTexture )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L440) **call_expression** `pd3dDevice->SetTexture( 0, m_pMaterials[m_pAttribTable[i].AttribId].pTexture )`
- [L442–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L442-L447) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, m_pAttribTable[i].VertexStart, m_pAttribTable[i].VertexCount, m_pAttribTable[i].FaceStart*3, m_pAttribTable[i].FaceCount )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L446) **binary_expression** `m_pAttribTable[i].FaceStart*3`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L451) **binary_expression** `m_bTex2 \|\| m_bTex3`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L451) **if_statement** `if ( m_bTex2 \|\| m_bTex3 )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L454) **binary_expression** `m_bTex2 && !m_bTex3`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L454) **if_statement** `if ( m_bTex2 && !m_bTex3 )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L454) **unary_expression** `!m_bTex3`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L456) **call_expression** `m_pSB_Tex2_SAVE->Capture()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L457) **call_expression** `m_pSB_Tex2->Apply()`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L459) **binary_expression** `!m_bTex2 && m_bTex3`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L459) **if_statement** `if ( !m_bTex2 && m_bTex3 )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L459) **unary_expression** `!m_bTex2`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L461) **call_expression** `m_pSB_Tex3_SAVE->Capture()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L462) **call_expression** `m_pSB_Tex3->Apply()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L464) **binary_expression** `m_bTex2 && m_bTex3`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L464) **if_statement** `if ( m_bTex2 && m_bTex3 )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L466) **call_expression** `m_pSB_Tex23_SAVE->Capture()`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L467) **call_expression** `m_pSB_Tex23->Apply()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L471) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_SRCBLEND, &dwSrcBlend )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L472) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_DESTBLEND, &dwDestBlend )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L473) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, m_SrcBlend )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L474) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, m_DestBlend )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L477) **call_expression** `pd3dDevice->SetStreamSource( 0, m_pColorVB, 0, sizeof(VERTEXCOLORTEX2) )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L477) **sizeof_expression** `sizeof(VERTEXCOLORTEX2)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L478) **call_expression** `pd3dDevice->SetIndices( m_pIB )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L479) **call_expression** `pd3dDevice->SetFVF( VERTEXCOLORTEX2::FVF )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L482) **call_expression** `TextureManager::GetTexture( m_szTexture2, m_pddsTexture2 )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L482) **if_statement** `if( !m_pddsTexture2 )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L482) **unary_expression** `!m_pddsTexture2`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L483) **call_expression** `TextureManager::GetTexture( m_szTexture3, m_pddsTexture3 )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L483) **if_statement** `if( !m_pddsTexture3 )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L483) **unary_expression** `!m_pddsTexture3`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L485) **call_expression** `pd3dDevice->SetTexture( 0, m_pddsTexture2 )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L486) **call_expression** `pd3dDevice->SetTexture( 1, m_pddsTexture3 )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L488) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, m_dwVertices, 0, m_dwFaces )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L490) **call_expression** `pd3dDevice->SetTexture( 1, NULL )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L492) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, dwSrcBlend )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L493) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, dwDestBlend )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L496) **binary_expression** `m_bTex2 && !m_bTex3`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L496) **call_expression** `m_pSB_Tex2_SAVE->Apply()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L496) **if_statement** `if ( m_bTex2 && !m_bTex3 )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L496) **unary_expression** `!m_bTex3`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L497) **binary_expression** `!m_bTex2 && m_bTex3`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L497) **call_expression** `m_pSB_Tex3_SAVE->Apply()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L497) **if_statement** `if ( !m_bTex2 && m_bTex3 )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L497) **unary_expression** `!m_bTex2`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L498) **binary_expression** `m_bTex2 && m_bTex3`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L498) **call_expression** `m_pSB_Tex23_SAVE->Apply()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L498) **if_statement** `if ( m_bTex2 && m_bTex3 )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L501) **call_expression** `PROFILE_END("<string>")`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L503) **return_statement** `return S_OK;`


### DxEffectMultiTex::UpdateDiffuse — [L506–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L506-L528)

`VOID DxEffectMultiTex::UpdateDiffuse ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L510) **binary_expression** `m_fAlphaAVG + sinf(m_fTime*m_fAlphaSpeed)*m_fAlphaDelta`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L510) **binary_expression** `m_fTime*m_fAlphaSpeed`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L510) **binary_expression** `sinf(m_fTime*m_fAlphaSpeed)*m_fAlphaDelta`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L510) **call_expression** `sinf(m_fTime*m_fAlphaSpeed)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L510) **init_declarator** `fAlpha = m_fAlphaAVG + sinf(m_fTime*m_fAlphaSpeed)*m_fAlphaDelta`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L511) **assignment_expression** `fAlpha = 0.f`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L511) **binary_expression** `fAlpha < 0.f`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L511) **if_statement** `if ( fAlpha < 0.f )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L512) **assignment_expression** `fAlpha = 1.f`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L512) **binary_expression** `fAlpha > 1.f`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L512) **if_statement** `if ( fAlpha > 1.f )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **assignment_expression** `m_vColor = ((DWORD)(fAlpha*255)<<24) + (m_vColor&0xff0000) + (m_vColor&0xff00) + (m_vColor&0xff)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `((DWORD)(fAlpha*255)<<24) + (m_vColor&0xff0000)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `((DWORD)(fAlpha*255)<<24) + (m_vColor&0xff0000) + (m_vColor&0xff00)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `((DWORD)(fAlpha*255)<<24) + (m_vColor&0xff0000) + (m_vColor&0xff00) + (m_vColor&0xff)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `(DWORD)(fAlpha*255)<<24`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `fAlpha*255`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `m_vColor&0xff`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `m_vColor&0xff00`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **binary_expression** `m_vColor&0xff0000`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L513) **call_expression** `(DWORD)(fAlpha*255)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L516) **assignment_expression** `hr = m_pColorVB->Lock( 0, 0, (VOID**)&pColorVert, 0 )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L516) **call_expression** `m_pColorVB->Lock( 0, 0, (VOID**)&pColorVert, 0 )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L516) **cast_expression** `(VOID**)&pColorVert`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L517) **call_expression** `FAILED(hr)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L517) **if_statement** `if( FAILED(hr) )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L519) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L520) **return_statement** `return;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L523) **binary_expression** `i<m_dwVertices`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L523) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L523) **init_declarator** `i=0`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L523) **update_expression** `i++`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L525) **assignment_expression** `pColorVert[i].dwColor = m_vColor`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L527) **call_expression** `m_pColorVB->Unlock ()`


### DxEffectMultiTex::UpdateUV — [L530–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L530-L574)

`VOID DxEffectMultiTex::UpdateUV()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L534) **binary_expression** `m_bTex1 && (m_vMoveTex1.x != 0.f \|\| m_vMoveTex1.y != 0.f)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L534) **binary_expression** `m_vMoveTex1.x != 0.f`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L534) **binary_expression** `m_vMoveTex1.x != 0.f \|\| m_vMoveTex1.y != 0.f`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L534) **binary_expression** `m_vMoveTex1.y != 0.f`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L534) **if_statement** `if ( m_bTex1 && (m_vMoveTex1.x != 0.f \|\| m_vMoveTex1.y != 0.f) )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L537) **assignment_expression** `hr = m_pSrcVB->Lock ( 0, 0, (VOID**)&pVert, 0 )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L537) **call_expression** `m_pSrcVB->Lock ( 0, 0, (VOID**)&pVert, 0 )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L537) **cast_expression** `(VOID**)&pVert`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L538) **call_expression** `FAILED(hr)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L538) **if_statement** `if( FAILED(hr) )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L540) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L541) **return_statement** `return;`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L544) **binary_expression** `i<m_dwVertices`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L544) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L544) **init_declarator** `i=0`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L544) **update_expression** `i++`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L547) **assignment_expression** `pVert[i].vTex = m_pTexUV[i] - m_vAddTex1`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L547) **binary_expression** `m_pTexUV[i] - m_vAddTex1`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L549) **call_expression** `m_pSrcVB->Unlock ()`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L552) **binary_expression** `m_bTex2 \|\| m_bTex3`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L552) **if_statement** `if ( m_bTex2 \|\| m_bTex3 )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L555) **assignment_expression** `hr = m_pColorVB->Lock ( 0, 0, (VOID**)&pColorVert, 0 )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L555) **call_expression** `m_pColorVB->Lock ( 0, 0, (VOID**)&pColorVert, 0 )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L555) **cast_expression** `(VOID**)&pColorVert`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L556) **call_expression** `FAILED(hr)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L556) **if_statement** `if( FAILED(hr) )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L558) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L559) **return_statement** `return;`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L562) **binary_expression** `i<m_dwVertices`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L562) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L562) **init_declarator** `i=0`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L562) **update_expression** `i++`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L565) **assignment_expression** `pColorVert[i].vTex01.x = m_pTexUV[i].x*m_vScaleTex2.x - m_vAddTex2.x`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L565) **binary_expression** `m_pTexUV[i].x*m_vScaleTex2.x`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L565) **binary_expression** `m_pTexUV[i].x*m_vScaleTex2.x - m_vAddTex2.x`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L566) **assignment_expression** `pColorVert[i].vTex01.y = m_pTexUV[i].y*m_vScaleTex2.y - m_vAddTex2.y`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L566) **binary_expression** `m_pTexUV[i].y*m_vScaleTex2.y`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L566) **binary_expression** `m_pTexUV[i].y*m_vScaleTex2.y - m_vAddTex2.y`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L569) **assignment_expression** `pColorVert[i].vTex02.x = m_pTexUV[i].x*m_vScaleTex3.x - m_vAddTex3.x`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L569) **binary_expression** `m_pTexUV[i].x*m_vScaleTex3.x`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L569) **binary_expression** `m_pTexUV[i].x*m_vScaleTex3.x - m_vAddTex3.x`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L570) **assignment_expression** `pColorVert[i].vTex02.y = m_pTexUV[i].y*m_vScaleTex3.y - m_vAddTex3.y`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L570) **binary_expression** `m_pTexUV[i].y*m_vScaleTex3.y`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L570) **binary_expression** `m_pTexUV[i].y*m_vScaleTex3.y - m_vAddTex3.y`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L572) **call_expression** `m_pColorVB->Unlock ()`


### DxEffectMultiTex::CreateObject — [L582–798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L582-L798)

`HRESULT DxEffectMultiTex::CreateObject( LPDIRECT3DDEVICEQ pd3dDevice, DxMeshes *pmsMeshs )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L584) **init_declarator** `hr = S_OK`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L593) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L595) **assignment_expression** `m_dwVertices = pmsMeshs->m_pLocalMesh->GetNumVertices ( )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L595) **call_expression** `pmsMeshs->m_pLocalMesh->GetNumVertices ( )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L596) **assignment_expression** `m_dwFaces = pmsMeshs->m_pLocalMesh->GetNumFaces ( )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L596) **call_expression** `pmsMeshs->m_pLocalMesh->GetNumFaces ( )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L598) **call_expression** `pmsMeshs->m_pLocalMesh->LockVertexBuffer ( 0L, (VOID**)&pVertices )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L598) **cast_expression** `(VOID**)&pVertices`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L599) **call_expression** `pmsMeshs->m_pLocalMesh->LockIndexBuffer ( 0L, (VOID**)&pIndices )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L599) **cast_expression** `(VOID**)&pIndices`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L603) **assignment_expression** `m_dwVertices = pmsMeshs->m_pDxOctreeMesh->m_dwNumVertices`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L604) **assignment_expression** `m_dwFaces = pmsMeshs->m_pDxOctreeMesh->m_dwNumFaces`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L606) **call_expression** `pmsMeshs->m_pDxOctreeMesh->LockVertexBuffer( (VOID**)&pVertices )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L606) **cast_expression** `(VOID**)&pVertices`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L607) **call_expression** `pmsMeshs->m_pDxOctreeMesh->LockIndexBuffer( (VOID**)&pIndices )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L607) **cast_expression** `(VOID**)&pIndices`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L612) **call_expression** `SAFE_DELETE_ARRAY ( m_pTexUV )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L613) **assignment_expression** `m_pTexUV = new D3DXVECTOR2[m_dwVertices]`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L613) **new_expression** `new D3DXVECTOR2[m_dwVertices]`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L617) **call_expression** `SAFE_RELEASE ( m_pSrcVB )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L618) **assignment_expression** `hr = pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(VERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pSrcVB, NULL )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L618) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L618) **binary_expression** `m_dwVertices*sizeof(VERTEX)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L618) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(VERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pSrcVB, NULL )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L618) **sizeof_expression** `sizeof(VERTEX)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L619) **call_expression** `FAILED(hr)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L619) **if_statement** `if( FAILED(hr) )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L621) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L622) **return_statement** `return S_OK;`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L625) **assignment_expression** `hr = m_pSrcVB->Lock ( 0, 0, (VOID**)&pDestVert, 0 )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L625) **call_expression** `m_pSrcVB->Lock ( 0, 0, (VOID**)&pDestVert, 0 )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L625) **cast_expression** `(VOID**)&pDestVert`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L626) **call_expression** `FAILED(hr)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L626) **if_statement** `if( FAILED(hr) )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L628) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L629) **return_statement** `return S_OK;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L632) **assignment_expression** `m_vMax = m_vMin = pVertices[0].vPos`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L632) **assignment_expression** `m_vMin = pVertices[0].vPos`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L634) **binary_expression** `i<m_dwVertices`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L634) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L634) **init_declarator** `i=0`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L634) **update_expression** `i++`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L636) **assignment_expression** `pDestVert[i].vPos = pVertices[i].vPos`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L637) **assignment_expression** `pDestVert[i].vNor = pVertices[i].vNor`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L638) **assignment_expression** `pDestVert[i].vTex = pVertices[i].vTex`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L639) **assignment_expression** `m_pTexUV[i] = pVertices[i].vTex`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L641) **assignment_expression** `m_vMax.x = (pVertices[i].vPos.x > m_vMax.x) ? pVertices[i].vPos.x : m_vMax.x`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L641) **binary_expression** `pVertices[i].vPos.x > m_vMax.x`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L641) **conditional_expression** `(pVertices[i].vPos.x > m_vMax.x) ? pVertices[i].vPos.x : m_vMax.x`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L642) **assignment_expression** `m_vMax.y = (pVertices[i].vPos.y > m_vMax.y) ? pVertices[i].vPos.y : m_vMax.y`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L642) **binary_expression** `pVertices[i].vPos.y > m_vMax.y`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L642) **conditional_expression** `(pVertices[i].vPos.y > m_vMax.y) ? pVertices[i].vPos.y : m_vMax.y`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L643) **assignment_expression** `m_vMax.z = (pVertices[i].vPos.z > m_vMax.z) ? pVertices[i].vPos.z : m_vMax.z`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L643) **binary_expression** `pVertices[i].vPos.z > m_vMax.z`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L643) **conditional_expression** `(pVertices[i].vPos.z > m_vMax.z) ? pVertices[i].vPos.z : m_vMax.z`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L645) **assignment_expression** `m_vMin.x = (pVertices[i].vPos.x < m_vMin.x) ? pVertices[i].vPos.x : m_vMin.x`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L645) **binary_expression** `pVertices[i].vPos.x < m_vMin.x`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L645) **conditional_expression** `(pVertices[i].vPos.x < m_vMin.x) ? pVertices[i].vPos.x : m_vMin.x`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L646) **assignment_expression** `m_vMin.y = (pVertices[i].vPos.y < m_vMin.y) ? pVertices[i].vPos.y : m_vMin.y`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L646) **binary_expression** `pVertices[i].vPos.y < m_vMin.y`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L646) **conditional_expression** `(pVertices[i].vPos.y < m_vMin.y) ? pVertices[i].vPos.y : m_vMin.y`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L647) **assignment_expression** `m_vMin.z = (pVertices[i].vPos.z < m_vMin.z) ? pVertices[i].vPos.z : m_vMin.z`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L647) **binary_expression** `pVertices[i].vPos.z < m_vMin.z`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L647) **conditional_expression** `(pVertices[i].vPos.z < m_vMin.z) ? pVertices[i].vPos.z : m_vMin.z`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L649) **call_expression** `m_pSrcVB->Unlock ()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L654) **call_expression** `SAFE_RELEASE ( m_pColorVB )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L655) **assignment_expression** `hr = pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(VERTEXCOLORTEX2), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEXCOLORTEX2::FVF, D3DPOOL_SYSTEMMEM, &m_pColorVB, NULL )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L655) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L655) **binary_expression** `m_dwVertices*sizeof(VERTEXCOLORTEX2)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L655) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(VERTEXCOLORTEX2), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEXCOLORTEX2::FVF, D3DPOOL_SYSTEMMEM, &m_pColorVB, NULL )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L655) **sizeof_expression** `sizeof(VERTEXCOLORTEX2)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L656) **call_expression** `FAILED(hr)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L656) **if_statement** `if( FAILED(hr) )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L658) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L659) **return_statement** `return S_OK;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L662) **assignment_expression** `hr = m_pColorVB->Lock ( 0, 0, (VOID**)&pColorVert, 0 )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L662) **call_expression** `m_pColorVB->Lock ( 0, 0, (VOID**)&pColorVert, 0 )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L662) **cast_expression** `(VOID**)&pColorVert`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L663) **call_expression** `FAILED(hr)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L663) **if_statement** `if( FAILED(hr) )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L665) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L666) **return_statement** `return S_OK;`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L669) **assignment_expression** `m_vMax = m_vMin = pVertices[0].vPos`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L669) **assignment_expression** `m_vMin = pVertices[0].vPos`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L671) **binary_expression** `i<m_dwVertices`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L671) **for_statement** `for ( DWORD i=0; i<m_dwVertices; i++ )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L671) **init_declarator** `i=0`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L671) **update_expression** `i++`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L673) **assignment_expression** `pColorVert[i].vPos = pVertices[i].vPos`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L674) **assignment_expression** `pColorVert[i].dwColor = m_vColor`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L675) **assignment_expression** `pColorVert[i].vTex01 = pVertices[i].vTex`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L676) **assignment_expression** `pColorVert[i].vTex02 = pVertices[i].vTex`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L678) **call_expression** `m_pColorVB->Unlock ()`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L682) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L683) **assignment_expression** `hr = pd3dDevice->CreateIndexBuffer ( 3*m_dwFaces*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L683) **binary_expression** `3*m_dwFaces`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L683) **binary_expression** `3*m_dwFaces*sizeof(WORD)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L683) **call_expression** `pd3dDevice->CreateIndexBuffer ( 3*m_dwFaces*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L683) **sizeof_expression** `sizeof(WORD)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L684) **call_expression** `FAILED(hr)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L684) **if_statement** `if( FAILED(hr) )`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L686) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L687) **return_statement** `return S_OK;`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L690) **assignment_expression** `hr = m_pIB->Lock ( 0, 0, (VOID**)&pDestIndices, 0 )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L690) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pDestIndices, 0 )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L690) **cast_expression** `(VOID**)&pDestIndices`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L691) **call_expression** `FAILED(hr)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L691) **if_statement** `if( FAILED(hr) )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L693) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L694) **return_statement** `return S_OK;`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L697) **binary_expression** `i<m_dwFaces*3`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L697) **binary_expression** `m_dwFaces*3`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L697) **for_statement** `for ( DWORD i=0; i<m_dwFaces*3; i++ )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L697) **init_declarator** `i=0`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L697) **update_expression** `i++`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L699) **assignment_expression** `pDestIndices[i] = pIndices[i]`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L701) **call_expression** `m_pIB->Unlock ()`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L706) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L708) **call_expression** `pmsMeshs->m_pLocalMesh->UnlockVertexBuffer()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L709) **call_expression** `pmsMeshs->m_pLocalMesh->UnlockIndexBuffer()`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L713) **call_expression** `pmsMeshs->m_pDxOctreeMesh->UnlockVertexBuffer ( )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L714) **call_expression** `pmsMeshs->m_pDxOctreeMesh->UnlockIndexBuffer ( )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L719) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L721) **call_expression** `pmsMeshs->m_pLocalMesh->GetAttributeTable ( NULL, &m_dwAttribTableSize )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L725) **assignment_expression** `m_dwAttribTableSize = pmsMeshs->m_pDxOctreeMesh->m_dwAttribTableSize`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L728) **call_expression** `SAFE_DELETE_ARRAY ( m_pAttribTable )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L729) **assignment_expression** `m_pAttribTable = new D3DXATTRIBUTERANGE [ m_dwAttribTableSize ]`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L729) **new_expression** `new D3DXATTRIBUTERANGE [ m_dwAttribTableSize ]`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L731) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L733) **call_expression** `pmsMeshs->m_pLocalMesh->GetAttributeTable( m_pAttribTable, &m_dwAttribTableSize )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L737) **binary_expression** `sizeof ( D3DXATTRIBUTERANGE ) * m_dwAttribTableSize`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L737) **call_expression** `memcpy ( m_pAttribTable, pmsMeshs->m_pDxOctreeMesh->m_pAttribTable, sizeof ( D3DXATTRIBUTERANGE ) * m_dwAttribTableSize )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L737) **sizeof_expression** `sizeof ( D3DXATTRIBUTERANGE )`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L740) **assignment_expression** `m_cMaterials = pmsMeshs->cMaterials`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L742) **call_expression** `SAFE_DELETE_ARRAY ( m_pMaterials )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L743) **assignment_expression** `m_pMaterials = new DXMATERIAL_MULTITEX[pmsMeshs->cMaterials]`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L743) **new_expression** `new DXMATERIAL_MULTITEX[pmsMeshs->cMaterials]`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L745) **binary_expression** `i<m_cMaterials`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L745) **for_statement** `for ( DWORD i=0; i<m_cMaterials; i++ )`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L745) **init_declarator** `i=0`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L745) **update_expression** `i++`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L747) **call_expression** `StringCchCopy( m_pMaterials[i].szTexture, MAX_PATH, pmsMeshs->strTextureFiles[i].GetString() )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L747) **call_expression** `pmsMeshs->strTextureFiles[i].GetString()`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L749) **assignment_expression** `hr = TextureManager::LoadTexture( m_pMaterials[i].szTexture, pd3dDevice, m_pMaterials[i].pTexture, 0, 0, TRUE )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L749) **call_expression** `TextureManager::LoadTexture( m_pMaterials[i].szTexture, pd3dDevice, m_pMaterials[i].pTexture, 0, 0, TRUE )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L750) **call_expression** `FAILED(hr)`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L750) **if_statement** `if (FAILED(hr))`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L752) **assignment_expression** `hr = S_OK`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L753) **assignment_expression** `m_pMaterials[i].pTexture = NULL`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L756) **assignment_expression** `m_pMaterials[i].rgMaterial = pmsMeshs->rgMaterials[i]`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L765) **assignment_expression** `hr = m_pSrcVB->Lock ( 0, 0, (VOID**)&pSrcVert, NULL )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L765) **call_expression** `m_pSrcVB->Lock ( 0, 0, (VOID**)&pSrcVert, NULL )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L765) **cast_expression** `(VOID**)&pSrcVert`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L766) **call_expression** `FAILED(hr)`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L766) **if_statement** `if( FAILED(hr) )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L768) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L769) **return_statement** `return S_OK;`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L772) **assignment_expression** `hr = m_pColorVB->Lock ( 0, 0, (VOID**)&pDestVert, NULL )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L772) **call_expression** `m_pColorVB->Lock ( 0, 0, (VOID**)&pDestVert, NULL )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L772) **cast_expression** `(VOID**)&pDestVert`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L773) **call_expression** `FAILED(hr)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L773) **if_statement** `if( FAILED(hr) )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L775) **call_expression** `m_pSrcVB->Unlock ()`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L776) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L777) **return_statement** `return S_OK;`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L780) **assignment_expression** `hr = m_pIB->Lock ( 0, 0, (VOID**)&pIndices, NULL )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L780) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pIndices, NULL )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L780) **cast_expression** `(VOID**)&pIndices`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L781) **call_expression** `FAILED(hr)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L781) **if_statement** `if( FAILED(hr) )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L783) **call_expression** `m_pSrcVB->Unlock ()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L784) **call_expression** `m_pColorVB->Unlock ()`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L785) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L786) **return_statement** `return S_OK;`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L789) **call_expression** `ChangeObject ( pSrcVert, pDestVert, pIndices, m_dwVertices, m_dwFaces, 0.02f )`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L791) **call_expression** `m_pSrcVB->Unlock ()`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L792) **call_expression** `m_pColorVB->Unlock ()`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L793) **call_expression** `m_pIB->Unlock ()`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L797) **return_statement** `return hr;`


### DxEffectMultiTex::ChangeObject — [L800–849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L800-L849)

`HRESULT DxEffectMultiTex::ChangeObject ( VERTEX* pSrcVert, VERTEXCOLORTEX2* pDestVert, WORD* pIndices, DWORD dwVert, DWORD dwFaces, float fScale )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L808) **assignment_expression** `pTempNormal = new D3DXVECTOR3[dwVert]`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L808) **new_expression** `new D3DXVECTOR3[dwVert]`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L809) **binary_expression** `i<dwVert`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L809) **for_statement** `for ( DWORD i=0; i<dwVert; i++ )`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L809) **init_declarator** `i=0`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L809) **update_expression** `i++`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L811) **assignment_expression** `pTempNormal[i] = D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L811) **call_expression** `D3DXVECTOR3 ( 0.f, 0.f, 0.f )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L816) **binary_expression** `i<dwFaces`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L816) **for_statement** `for ( DWORD i=0; i<dwFaces; i++ )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L816) **init_declarator** `i=0`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L816) **update_expression** `i++`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L818) **assignment_expression** `wVertex = pIndices[i*3+0]`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L818) **binary_expression** `i*3`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L818) **binary_expression** `i*3+0`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L819) **assignment_expression** `pTempNormal[wVertex] += pSrcVert[wVertex].vNor`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L821) **assignment_expression** `wVertex = pIndices[i*3+1]`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L821) **binary_expression** `i*3`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L821) **binary_expression** `i*3+1`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L822) **assignment_expression** `pTempNormal[wVertex] += pSrcVert[wVertex].vNor`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L824) **assignment_expression** `wVertex = pIndices[i*3+2]`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L824) **binary_expression** `i*3`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L824) **binary_expression** `i*3+2`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L825) **assignment_expression** `pTempNormal[wVertex] += pSrcVert[wVertex].vNor`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L830) **binary_expression** `i<dwVert`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L830) **for_statement** `for ( DWORD i=0; i<dwVert; i++ )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L830) **init_declarator** `i=0`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L830) **update_expression** `i++`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L832) **assignment_expression** `vTempNormal = pTempNormal[i]`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L833) **call_expression** `D3DXVec3Normalize ( &vTempNormal, &vTempNormal )`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L834) **assignment_expression** `pTempNormal[i] = D3DXVECTOR3 ( vTempNormal.x*fScale, vTempNormal.y*fScale, vTempNormal.z*fScale )`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L834) **binary_expression** `vTempNormal.x*fScale`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L834) **binary_expression** `vTempNormal.y*fScale`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L834) **binary_expression** `vTempNormal.z*fScale`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L834) **call_expression** `D3DXVECTOR3 ( vTempNormal.x*fScale, vTempNormal.y*fScale, vTempNormal.z*fScale )`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L839) **binary_expression** `i<dwVert`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L839) **for_statement** `for ( DWORD i=0; i<dwVert; i++ )`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L839) **init_declarator** `i=0`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L839) **update_expression** `i++`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L841) **assignment_expression** `pDestVert[i].vPos = pSrcVert[i].vPos + pTempNormal[i]`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L841) **binary_expression** `pSrcVert[i].vPos + pTempNormal[i]`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L846) **call_expression** `SAFE_DELETE_ARRAY ( pTempNormal )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L848) **return_statement** `return S_OK;`


### DxEffectMultiTex::SaveBuffer — [L855–893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L855-L893)

`void DxEffectMultiTex::SaveBuffer ( CSerialFile &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858) **binary_expression** `sizeof(VERTEX)*m_dwVertices`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858) **sizeof_expression** `sizeof(DWORD)`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858) **sizeof_expression** `sizeof(VERTEX)`
- [L858–859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L859) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices`
- [L858–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L860) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)`
- [L858–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L860) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3`
- [L858–861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L861) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices`
- [L858–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L862) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices +sizeof(DWORD)`
- [L858–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L862) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices +sizeof(DWORD)+sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize`
- [L858–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L863) **binary_expression** `SFile << sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices +sizeof(DWORD)+sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize +sizeof(DWORD)+sizeof(DXMATERIAL_MULTITEX)*m_cMaterials`
- [L858–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L863) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices +sizeof(DWORD)+sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize +sizeof(DWORD)`
- [L858–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L858-L863) **binary_expression** `sizeof(DWORD)+sizeof(VERTEX)*m_dwVertices +sizeof(VERTEXCOLORTEX2)*m_dwVertices +sizeof(DWORD)+sizeof(WORD)*m_dwFaces*3 +sizeof(D3DXVECTOR2)*m_dwVertices +sizeof(DWORD)+sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize +sizeof(DWORD)+sizeof(DXMATERIAL_MULTITEX)*m_cMaterials`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L859) **binary_expression** `sizeof(VERTEXCOLORTEX2)*m_dwVertices`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L859) **sizeof_expression** `sizeof(VERTEXCOLORTEX2)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L860) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L860) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L860) **sizeof_expression** `sizeof(DWORD)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L860) **sizeof_expression** `sizeof(WORD)`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L861) **binary_expression** `sizeof(D3DXVECTOR2)*m_dwVertices`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L861) **sizeof_expression** `sizeof(D3DXVECTOR2)`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L862) **binary_expression** `sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L862) **sizeof_expression** `sizeof(D3DXATTRIBUTERANGE)`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L862) **sizeof_expression** `sizeof(DWORD)`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L863) **binary_expression** `sizeof(DXMATERIAL_MULTITEX)*m_cMaterials`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L863) **sizeof_expression** `sizeof(DWORD)`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L863) **sizeof_expression** `sizeof(DXMATERIAL_MULTITEX)`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L866) **binary_expression** `SFile << m_dwVertices`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L868) **call_expression** `m_pSrcVB->Lock( 0, 0, (VOID**)&pbPoints, NULL )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L868) **cast_expression** `(VOID**)&pbPoints`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L869) **binary_expression** `sizeof(VERTEX)*m_dwVertices`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L869) **call_expression** `SFile.WriteBuffer ( pbPoints, sizeof(VERTEX)*m_dwVertices )`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L869) **sizeof_expression** `sizeof(VERTEX)`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L870) **call_expression** `m_pSrcVB->Unlock ()`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L873) **call_expression** `m_pColorVB->Lock( 0, 0, (VOID**)&pbPoints, NULL )`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L873) **cast_expression** `(VOID**)&pbPoints`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L874) **binary_expression** `sizeof(VERTEXCOLORTEX2)*m_dwVertices`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L874) **call_expression** `SFile.WriteBuffer ( pbPoints, sizeof(VERTEXCOLORTEX2)*m_dwVertices )`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L874) **sizeof_expression** `sizeof(VERTEXCOLORTEX2)`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L875) **call_expression** `m_pColorVB->Unlock ()`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L878) **binary_expression** `SFile << m_dwFaces`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L879) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pbPoints, NULL )`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L879) **cast_expression** `(VOID**)&pbPoints`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L880) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L880) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L880) **call_expression** `SFile.WriteBuffer ( pbPoints, sizeof(WORD)*m_dwFaces*3 )`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L880) **sizeof_expression** `sizeof(WORD)`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L881) **call_expression** `m_pIB->Unlock ()`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L884) **binary_expression** `sizeof(D3DXVECTOR2)*m_dwVertices`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L884) **call_expression** `SFile.WriteBuffer ( m_pTexUV, sizeof(D3DXVECTOR2)*m_dwVertices )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L884) **sizeof_expression** `sizeof(D3DXVECTOR2)`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L887) **binary_expression** `SFile << m_dwAttribTableSize`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L888) **binary_expression** `sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L888) **call_expression** `SFile.WriteBuffer ( m_pAttribTable, sizeof(D3DXATTRIBUTERANGE)*m_dwAttribTableSize )`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L888) **sizeof_expression** `sizeof(D3DXATTRIBUTERANGE)`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L891) **binary_expression** `SFile << m_cMaterials`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L892) **binary_expression** `sizeof(DXMATERIAL_MULTITEX)*m_cMaterials`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L892) **call_expression** `SFile.WriteBuffer ( m_pMaterials, sizeof(DXMATERIAL_MULTITEX)*m_cMaterials )`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L892) **sizeof_expression** `sizeof(DXMATERIAL_MULTITEX)`


### DxEffectMultiTex::LoadBufferSet — [L895–989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L895-L989)

`void DxEffectMultiTex::LoadBufferSet ( CSerialFile &SFile, DWORD dwVer, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L903) **binary_expression** `SFile >> dwSAVESIZE`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L905) **binary_expression** `dwVer > VERSION`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L905) **if_statement** `if ( dwVer > VERSION )`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L907) **call_expression** `CDebugSet::ErrorVersion( "<string>", SFile.GetFileName(), dwVer )`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L907) **call_expression** `SFile.GetFileName()`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L908) **call_expression** `SFile.GetfTell()`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L908) **init_declarator** `dwCur = SFile.GetfTell()`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L909) **binary_expression** `dwCur+dwSAVESIZE`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L909) **call_expression** `SFile.SetOffSet ( dwCur+dwSAVESIZE )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L910) **return_statement** `return;`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L913) **call_expression** `SFile.GetfTell ()`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L913) **init_declarator** `nfTell_a = SFile.GetfTell ()`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L916) **binary_expression** `SFile >> m_dwVertices`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L919) **call_expression** `SAFE_RELEASE ( m_pSrcVB )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L920) **assignment_expression** `hr = pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(VERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pSrcVB, NULL )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L920) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L920) **binary_expression** `m_dwVertices*sizeof(VERTEX)`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L920) **call_expression** `pd3dDevice->CreateVertexBuffer ( m_dwVertices*sizeof(VERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pSrcVB, NULL )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp#L920) **sizeof_expression** `sizeof(VERTEX)`
