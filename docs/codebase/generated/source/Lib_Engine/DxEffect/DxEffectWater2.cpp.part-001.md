# RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp — part 1

[Back to file index](DxEffectWater2.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L2) `../DxCommon/TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L4) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L5) `../DxEffect/DxEffectDefine.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectDefine.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L6) `../DxCommon/Collision.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L7) `../DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L8) `./DxEffectWater2.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectWater2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.h)


## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L15) **declaration** `const DWORD DxEffectWater2::D3DWATER2VERTEX::FVF = D3DFVF_XYZ\| D3DFVF_NORMAL \| D3DFVF_DIFFUSE \| D3DFVF_TEX1 ;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L16) **declaration** `const DWORD DxEffectWater2::TYPEID = DEF_EFFECT_WATER2;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L17) **declaration** `const DWORD DxEffectWater2::VERSION = 0x00000100;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L18) **declaration** `const char DxEffectWater2::NAME[] = "<string>";`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L19) **declaration** `const DWORD DxEffectWater2::FLAG = _EFF_REPLACE_AFTER;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L22) **declaration** `DWORD DxEffectWater2::m_dwEffReflect;`
- [L24–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L24-L67) **declaration** `char DxEffectWater2::m_strEffReflect[] = { "<string>" // //;transform position //;---------------------------------------------------------------------------- //; Vertex 를 뿌린다.~~~~~ㅋㅋ "<string>" //;---------------------------------------------------------------------------- //; Vertex 를 World 좌표로 이동 시킨다. // 버텍스 좌표를 World 좌표로. "<string>" "<string>" //;---------------------------------------------------------------------------- // 노멀벡터를 단위 벡터로. --- r9 에 등록 // 노멀벡터를 가져온다. "<string>" // 단위 벡터로 만들어 준다. "<string>" // "<string>" // "<string>" // // 카메라 부터 버텍스까지의 단위 벡터를 얻는다. "<string>" // 거리 계산. "<string>" // 단위 벡터 만들기 시작. "<string>" // "<string>" // "<string>" "<string>" // Texture 설정. // "<string>" // r4 = r3 (내적) 노멀벡터r9 "<string>" // r4 = 2 * r4 "<string>" // r3 - ( r4 ) * r9 "<string>" // c1.x = 1.0f };`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L69) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectWater2::m_pSavedStateBlock = NULL;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L70) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectWater2::m_pDrawStateBlock = NULL;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L71) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectWater2::m_pReflectSavedSB = NULL;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L72) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectWater2::m_pReflectSB = NULL;`


## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L13) `#endif`


## Function list
- [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L74-L79) `void DxEffectWater2::GetProperty( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L81–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L81-L92) `void DxEffectWater2::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L95–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L95-L140) `DxEffectWater2::DxEffectWater2(void) : m_d3dFillMode( D3DFILL_SOLID ), m_nCol( 10 ), m_nRow( 10 ), m_fSize( 10.0f ), m_pddsTexture( NULL ), m_pWaterFactor( NULL ), m_fWaveCycle( 9.0f ), m_fDepth( 1.75f ), m_tu( 0.0f ), m_tv( 0.0f ), m_fRefractionRate( 0.01f ), //굴정률 반영 비율 설정 변수 m_fHeightMax( 0.5f ), m_fHeightMin( -0.2f ), m_fTextureMoveVelocity( 0.001f ), m_fHeightSpeed(1.0f), m_vTextureDirection( D3DXVECTOR3( 1.0f, 0.0f, 1.0f ) ), m_bCreate( FALSE ), m_clrDiffuseMin( D3DXCOLOR( 0.3f, 0.3f, 0.8f, 0.5f ) ), m_clrDiffuseMax( D3DXCOLOR( 1.0f, 1.0f, 1.0f, 1.0f ) ), m_pVB( NULL ), m_pIB( NULL ), m_dwNumIndices( NULL ), m_dwNumVertices( NULL ), m_fElapsedTimed( 0.0f ), m_bReflectionMode( FALSE ), m_pCubeTexture(NULL), // 반사 m_nPlayType( 0 ), m_fReflectionAlpha( 0.3f )` → [`DxEffectWater2`](../../../symbols/2d.md#sym-2d68110d64523732d13401ea28b5831c03a00493)
- [L142–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L142-L145) `DxEffectWater2::~DxEffectWater2(void)` → [`~DxEffectWater2`](../../../symbols/d8.md#sym-d87e98902a43dc9b08dff0ff3d9ae439bd0ec226)
- [L149–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L149-L156) `void DxEffectWater2::SetTexture( const char *filename )` → [`SetTexture`](../../../symbols/96.md#sym-965f6c9ad8b9de1a8fdfda44d9fc75bc6ecd7be0)
- [L167–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L167-L188) `HRESULT DxEffectWater2::AdaptToDxFrame( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrame`](../../../symbols/69.md#sym-6992f3a9dc72d196c937f018edfee4142436b173)
- [L191–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L191-L208) `HRESULT DxEffectWater2::AdaptToEffList( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToEffList`](../../../symbols/28.md#sym-289344593b5a9a34cce4b7009d856a4015745fad)
- [L211–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L211-L223) `HRESULT DxEffectWater2::OneTimeSceneInit()` → [`OneTimeSceneInit`](../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L225–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L225-L254) `HRESULT DxEffectWater2::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L256–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L256-L324) `HRESULT DxEffectWater2::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateDevice`](../../../symbols/de.md#sym-de276deff051fa8de7db996639006882912c22cb)
- [L326–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L326-L337) `HRESULT DxEffectWater2::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ReleaseDevice`](../../../symbols/f9.md#sym-f949418f7280417adfaf7ab0ddc3a64d3d8a5daa)
- [L339–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L339-L357) `HRESULT DxEffectWater2::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L360–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L360-L368) `HRESULT DxEffectWater2::FinalCleanup()` → [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L371–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L371-L394) `void DxEffectWater2::SetSize(float size)` → [`SetSize`](../../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509)
- [L397–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L397-L568) `HRESULT DxEffectWater2::Init( LPDIRECT3DDEVICEQ pd3dDevice, int nRow, int nCol, int nPlayType, D3DXVECTOR3 vDirection )` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L571–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L571-L576) `float DxEffectWater2::CalculateDisplacement( float Height )` → [`CalculateDisplacement`](../../../symbols/cc.md#sym-cc4e3fb1c0c0fcf98ff9b04e3c6dc8dd673c4fc5)
- [L579–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L579-L584) `HRESULT DxEffectWater2::FrameMove( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L588–683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L588-L683) `void DxEffectWater2::ApplyWaterRenderOption(void)` → [`ApplyWaterRenderOption`](../../../symbols/b2.md#sym-b2d93dfd7d81e182633c573981fc009d1dfc20be)
- [L686–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L686-L831) `HRESULT DxEffectWater2::Render( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L834–842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L834-L842) `HRESULT DxEffectWater2::CloneData( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice )` → [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9)
- [L844–858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L844-L858) `void DxEffectWater2::GetAABBSize( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6)
- [L861–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L861-L872) `BOOL DxEffectWater2::IsDetectDivision( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L875–910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L875-L910) `void DxEffectWater2::SetNormal( WATER2VERTEX *pVertices )` → [`SetNormal`](../../../symbols/2a.md#sym-2a41bed3585bb2b569dbd92a6444e0713442b4e7)


### DxEffectWater2::GetProperty — [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L74-L79)

`void DxEffectWater2::GetProperty( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L76) **assignment_expression** `pProp = (PBYTE) &m_Property`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L76) **binary_expression** `(PBYTE) &m_Property`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L77) **assignment_expression** `dwSize = sizeof(WATER2_PROPERTY)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L77) **sizeof_expression** `sizeof(WATER2_PROPERTY)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L78) **assignment_expression** `dwVer = VERSION`


### DxEffectWater2::SetProperty — [L81–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L81-L92)

`void DxEffectWater2::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L83) **binary_expression** `dwSize == sizeof(WATER2_PROPERTY)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L83) **binary_expression** `dwVer == VERSION`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L83) **binary_expression** `dwVer == VERSION && dwSize == sizeof(WATER2_PROPERTY)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L83) **if_statement** `if( dwVer == VERSION && dwSize == sizeof(WATER2_PROPERTY) )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L83) **sizeof_expression** `sizeof(WATER2_PROPERTY)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L85) **call_expression** `memcpy( &m_Property, pProp, dwSize )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L89) **call_expression** `CDebugSet::ErrorVersion( "<string>", dwVer )`


### DxEffectWater2::DxEffectWater2 — [L95–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L95-L140)

`DxEffectWater2::DxEffectWater2(void) : m_d3dFillMode( D3DFILL_SOLID ), m_nCol( 10 ), m_nRow( 10 ), m_fSize( 10.0f ), m_pddsTexture( NULL ), m_pWaterFactor( NULL ), m_fWaveCycle( 9.0f ), m_fDepth( 1.75f ), m_tu( 0.0f ), m_tv( 0.0f ), m_fRefractionRate( 0.01f ), //굴정률 반영 비율 설정 변수 m_fHeightMax( 0.5f ), m_fHeightMin( -0.2f ), m_fTextureMoveVelocity( 0.001f ), m_fHeightSpeed(1.0f), m_vTextureDirection( D3DXVECTOR3( 1.0f, 0.0f, 1.0f ) ), m_bCreate( FALSE ), m_clrDiffuseMin( D3DXCOLOR( 0.3f, 0.3f, 0.8f, 0.5f ) ), m_clrDiffuseMax( D3DXCOLOR( 1.0f, 1.0f, 1.0f, 1.0f ) ), m_pVB( NULL ), m_pIB( NULL ), m_dwNumIndices( NULL ), m_dwNumVertices( NULL ), m_fElapsedTimed( 0.0f ), m_bReflectionMode( FALSE ), m_pCubeTexture(NULL), // 반사 m_nPlayType( 0 ), m_fReflectionAlpha( 0.3f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L111) **call_expression** `D3DXVECTOR3( 1.0f, 0.0f, 1.0f )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L113) **call_expression** `D3DXCOLOR( 0.3f, 0.3f, 0.8f, 0.5f )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L114) **call_expression** `D3DXCOLOR( 1.0f, 1.0f, 1.0f, 1.0f )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L126) **call_expression** `StringCchCopy( m_szTexture, MAX_PATH, "<string>" )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L129) **call_expression** `StringCchCopy( m_szEnvTexture1, MAX_PATH, "<string>" )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L130) **call_expression** `StringCchCopy( m_szEnvTexture2, MAX_PATH, "<string>" )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L131) **call_expression** `StringCchCopy( m_szEnvTexture3, MAX_PATH, "<string>" )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L132) **call_expression** `StringCchCopy( m_szEnvTexture4, MAX_PATH, "<string>" )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L133) **call_expression** `StringCchCopy( m_szEnvTexture5, MAX_PATH, "<string>" )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L134) **call_expression** `StringCchCopy( m_szEnvTexture6, MAX_PATH, "<string>" )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L136) **call_expression** `UseAffineMatrix()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L137) **call_expression** `D3DXMatrixIdentity ( &m_matFrameComb )`


### DxEffectWater2::~DxEffectWater2 — [L142–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L142-L145)

`DxEffectWater2::~DxEffectWater2(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L144) **call_expression** `CleanUp()`


### DxEffectWater2::SetTexture — [L149–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L149-L156)

`void DxEffectWater2::SetTexture( const char *filename )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L151) **call_expression** `TextureManager::ReleaseTexture( m_szTexture, m_pddsTexture )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L153) **assignment_expression** `m_pddsTexture = NULL`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L154) **call_expression** `StringCchCopy( m_szTexture, MAX_PATH, filename )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L155) **call_expression** `TextureManager::LoadTexture( m_szTexture, m_pd3dDevice, m_pddsTexture, 0, 0 )`


### DxEffectWater2::AdaptToDxFrame — [L167–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L167-L188)

`HRESULT DxEffectWater2::AdaptToDxFrame( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L169) **if_statement** `if( !pFrame )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L169) **return_statement** `return S_OK;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L169) **unary_expression** `!pFrame`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L171) **assignment_expression** `m_pAdaptFrame = pFrame`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L172) **assignment_expression** `m_matFrameComb = pFrame->matCombined`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L174) **assignment_expression** `this->pLocalFrameEffNext = pFrame->pEffect`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L175) **assignment_expression** `pFrame->pEffect = this`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L177) **call_expression** `GASSERT( pFrame->szName )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L178) **if_statement** `if( pFrame->szName )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L180) **call_expression** `SAFE_DELETE_ARRAY( m_szAdaptFrame )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L181) **binary_expression** `strlen(pFrame->szName)+1`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L181) **call_expression** `strlen(pFrame->szName)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L181) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L182) **assignment_expression** `m_szAdaptFrame = new char[ nStrLen ]`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L182) **new_expression** `new char[ nStrLen ]`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L184) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L187) **return_statement** `return S_OK;`


### DxEffectWater2::AdaptToEffList — [L191–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L191-L208)

`HRESULT DxEffectWater2::AdaptToEffList( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L193) **call_expression** `GASSERT( pFrame )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L195) **assignment_expression** `m_pAdaptFrame = NULL`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L196) **assignment_expression** `m_matFrameComb = pFrame->matCombined`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L198) **if_statement** `if( pFrame->szName )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L200) **call_expression** `SAFE_DELETE_ARRAY( m_szAdaptFrame )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L201) **binary_expression** `strlen(pFrame->szName)+1`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L201) **call_expression** `strlen(pFrame->szName)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L201) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L202) **assignment_expression** `m_szAdaptFrame = new char[ nStrLen ]`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L202) **new_expression** `new char[ nStrLen ]`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L204) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L207) **return_statement** `return S_OK;`


### DxEffectWater2::OneTimeSceneInit — [L211–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L211-L223)

`HRESULT DxEffectWater2::OneTimeSceneInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L213) **init_declarator** `hr = S_OK`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L215) **assignment_expression** `m_dwNumVertices = (m_nCol+1)*(m_nRow+1)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L215) **binary_expression** `(m_nCol+1)*(m_nRow+1)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L215) **binary_expression** `m_nCol+1`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L215) **binary_expression** `m_nRow+1`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L216) **assignment_expression** `m_dwNumIndices = m_nCol*m_nRow*6`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L216) **binary_expression** `m_nCol*m_nRow`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L216) **binary_expression** `m_nCol*m_nRow*6`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L217) **assignment_expression** `m_pWaterFactor = new WATERFACTOR[ m_dwNumVertices ]`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L217) **new_expression** `new WATERFACTOR[ m_dwNumVertices ]`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L218) **binary_expression** `m_pWaterFactor == NULL`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L218) **if_statement** `if( m_pWaterFactor == NULL )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L218) **return_statement** `return ERROR_OUTOFMEMORY;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L220) **binary_expression** `sizeof(m_pWaterFactor)*m_dwNumVertices`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L220) **call_expression** `memset( m_pWaterFactor, 0, sizeof(m_pWaterFactor)*m_dwNumVertices )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L220) **sizeof_expression** `sizeof(m_pWaterFactor)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L222) **return_statement** `return hr;`


### DxEffectWater2::InitDeviceObjects — [L225–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L225-L254)

`HRESULT DxEffectWater2::InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L227) **init_declarator** `hr = S_OK`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L228) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L231) **call_expression** `TextureManager::LoadTexture( m_szTexture, m_pd3dDevice, m_pddsTexture, 0, 0 )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L233) **assignment_expression** `hr = Init( pd3dDevice, m_nRow, m_nCol, m_nPlayType, m_vTextureDirection )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L233) **call_expression** `Init( pd3dDevice, m_nRow, m_nCol, m_nPlayType, m_vTextureDirection )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L234) **call_expression** `FAILED(hr)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L234) **if_statement** `if( FAILED(hr) )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L234) **return_statement** `return hr;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L236) **call_expression** `memset( &m_Material, 0, sizeof(D3DMATERIALQ))`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L236) **sizeof_expression** `sizeof(D3DMATERIALQ)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L237) **assignment_expression** `m_Material.Diffuse.r = 1.0f`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L238) **assignment_expression** `m_Material.Diffuse.g = 1.0f`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L239) **assignment_expression** `m_Material.Diffuse.b = 1.0f`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L240) **assignment_expression** `m_Material.Ambient = m_Material.Specular = m_Material.Diffuse`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L240) **assignment_expression** `m_Material.Specular = m_Material.Diffuse`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L253) **return_statement** `return S_OK;`


### DxEffectWater2::CreateDevice — [L256–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L256-L324)

`HRESULT DxEffectWater2::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L258) **init_declarator** `pCode = NULL`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L285) **binary_expression** `which < 2`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L285) **for_statement** `for( UINT which = 0 ; which < 2 ; which++ )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L285) **init_declarator** `which = 0`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L285) **update_expression** `which++`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L287) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L291) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L292) **call_expression** `pd3dDevice->SetRenderState( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L293) **call_expression** `pd3dDevice->SetRenderState( D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L295) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1 )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L296) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L298) **binary_expression** `which == 0`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L298) **call_expression** `pd3dDevice->EndStateBlock( &m_pSavedStateBlock )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L298) **if_statement** `if( which == 0 )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L299) **call_expression** `pd3dDevice->EndStateBlock( &m_pDrawStateBlock )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L302) **binary_expression** `which < 2`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L302) **for_statement** `for( UINT which = 0 ; which < 2 ; which++ )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L302) **init_declarator** `which = 0`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L302) **update_expression** `which++`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L304) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L308) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L309) **call_expression** `pd3dDevice->SetRenderState( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L310) **call_expression** `pd3dDevice->SetRenderState( D3DRS_DESTBLEND, D3DBLEND_ONE )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L312) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L313) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L314) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L316) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1 )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L317) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L319) **binary_expression** `which == 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L319) **call_expression** `pd3dDevice->EndStateBlock( &m_pReflectSavedSB )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L319) **if_statement** `if( which == 0 )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L320) **call_expression** `pd3dDevice->EndStateBlock( &m_pReflectSB )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L323) **return_statement** `return S_OK;`


### DxEffectWater2::ReleaseDevice — [L326–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L326-L337)

`HRESULT DxEffectWater2::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L330) **call_expression** `SAFE_RELEASE( m_pSavedStateBlock )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L331) **call_expression** `SAFE_RELEASE( m_pDrawStateBlock )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L333) **call_expression** `SAFE_RELEASE( m_pReflectSavedSB )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L334) **call_expression** `SAFE_RELEASE( m_pReflectSB )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L336) **return_statement** `return S_OK;`


### DxEffectWater2::DeleteDeviceObjects — [L339–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L339-L357)

`HRESULT DxEffectWater2::DeleteDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L341) **init_declarator** `hr = S_OK`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L343) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L344) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L346) **call_expression** `TextureManager::ReleaseTexture( m_szTexture, m_pddsTexture )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L356) **return_statement** `return hr;`


### DxEffectWater2::FinalCleanup — [L360–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L360-L368)

`HRESULT DxEffectWater2::FinalCleanup()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L362) **call_expression** `SAFE_DELETE_ARRAY( m_pWaterFactor )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L364) **call_expression** `SAFE_RELEASE( m_pVB )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L365) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L367) **return_statement** `return S_OK;`


### DxEffectWater2::SetSize — [L371–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L371-L394)

`void DxEffectWater2::SetSize(float size)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L373) **assignment_expression** `m_fSize = size`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L376) **call_expression** `FAILED( m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL ) )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L376) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L376) **cast_expression** `(VOID**)&pVertices`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L376) **if_statement** `if( FAILED( m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL ) ) )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L378) **binary_expression** `MB_OK \| MB_ICONERROR`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L378) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK \| MB_ICONERROR )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L379) **return_statement** `return ;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L382) **binary_expression** `z <= m_nRow`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L382) **for_statement** `for( int z = 0 ; z <= m_nRow ; z++ )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L382) **init_declarator** `z = 0`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L382) **update_expression** `z++`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L384) **binary_expression** `x <= m_nCol`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L384) **for_statement** `for( int x = 0 ; x <= m_nCol ; x++ )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L384) **init_declarator** `x = 0`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L384) **update_expression** `x++`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L387) **assignment_expression** `pVertices->vertex.x = (float)-size*m_nCol*0.5f + size*x`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L387) **binary_expression** `(float)-size*m_nCol`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L387) **binary_expression** `(float)-size*m_nCol*0.5f`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L387) **binary_expression** `(float)-size*m_nCol*0.5f + size*x`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L387) **binary_expression** `size*x`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L387) **cast_expression** `(float)-size`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L387) **unary_expression** `-size`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L388) **assignment_expression** `pVertices->vertex.z = (float)-size*m_nRow*0.5f + size*z`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L388) **binary_expression** `(float)-size*m_nRow`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L388) **binary_expression** `(float)-size*m_nRow*0.5f`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L388) **binary_expression** `(float)-size*m_nRow*0.5f + size*z`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L388) **binary_expression** `size*z`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L388) **cast_expression** `(float)-size`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L388) **unary_expression** `-size`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L389) **update_expression** `pVertices++`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L393) **call_expression** `m_pVB->Unlock()`


### DxEffectWater2::Init — [L397–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L397-L568)

`HRESULT DxEffectWater2::Init( LPDIRECT3DDEVICEQ pd3dDevice, int nRow, int nCol, int nPlayType, D3DXVECTOR3 vDirection )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L400) **assignment_expression** `m_nCol = nCol`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L401) **assignment_expression** `m_nRow = nRow`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L402) **assignment_expression** `m_pd3dDevice = pd3dDevice`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L403) **assignment_expression** `m_vTextureDirection = vDirection`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L407) **call_expression** `SAFE_RELEASE ( m_pVB )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L408) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L408) **binary_expression** `m_dwNumVertices*sizeof(D3DWATER2VERTEX)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L408) **if_statement** `if( FAILED( m_pd3dDevice->CreateVertexBuffer( m_dwNumVertices*sizeof(D3DWATER2VERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, D3DWATER2VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL ) ))`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L408) **sizeof_expression** `sizeof(D3DWATER2VERTEX)`
- [L408–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L408-L409) **call_expression** `FAILED( m_pd3dDevice->CreateVertexBuffer( m_dwNumVertices*sizeof(D3DWATER2VERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, D3DWATER2VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL ) )`
- [L408–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L408-L409) **call_expression** `m_pd3dDevice->CreateVertexBuffer( m_dwNumVertices*sizeof(D3DWATER2VERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, D3DWATER2VERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pVB, NULL )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L411) **binary_expression** `MB_OK \| MB_ICONERROR`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L411) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK \| MB_ICONERROR )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L412) **return_statement** `return E_FAIL;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L417) **call_expression** `FAILED( m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL ) )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L417) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L417) **cast_expression** `(VOID**)&pVertices`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L417) **if_statement** `if( FAILED( m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL ) ) )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L419) **binary_expression** `MB_OK \| MB_ICONERROR`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L419) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK \| MB_ICONERROR )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L420) **return_statement** `return E_FAIL;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L423) **assignment_expression** `temp = pVertices`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L425) **binary_expression** `z <= m_nRow`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L425) **for_statement** `for( int z = 0 ; z <= m_nRow ; z++ )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L425) **init_declarator** `z = 0`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L425) **update_expression** `z++`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L427) **binary_expression** `x <= m_nCol`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L427) **for_statement** `for( int x = 0 ; x <= m_nCol ; x++ )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L427) **init_declarator** `x = 0`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L427) **update_expression** `x++`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L430) **assignment_expression** `pVertices->vertex.x = (float)-m_fSize*m_nCol*0.5f + m_fSize*x`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L430) **binary_expression** `(float)-m_fSize*m_nCol`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L430) **binary_expression** `(float)-m_fSize*m_nCol*0.5f`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L430) **binary_expression** `(float)-m_fSize*m_nCol*0.5f + m_fSize*x`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L430) **binary_expression** `m_fSize*x`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L430) **cast_expression** `(float)-m_fSize`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L430) **unary_expression** `-m_fSize`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L431) **assignment_expression** `pVertices->vertex.y = 0.0f`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L432) **assignment_expression** `pVertices->vertex.z = (float)-m_fSize*m_nRow*0.5f + m_fSize*z`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L432) **binary_expression** `(float)-m_fSize*m_nRow`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L432) **binary_expression** `(float)-m_fSize*m_nRow*0.5f`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L432) **binary_expression** `(float)-m_fSize*m_nRow*0.5f + m_fSize*z`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L432) **binary_expression** `m_fSize*z`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L432) **cast_expression** `(float)-m_fSize`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L432) **unary_expression** `-m_fSize`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L434) **assignment_expression** `pVertices->tu = (float)x/(float)m_nRow`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L434) **binary_expression** `(float)x/(float)m_nRow`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L434) **cast_expression** `(float)m_nRow`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L434) **cast_expression** `(float)x`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L435) **assignment_expression** `pVertices->tv = (float)z/(float)m_nCol`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L435) **binary_expression** `(float)z/(float)m_nCol`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L435) **cast_expression** `(float)m_nCol`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L435) **cast_expression** `(float)z`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L436) **assignment_expression** `pVertices->diffuse = D3DCOLOR_RGBA( 255, 255, 255, 255 )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L436) **call_expression** `D3DCOLOR_RGBA( 255, 255, 255, 255 )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L438) **assignment_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition = pVertices->vertex`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L438) **binary_expression** `m_nCol+1`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L438) **binary_expression** `x + z*(m_nCol+1)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L438) **binary_expression** `z*(m_nCol+1)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L439) **assignment_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].vVelocity = D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L439) **binary_expression** `m_nCol+1`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L439) **binary_expression** `x + z*(m_nCol+1)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L439) **binary_expression** `z*(m_nCol+1)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L439) **call_expression** `D3DXVECTOR3( 0.0f, 0.0f, 0.0f )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L440) **assignment_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].tu0 = pVertices->tu`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L440) **binary_expression** `m_nCol+1`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L440) **binary_expression** `x + z*(m_nCol+1)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L440) **binary_expression** `z*(m_nCol+1)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L441) **assignment_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].tv0 = pVertices->tv`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L441) **binary_expression** `m_nCol+1`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L441) **binary_expression** `x + z*(m_nCol+1)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L441) **binary_expression** `z*(m_nCol+1)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L442) **update_expression** `pVertices++`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L446) **call_expression** `SetNormal( temp )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L447) **call_expression** `m_pVB->Unlock()`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L451) **switch_statement** `switch( nPlayType )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L453) **case_statement** `case 0`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L456) **assignment_expression** `fTempX = D3DX_PI*((m_fWaveCycle)/(float)(m_nCol*m_nRow))`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L456) **binary_expression** `(m_fWaveCycle)/(float)(m_nCol*m_nRow)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L456) **binary_expression** `D3DX_PI*((m_fWaveCycle)/(float)(m_nCol*m_nRow))`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L456) **binary_expression** `m_nCol*m_nRow`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L456) **cast_expression** `(float)(m_nCol*m_nRow)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L457) **binary_expression** `z <= m_nRow`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L457) **for_statement** `for( int z = 0 ; z <= m_nRow ; z++ )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L457) **init_declarator** `z = 0`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L457) **update_expression** `z++`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L459) **binary_expression** `x <= m_nCol`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L459) **for_statement** `for( int x = 0 ; x <= m_nCol ; x++ )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L459) **init_declarator** `x = 0`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L459) **update_expression** `x++`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L461) **assignment_expression** `fX = (x + z*(m_nCol+1))*fTempX`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L461) **binary_expression** `(x + z*(m_nCol+1))*fTempX`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L461) **binary_expression** `m_nCol+1`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L461) **binary_expression** `x + z*(m_nCol+1)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L461) **binary_expression** `z*(m_nCol+1)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **assignment_expression** `m_pWaterFactor[ x + z*(m_nCol+1)].vVelocity.y = sinf(fX)*m_fHeightSpeed + (float)rand()/(float)RAND_MAX*0.25f`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **binary_expression** `(float)rand()/(float)RAND_MAX`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **binary_expression** `(float)rand()/(float)RAND_MAX*0.25f`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **binary_expression** `m_nCol+1`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **binary_expression** `sinf(fX)*m_fHeightSpeed`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **binary_expression** `sinf(fX)*m_fHeightSpeed + (float)rand()/(float)RAND_MAX*0.25f`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **binary_expression** `x + z*(m_nCol+1)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **binary_expression** `z*(m_nCol+1)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **call_expression** `rand()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **call_expression** `sinf(fX)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **cast_expression** `(float)RAND_MAX`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L462) **cast_expression** `(float)rand()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L465) **break_statement** `break;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L468) **case_statement** `case 1`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L470) **binary_expression** `z <= m_nRow`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L470) **for_statement** `for( int z = 0 ; z <= m_nRow ; z++ )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L470) **init_declarator** `z = 0`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L470) **update_expression** `z++`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L472) **binary_expression** `x <= m_nCol`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L472) **for_statement** `for( int x = 0 ; x <= m_nCol ; x++ )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L472) **init_declarator** `x = 0`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L472) **update_expression** `x++`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **assignment_expression** `xr = (float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `m_nCol+1`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `m_nCol/2`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `m_nCol/2 + m_nRow/2*(m_nCol+1)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `m_nRow/2`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `m_nRow/2*(m_nCol+1)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `x + z*(m_nCol+1)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **binary_expression** `z*(m_nCol+1)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **call_expression** `fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L474) **cast_expression** `(float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **assignment_expression** `zr = (float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `m_nCol+1`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `m_nCol/2`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `m_nCol/2 + m_nRow/2*(m_nCol+1)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `m_nRow/2`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `m_nRow/2*(m_nCol+1)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `x + z*(m_nCol+1)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **binary_expression** `z*(m_nCol+1)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **call_expression** `fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L475) **cast_expression** `(float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L476) **assignment_expression** `rr = sqrtf( xr*xr + zr*zr )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L476) **binary_expression** `xr*xr`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L476) **binary_expression** `xr*xr + zr*zr`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L476) **binary_expression** `zr*zr`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L476) **call_expression** `sqrtf( xr*xr + zr*zr )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L479) **assignment_expression** `m_pWaterFactor[ x + z*(m_nCol + 1) ].vVelocity.y = rr*m_fHeightSpeed*0.01f`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L479) **binary_expression** `m_nCol + 1`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L479) **binary_expression** `rr*m_fHeightSpeed`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L479) **binary_expression** `rr*m_fHeightSpeed*0.01f`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L479) **binary_expression** `x + z*(m_nCol + 1)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L479) **binary_expression** `z*(m_nCol + 1)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L482) **break_statement** `break;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L485) **case_statement** `case 2`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **binary_expression** `m_nCol+1`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **binary_expression** `m_nCol/2`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **binary_expression** `m_nCol/2 + m_nRow/2*(m_nCol+1)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **binary_expression** `m_nRow/2`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **binary_expression** `m_nRow/2*(m_nCol+1)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **binary_expression** `m_pWaterFactor[0].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **call_expression** `fabs( m_pWaterFactor[0].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **cast_expression** `(float)fabs( m_pWaterFactor[0].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L487) **init_declarator** `fMaxLength = (float)fabs( m_pWaterFactor[0].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L489) **binary_expression** `z <= m_nRow`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L489) **for_statement** `for( int z = 0 ; z <= m_nRow ; z++ )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L489) **init_declarator** `z = 0`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L489) **update_expression** `z++`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L491) **binary_expression** `x <= m_nCol`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L491) **for_statement** `for( int x = 0 ; x <= m_nCol ; x++ )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L491) **init_declarator** `x = 0`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L491) **update_expression** `x++`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **assignment_expression** `xrr = (float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `m_nCol+1`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `m_nCol/2`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `m_nCol/2 + m_nRow/2*(m_nCol+1)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `m_nRow/2`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `m_nRow/2*(m_nCol+1)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `x + z*(m_nCol+1)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **binary_expression** `z*(m_nCol+1)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **call_expression** `fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L493) **cast_expression** `(float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.x - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.x )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **assignment_expression** `zrr = (float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `m_nCol+1`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `m_nCol/2`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `m_nCol/2 + m_nRow/2*(m_nCol+1)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `m_nRow/2`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `m_nRow/2*(m_nCol+1)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `x + z*(m_nCol+1)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **binary_expression** `z*(m_nCol+1)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **call_expression** `fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L494) **cast_expression** `(float)fabs( m_pWaterFactor[ x + z*(m_nCol+1) ].vPosition.z - m_pWaterFactor[m_nCol/2 + m_nRow/2*(m_nCol+1)].vPosition.z )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L495) **assignment_expression** `xrr = fMaxLength - xrr`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L495) **binary_expression** `fMaxLength - xrr`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L496) **assignment_expression** `zrr = fMaxLength - zrr`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L496) **binary_expression** `fMaxLength - zrr`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L498) **assignment_expression** `rrr = sqrtf( xrr*xrr + zrr*zrr )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L498) **binary_expression** `xrr*xrr`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L498) **binary_expression** `xrr*xrr + zrr*zrr`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L498) **binary_expression** `zrr*zrr`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L498) **call_expression** `sqrtf( xrr*xrr + zrr*zrr )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L501) **assignment_expression** `m_pWaterFactor[ x + z*(m_nCol + 1) ].vVelocity.y = rrr*m_fHeightSpeed*0.01f`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L501) **binary_expression** `m_nCol + 1`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L501) **binary_expression** `rrr*m_fHeightSpeed`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L501) **binary_expression** `rrr*m_fHeightSpeed*0.01f`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L501) **binary_expression** `x + z*(m_nCol + 1)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L501) **binary_expression** `z*(m_nCol + 1)`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L505) **break_statement** `break;`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L533) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L534) **binary_expression** `m_dwNumIndices*sizeof(WORD)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L534) **if_statement** `if( FAILED( m_pd3dDevice->CreateIndexBuffer( m_dwNumIndices*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )))`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L534) **sizeof_expression** `sizeof(WORD)`
- [L534–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L534-L535) **call_expression** `FAILED( m_pd3dDevice->CreateIndexBuffer( m_dwNumIndices*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL ))`
- [L534–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L534-L535) **call_expression** `m_pd3dDevice->CreateIndexBuffer( m_dwNumIndices*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L537) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L538) **return_statement** `return E_FAIL;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L541) **binary_expression** `m_dwNumIndices*sizeof(WORD)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L541) **call_expression** `FAILED( m_pIB->Lock( 0, m_dwNumIndices*sizeof(WORD), (VOID**)&pIndices, 0 ) )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L541) **call_expression** `m_pIB->Lock( 0, m_dwNumIndices*sizeof(WORD), (VOID**)&pIndices, 0 )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L541) **cast_expression** `(VOID**)&pIndices`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L541) **if_statement** `if( FAILED( m_pIB->Lock( 0, m_dwNumIndices*sizeof(WORD), (VOID**)&pIndices, 0 ) ) )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L541) **sizeof_expression** `sizeof(WORD)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L543) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L544) **return_statement** `return E_FAIL;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L547) **binary_expression** `z1 < (DWORD)m_nRow`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L547) **cast_expression** `(DWORD)m_nRow`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L547) **for_statement** `for( DWORD z1 = 0 ; z1 < (DWORD)m_nRow ; z1++ )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L547) **init_declarator** `z1 = 0`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L547) **update_expression** `z1++`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L549) **binary_expression** `x1 < (DWORD)m_nCol`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L549) **cast_expression** `(DWORD)m_nCol`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L549) **for_statement** `for( DWORD x1 = 0 ; x1 < (DWORD)m_nCol ; x1++ )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L549) **init_declarator** `x1 = 0`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L549) **update_expression** `x1++`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L551) **binary_expression** `m_nCol+1`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L551) **binary_expression** `x1 + z1*(m_nCol+1)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L551) **binary_expression** `z1*(m_nCol+1)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L551) **init_declarator** `vtx = x1 + z1*(m_nCol+1)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L552) **assignment_expression** `*pIndices++ = (WORD)(vtx+0)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L552) **binary_expression** `vtx+0`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L552) **call_expression** `(WORD)(vtx+0)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L552) **update_expression** `pIndices++`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L553) **assignment_expression** `*pIndices++ = (WORD)(vtx+(m_nCol+1))`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L553) **binary_expression** `m_nCol+1`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L553) **binary_expression** `vtx+(m_nCol+1)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L553) **call_expression** `(WORD)(vtx+(m_nCol+1))`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L553) **update_expression** `pIndices++`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L554) **assignment_expression** `*pIndices++ = (WORD)(vtx+1)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L554) **binary_expression** `vtx+1`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L554) **call_expression** `(WORD)(vtx+1)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L554) **update_expression** `pIndices++`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L555) **assignment_expression** `*pIndices++ = (WORD)(vtx+1)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L555) **binary_expression** `vtx+1`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L555) **call_expression** `(WORD)(vtx+1)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L555) **update_expression** `pIndices++`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L556) **assignment_expression** `*pIndices++ = (WORD)(vtx+0+(m_nCol+1))`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L556) **binary_expression** `m_nCol+1`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L556) **binary_expression** `vtx+0`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L556) **binary_expression** `vtx+0+(m_nCol+1)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L556) **call_expression** `(WORD)(vtx+0+(m_nCol+1))`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L556) **update_expression** `pIndices++`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L557) **assignment_expression** `*pIndices++ = (WORD)(vtx+1+(m_nCol+1))`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L557) **binary_expression** `m_nCol+1`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L557) **binary_expression** `vtx+1`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L557) **binary_expression** `vtx+1+(m_nCol+1)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L557) **call_expression** `(WORD)(vtx+1+(m_nCol+1))`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L557) **update_expression** `pIndices++`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L561) **call_expression** `m_pIB->Unlock()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L562) **assignment_expression** `m_bCreate = TRUE`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L565) **call_expression** `D3DXVec3Normalize( &m_vTextureDirection, &m_vTextureDirection )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L567) **return_statement** `return S_OK;`


### DxEffectWater2::CalculateDisplacement — [L571–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L571-L576)

`float DxEffectWater2::CalculateDisplacement( float Height )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L573) **call_expression** `atan( Height )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L573) **cast_expression** `(float)atan( Height )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L573) **init_declarator** `angle = (float)atan( Height )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L574) **binary_expression** `sin(angle)/1.333f`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L574) **call_expression** `asin(sin(angle)/1.333f )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L574) **call_expression** `sin(angle)`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L574) **cast_expression** `(float)asin(sin(angle)/1.333f )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L574) **init_declarator** `beamangle = (float)asin(sin(angle)/1.333f )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L575) **binary_expression** `Height+m_fDepth`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L575) **binary_expression** `tan(beamangle)*(Height+m_fDepth)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L575) **call_expression** `tan(beamangle)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L575) **cast_expression** `(float)(tan(beamangle)*(Height+m_fDepth))`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L575) **return_statement** `return (float)(tan(beamangle)*(Height+m_fDepth));`


### DxEffectWater2::FrameMove — [L579–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L579-L584)

`HRESULT DxEffectWater2::FrameMove( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L581) **assignment_expression** `m_fElapsedTimed = fElapsedTime`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L583) **return_statement** `return S_OK;`


### DxEffectWater2::ApplyWaterRenderOption — [L588–683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L588-L683)

`void DxEffectWater2::ApplyWaterRenderOption(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L590) **if_statement** `if( !m_bCreate )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L590) **return_statement** `return ;`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L590) **unary_expression** `!m_bCreate`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L600) **call_expression** `FAILED( m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL ) )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L600) **call_expression** `m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L600) **cast_expression** `(VOID**)&pVertices`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L600) **if_statement** `if( FAILED( m_pVB->Lock( 0, 0, (VOID**)&pVertices, NULL ) ) )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L602) **binary_expression** `MB_OK \| MB_ICONERROR`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L602) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK \| MB_ICONERROR )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L603) **return_statement** `return ;`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L606) **binary_expression** `z <= m_nRow`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L606) **for_statement** `for( int z = 0 ; z <= m_nRow ; z++ )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L606) **init_declarator** `z = 0`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L606) **update_expression** `z++`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L609) **binary_expression** `x <= m_nCol`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L609) **for_statement** `for( int x = 0 ; x <= m_nCol ; x++ )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L609) **init_declarator** `x = 0`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L609) **update_expression** `x++`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L613) **assignment_expression** `pWaterFactor = &m_pWaterFactor[ x + z*( m_nCol + 1 ) ]`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L613) **binary_expression** `m_nCol + 1`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L613) **binary_expression** `x + z*( m_nCol + 1 )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L613) **binary_expression** `z*( m_nCol + 1 )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L614) **assignment_expression** `pWaterFactor->vPosition += pWaterFactor->vVelocity * m_fElapsedTimed`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L614) **binary_expression** `pWaterFactor->vVelocity * m_fElapsedTimed`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L617) **assignment_expression** `vPosition = pWaterFactor->vPosition`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L620) **binary_expression** `(vPosition.y < m_fHeightMin ) \|\| (vPosition.y > m_fHeightMax )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L620) **binary_expression** `vPosition.y < m_fHeightMin`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L620) **binary_expression** `vPosition.y > m_fHeightMax`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L620) **if_statement** `if( (vPosition.y < m_fHeightMin ) \|\| (vPosition.y > m_fHeightMax ) )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L622) **assignment_expression** `pWaterFactor->vPosition.y -= pWaterFactor->vVelocity.y*m_fElapsedTimed`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L622) **binary_expression** `pWaterFactor->vVelocity.y*m_fElapsedTimed`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L623) **assignment_expression** `pWaterFactor->vVelocity.y = -1.0f*pWaterFactor->vVelocity.y`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L623) **binary_expression** `-1.0f*pWaterFactor->vVelocity.y`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L624) **assignment_expression** `pVertices[z*(m_nCol+1) + x].vertex.y = pWaterFactor->vPosition.y`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L624) **binary_expression** `m_nCol+1`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L624) **binary_expression** `z*(m_nCol+1)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L624) **binary_expression** `z*(m_nCol+1) + x`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L627) **assignment_expression** `pVertices[z*(m_nCol+1) + x].vertex = pWaterFactor->vPosition`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L627) **binary_expression** `m_nCol+1`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L627) **binary_expression** `z*(m_nCol+1)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L627) **binary_expression** `z*(m_nCol+1) + x`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L630) **assignment_expression** `fRefraction = CalculateDisplacement( (float)fabs(pVertices[z*(m_nCol+1)+x].vertex.y) )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L630) **binary_expression** `m_nCol+1`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L630) **binary_expression** `z*(m_nCol+1)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L630) **binary_expression** `z*(m_nCol+1)+x`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L630) **call_expression** `CalculateDisplacement( (float)fabs(pVertices[z*(m_nCol+1)+x].vertex.y) )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L630) **call_expression** `fabs(pVertices[z*(m_nCol+1)+x].vertex.y)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L630) **cast_expression** `(float)fabs(pVertices[z*(m_nCol+1)+x].vertex.y)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L634) **assignment_expression** `m_tu += -1.0f*m_vTextureDirection.x*( m_fTextureMoveVelocity*m_fElapsedTimed)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L634) **binary_expression** `-1.0f*m_vTextureDirection.x`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L634) **binary_expression** `-1.0f*m_vTextureDirection.x*( m_fTextureMoveVelocity*m_fElapsedTimed)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L634) **binary_expression** `m_fTextureMoveVelocity*m_fElapsedTimed`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L635) **assignment_expression** `m_tv += -1.0f*m_vTextureDirection.z*( m_fTextureMoveVelocity*m_fElapsedTimed )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L635) **binary_expression** `-1.0f*m_vTextureDirection.z`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L635) **binary_expression** `-1.0f*m_vTextureDirection.z*( m_fTextureMoveVelocity*m_fElapsedTimed )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L635) **binary_expression** `m_fTextureMoveVelocity*m_fElapsedTimed`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L638) **assignment_expression** `m_tu -= 1.0f`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L638) **binary_expression** `m_tu > 1.0f`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L638) **if_statement** `if( m_tu > 1.0f )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L639) **assignment_expression** `m_tu += 1.0f`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L639) **binary_expression** `m_tu < -1.0f`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L639) **if_statement** `if( m_tu < -1.0f )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L640) **assignment_expression** `m_tv -= 1.0f`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L640) **binary_expression** `m_tv > 1.0f`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L640) **if_statement** `if( m_tv > 1.0f )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L641) **assignment_expression** `m_tv += 1.0f`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L641) **binary_expression** `m_tv < -1.0f`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L641) **if_statement** `if( m_tv < -1.0f )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L644) **assignment_expression** `pVertices[z*(m_nCol+1) + x].tu = pWaterFactor->tu0 + m_tu + fRefraction*m_fRefractionRate`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L644) **binary_expression** `fRefraction*m_fRefractionRate`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L644) **binary_expression** `m_nCol+1`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L644) **binary_expression** `pWaterFactor->tu0 + m_tu`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L644) **binary_expression** `pWaterFactor->tu0 + m_tu + fRefraction*m_fRefractionRate`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L644) **binary_expression** `z*(m_nCol+1)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L644) **binary_expression** `z*(m_nCol+1) + x`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L645) **assignment_expression** `pVertices[z*(m_nCol+1) + x].tv = pWaterFactor->tv0 + m_tv + fRefraction*m_fRefractionRate`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L645) **binary_expression** `fRefraction*m_fRefractionRate`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L645) **binary_expression** `m_nCol+1`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L645) **binary_expression** `pWaterFactor->tv0 + m_tv`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L645) **binary_expression** `pWaterFactor->tv0 + m_tv + fRefraction*m_fRefractionRate`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L645) **binary_expression** `z*(m_nCol+1)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L645) **binary_expression** `z*(m_nCol+1) + x`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L648) **assignment_expression** `fDiffuseRate = (( pWaterFactor->vPosition.y - m_fHeightMin ) / (float)fabs( m_fHeightMax - m_fHeightMin ))`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L648) **binary_expression** `( pWaterFactor->vPosition.y - m_fHeightMin ) / (float)fabs( m_fHeightMax - m_fHeightMin )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L648) **binary_expression** `m_fHeightMax - m_fHeightMin`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L648) **binary_expression** `pWaterFactor->vPosition.y - m_fHeightMin`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L648) **call_expression** `fabs( m_fHeightMax - m_fHeightMin )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L648) **cast_expression** `(float)fabs( m_fHeightMax - m_fHeightMin )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L650) **call_expression** `D3DXColorLerp( &clrDiffuse, &m_clrDiffuseMin, &m_clrDiffuseMax, fDiffuseRate )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L652) **assignment_expression** `pVertices[z*(m_nCol+1) + x].diffuse = clrDiffuse`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L652) **binary_expression** `m_nCol+1`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L652) **binary_expression** `z*(m_nCol+1)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L652) **binary_expression** `z*(m_nCol+1) + x`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L656) **assignment_expression** `zminus = (z-1) < 0 ? z : z-1`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L656) **binary_expression** `(z-1) < 0`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L656) **binary_expression** `z-1`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L656) **conditional_expression** `(z-1) < 0 ? z : z-1`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L657) **assignment_expression** `zplus = (z+1) > m_nRow ? m_nRow : z+1`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L657) **binary_expression** `(z+1) > m_nRow`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L657) **binary_expression** `z+1`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L657) **conditional_expression** `(z+1) > m_nRow ? m_nRow : z+1`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L658) **assignment_expression** `xminus = (x-1) < 0 ? x : x-1`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L658) **binary_expression** `(x-1) < 0`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L658) **binary_expression** `x-1`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L658) **conditional_expression** `(x-1) < 0 ? x : x-1`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L659) **assignment_expression** `xplus = (x+1) > m_nCol ? m_nCol : x+1`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L659) **binary_expression** `(x+1) > m_nCol`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L659) **binary_expression** `x+1`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L659) **conditional_expression** `(x+1) > m_nCol ? m_nCol : x+1`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L661) **assignment_expression** `v1 = pVertices[ zminus*(m_nCol+1) + x ].vertex - pVertices[ z*(m_nCol+1) + x ].vertex`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L661) **binary_expression** `m_nCol+1`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L661) **binary_expression** `pVertices[ zminus*(m_nCol+1) + x ].vertex - pVertices[ z*(m_nCol+1) + x ].vertex`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L661) **binary_expression** `z*(m_nCol+1)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L661) **binary_expression** `z*(m_nCol+1) + x`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L661) **binary_expression** `zminus*(m_nCol+1)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L661) **binary_expression** `zminus*(m_nCol+1) + x`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L662) **assignment_expression** `v2 = pVertices[ zminus*(m_nCol+1) + xplus ].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L662) **binary_expression** `m_nCol+1`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L662) **binary_expression** `pVertices[ zminus*(m_nCol+1) + xplus ].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L662) **binary_expression** `z*(m_nCol+1)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L662) **binary_expression** `z*(m_nCol+1) + x`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L662) **binary_expression** `zminus*(m_nCol+1)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L662) **binary_expression** `zminus*(m_nCol+1) + xplus`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L663) **assignment_expression** `v3 = pVertices[ z*(m_nCol+1) + xplus].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L663) **binary_expression** `m_nCol+1`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L663) **binary_expression** `pVertices[ z*(m_nCol+1) + xplus].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L663) **binary_expression** `z*(m_nCol+1)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L663) **binary_expression** `z*(m_nCol+1) + x`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L663) **binary_expression** `z*(m_nCol+1) + xplus`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L664) **assignment_expression** `v4 = pVertices[ zplus*(m_nCol+1) + x].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L664) **binary_expression** `m_nCol+1`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L664) **binary_expression** `pVertices[ zplus*(m_nCol+1) + x].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L664) **binary_expression** `z*(m_nCol+1)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L664) **binary_expression** `z*(m_nCol+1) + x`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L664) **binary_expression** `zplus*(m_nCol+1)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L664) **binary_expression** `zplus*(m_nCol+1) + x`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L665) **assignment_expression** `v5 = pVertices[ zplus*(m_nCol+1) + xminus].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L665) **binary_expression** `m_nCol+1`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L665) **binary_expression** `pVertices[ zplus*(m_nCol+1) + xminus].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L665) **binary_expression** `z*(m_nCol+1)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L665) **binary_expression** `z*(m_nCol+1) + x`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L665) **binary_expression** `zplus*(m_nCol+1)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L665) **binary_expression** `zplus*(m_nCol+1) + xminus`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L666) **assignment_expression** `v6 = pVertices[ z*(m_nCol+1) + xminus].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L666) **binary_expression** `m_nCol+1`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L666) **binary_expression** `pVertices[ z*(m_nCol+1) + xminus].vertex - pVertices[ z*(m_nCol+1) + x].vertex`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L666) **binary_expression** `z*(m_nCol+1)`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L666) **binary_expression** `z*(m_nCol+1) + x`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L666) **binary_expression** `z*(m_nCol+1) + xminus`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L668) **call_expression** `D3DXVec3Cross( &n1, &v2, &v1 )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L669) **call_expression** `D3DXVec3Cross( &n2, &v3, &v2 )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L670) **call_expression** `D3DXVec3Cross( &n3, &v4, &v3 )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L671) **call_expression** `D3DXVec3Cross( &n4, &v5, &v4 )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L672) **call_expression** `D3DXVec3Cross( &n5, &v6, &v5 )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L673) **call_expression** `D3DXVec3Cross( &n6, &v1, &v6 )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L675) **assignment_expression** `normal = n1+n2+n3+n4+n5+n6`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L675) **binary_expression** `n1+n2`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L675) **binary_expression** `n1+n2+n3`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L675) **binary_expression** `n1+n2+n3+n4`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L675) **binary_expression** `n1+n2+n3+n4+n5`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L675) **binary_expression** `n1+n2+n3+n4+n5+n6`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L676) **call_expression** `D3DXVec3Normalize( &normal, &normal )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L677) **assignment_expression** `pVertices[z*(m_nCol+1) + x].normal = normal`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L677) **binary_expression** `m_nCol+1`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L677) **binary_expression** `z*(m_nCol+1)`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L677) **binary_expression** `z*(m_nCol+1) + x`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L681) **call_expression** `m_pVB->Unlock()`


### DxEffectWater2::Render — [L686–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L686-L831)

`HRESULT DxEffectWater2::Render( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L688) **call_expression** `PROFILE_BEGIN("<string>")`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L689) **init_declarator** `hr = S_OK`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L692) **call_expression** `ApplyWaterRenderOption()`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L698) **assignment_expression** `m_matFrameComb = pFrame->matCombined`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L698) **if_statement** `if( pFrame )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L699) **call_expression** `D3DXMatrixMultiply( &matCombined, m_pmatLocal, &m_matFrameComb )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L700) **assignment_expression** `hr = m_pd3dDevice->SetTransform( D3DTS_WORLD, &matCombined )`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L700) **call_expression** `m_pd3dDevice->SetTransform( D3DTS_WORLD, &matCombined )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L701) **call_expression** `FAILED(hr)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L701) **if_statement** `if( FAILED(hr) )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L701) **return_statement** `return hr;`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L704) **call_expression** `m_pSavedStateBlock->Capture()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L705) **call_expression** `m_pDrawStateBlock->Apply()`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L707) **call_expression** `pd3dDevice->SetMaterial( &m_Material )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L708) **call_expression** `m_pd3dDevice->SetTexture( 0, m_pddsTexture )`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L710) **call_expression** `m_pd3dDevice->SetIndices( m_pIB )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L711) **call_expression** `m_pd3dDevice->SetStreamSource( 0, m_pVB, 0, sizeof(WATER2VERTEX) )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L711) **sizeof_expression** `sizeof(WATER2VERTEX)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L712) **call_expression** `m_pd3dDevice->SetFVF( D3DWATER2VERTEX::FVF )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L713) **binary_expression** `m_dwNumIndices/3`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L713) **call_expression** `m_pd3dDevice->DrawIndexedPrimitive( D3DPT_TRIANGLELIST, 0, 0, m_dwNumVertices, 0, m_dwNumIndices/3 )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L715) **call_expression** `m_pSavedStateBlock->Apply()`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L718) **if_statement** `if( m_bReflectionMode )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L828) **call_expression** `PROFILE_END( "<string>" )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L830) **return_statement** `return S_OK;`


### DxEffectWater2::CloneData — [L834–842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L834-L842)

`HRESULT DxEffectWater2::CloneData( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L836) **call_expression** `GASSERT( pSrcEffect )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L837) **cast_expression** `(DxEffectWater2 *)pSrcEffect`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L837) **init_declarator** `*pEffWaterSrc = (DxEffectWater2 *)pSrcEffect`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L839) **assignment_expression** `m_matFrameComb = pEffWaterSrc->m_pAdaptFrame->matCombined`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L841) **return_statement** `return S_OK;`


### DxEffectWater2::GetAABBSize — [L844–858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L844-L858)

`void DxEffectWater2::GetAABBSize( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L846) **assignment_expression** `vMax.x = m_nCol*m_fSize*0.5f`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L846) **binary_expression** `m_nCol*m_fSize`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L846) **binary_expression** `m_nCol*m_fSize*0.5f`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L847) **assignment_expression** `vMax.y = m_fHeightMax`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L848) **assignment_expression** `vMax.z = m_nRow*m_fSize*0.5f`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L848) **binary_expression** `m_nRow*m_fSize`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L848) **binary_expression** `m_nRow*m_fSize*0.5f`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L850) **assignment_expression** `vMin.x = -vMax.x`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L850) **unary_expression** `-vMax.x`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L851) **assignment_expression** `vMin.y = m_fHeightMin`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L852) **assignment_expression** `vMin.z = -vMax.z`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L852) **unary_expression** `-vMax.z`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L855) **call_expression** `D3DXMatrixMultiply( &matCombined, m_pmatLocal, &m_matFrameComb )`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L857) **call_expression** `COLLISION::TransformAABB( vMax, vMin, matCombined )`


### DxEffectWater2::IsDetectDivision — [L861–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L861-L872)

`BOOL DxEffectWater2::IsDetectDivision( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L864) **call_expression** `D3DXMatrixMultiply( &matCombined, m_pmatLocal, &m_matFrameComb )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L867) **assignment_expression** `vCenter.x = matCombined._41`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L868) **assignment_expression** `vCenter.y = matCombined._42`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L869) **assignment_expression** `vCenter.z = matCombined._43`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L871) **call_expression** `COLLISION::IsWithInPoint( vDivMax, vDivMin, vCenter )`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L871) **return_statement** `return COLLISION::IsWithInPoint( vDivMax, vDivMin, vCenter );`


### DxEffectWater2::SetNormal — [L875–910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L875-L910)

`void DxEffectWater2::SetNormal( WATER2VERTEX *pVertices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L881) **binary_expression** `y <= m_nRow`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L881) **for_statement** `for( int y = 0 ; y <= m_nRow ; y++ )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L881) **init_declarator** `y = 0`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L881) **update_expression** `y++`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L883) **binary_expression** `x <= m_nCol`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L883) **for_statement** `for( int x = 0 ; x <= m_nCol ; x++ )`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L883) **init_declarator** `x = 0`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L883) **update_expression** `x++`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L885) **assignment_expression** `yminus = (y-1) < 0 ? y : y-1`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L885) **binary_expression** `(y-1) < 0`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L885) **binary_expression** `y-1`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L885) **conditional_expression** `(y-1) < 0 ? y : y-1`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L886) **assignment_expression** `yplus = (y+1) > m_nRow ? m_nRow : y+1`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L886) **binary_expression** `(y+1) > m_nRow`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L886) **binary_expression** `y+1`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L886) **conditional_expression** `(y+1) > m_nRow ? m_nRow : y+1`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L887) **assignment_expression** `xminus = (x-1) < 0 ? x : x-1`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L887) **binary_expression** `(x-1) < 0`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L887) **binary_expression** `x-1`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L887) **conditional_expression** `(x-1) < 0 ? x : x-1`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L888) **assignment_expression** `xplus = (x+1) > m_nCol ? m_nCol : x+1`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L888) **binary_expression** `(x+1) > m_nCol`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L888) **binary_expression** `x+1`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L888) **conditional_expression** `(x+1) > m_nCol ? m_nCol : x+1`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L890) **assignment_expression** `v1 = pVertices[ yminus*(m_nCol+1) + x ].vertex - pVertices[ y*(m_nCol+1) + x ].vertex`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L890) **binary_expression** `m_nCol+1`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L890) **binary_expression** `pVertices[ yminus*(m_nCol+1) + x ].vertex - pVertices[ y*(m_nCol+1) + x ].vertex`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L890) **binary_expression** `y*(m_nCol+1)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L890) **binary_expression** `y*(m_nCol+1) + x`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L890) **binary_expression** `yminus*(m_nCol+1)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L890) **binary_expression** `yminus*(m_nCol+1) + x`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L891) **assignment_expression** `v2 = pVertices[ yminus*(m_nCol+1) + xplus ].vertex - pVertices[ y*(m_nCol+1) + x].vertex`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp#L891) **binary_expression** `m_nCol+1`
