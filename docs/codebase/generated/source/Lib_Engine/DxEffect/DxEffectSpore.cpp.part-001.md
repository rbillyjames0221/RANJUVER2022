# RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp — part 1

[Back to file index](DxEffectSpore.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L6) `../G-Logic/glperiod.h` — relative-casefold: [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L8) `../DxCommon/DxVertexFVF.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxVertexFVF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxVertexFVF.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L9) `../Meshs/DxFrameMesh.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L11) `../DxEffect/DxEffectMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L12) `./DxEffectSpore.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxEffectSpore.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.h)


## Types, fields, declarations, enumerators and macros
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L16-L17) **preproc_def** `#define new DEBUG_NEW`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L19) **declaration** `const DWORD DxEffectSpore::PARTICLEVERTEX::FVF = D3DFVF_XYZ\|D3DFVF_DIFFUSE\|D3DFVF_TEX1;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L20) **declaration** `const DWORD DxEffectSpore::TYPEID = DEF_EFFECT_SPORE;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L21) **declaration** `const DWORD DxEffectSpore::VERSION = 0x00000101;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L22) **declaration** `const char DxEffectSpore::NAME[] = "<string>";`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L23) **declaration** `const DWORD DxEffectSpore::FLAG = _EFF_SINGLE_AFTER_0;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L25) **declaration** `LPDIRECT3DVERTEXBUFFERQ DxEffectSpore::m_pSporeVB = NULL;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L26) **declaration** `LPDIRECT3DVERTEXBUFFERQ DxEffectSpore::m_pFireFlyVB = NULL;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L27) **declaration** `LPDIRECT3DINDEXBUFFERQ DxEffectSpore::m_pIB = NULL;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L29) **declaration** `BOOL DxEffectSpore::VAILEDDEVICE = FALSE;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L30) **declaration** `CMemPool<DxEffectSpore::PARTICLE> *DxEffectSpore::m_pParticlePool = NULL;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L31) **declaration** `CMemPool<DxEffectSpore::FIREFLY> *DxEffectSpore::m_pFireFlyPool = NULL;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L33) **declaration** `const float DxEffectSpore::MAX_LIFE = 10.f;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L34) **declaration** `const DWORD DxEffectSpore::MAX_VERTEX = 100;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L36) **declaration** `const float DxEffectSpore::FIREFLY_SIZE = 0.3f;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L89) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectSpore::m_pSavedStateBlock(NULL);`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L90) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectSpore::m_pPointStateBlock(NULL);`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L92) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectSpore::m_pFireFlySB_S(NULL);`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L93) **declaration** `LPDIRECT3DSTATEBLOCK9 DxEffectSpore::m_pFireFlySB_D(NULL);`


## Conditional compilation and directives
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L15) `#ifdef _DEBUG`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L16) `#define new DEBUG_NEW`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L17) `#endif`


## Function list
- [L39–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L39-L44) `void DxEffectSpore::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L46–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L46-L87) `void DxEffectSpore::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L99–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L99-L113) `DxEffectSpore::DxEffectSpore() : m_fTime(0.0f), m_fElapsedTime(0.0f), m_pParticleHead(NULL), m_pFireFlyHead(NULL), m_fAddSecOne(0.f), m_fSecOne(0.f), m_nAddNum(0), m_dwFireFlyCount(0), m_pSporeTex(NULL)` → [`DxEffectSpore`](../../../symbols/18.md#sym-183ce62094ca6e873df50212ff9814b748fcc059)
- [L115–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L115-L132) `DxEffectSpore::~DxEffectSpore()` → [`~DxEffectSpore`](../../../symbols/7a.md#sym-7a2372ec248df7f6b270956c705abff337320a31)
- [L135–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L135-L243) `HRESULT DxEffectSpore::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateDevice`](../../../symbols/de.md#sym-de276deff051fa8de7db996639006882912c22cb)
- [L245–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L245-L262) `HRESULT DxEffectSpore::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ReleaseDevice`](../../../symbols/f9.md#sym-f949418f7280417adfaf7ab0ddc3a64d3d8a5daa)
- [L264–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L264-L287) `HRESULT DxEffectSpore::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrameChild`](../../../symbols/53.md#sym-5337b44d3f90da77b652a4a8a81542886770914a)
- [L289–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L289-L306) `HRESULT DxEffectSpore::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToDxFrame`](../../../symbols/69.md#sym-6992f3a9dc72d196c937f018edfee4142436b173)
- [L308–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L308-L322) `HRESULT DxEffectSpore::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )` → [`AdaptToEffList`](../../../symbols/28.md#sym-289344593b5a9a34cce4b7009d856a4015745fad)
- [L324–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L324-L342) `void DxEffectSpore::PutSleepParticles ( PARTICLE* pParticles )` → [`PutSleepParticles`](../../../symbols/c0.md#sym-c0d2e8c7d6099723f87f731fd353f1b6faf498ba)
- [L344–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L344-L355) `void DxEffectSpore::PutSleepParticle ( PARTICLE* pParticle )` → [`PutSleepParticle`](../../../symbols/01.md#sym-0182d8f0ee6036a6306c23ead2cc389f03f7b65f)
- [L357–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L357-L375) `void DxEffectSpore::PutSleepFireFlys ( FIREFLY* pFireFlys )` → [`PutSleepFireFlys`](../../../symbols/78.md#sym-78b5c235772d26587ba1af7173423e78d2ddc117)
- [L377–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L377-L388) `void DxEffectSpore::PutSleepFireFly ( FIREFLY* pFireFly )` → [`PutSleepFireFly`](../../../symbols/bb.md#sym-bbcd6476396e293222fe72a887c57d044a5333b3)
- [L390–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L390-L403) `HRESULT DxEffectSpore::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L405–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L405-L412) `HRESULT DxEffectSpore::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L414–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L414-L421) `HRESULT DxEffectSpore::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L423–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L423-L457) `HRESULT DxEffectSpore::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )` → [`Render`](../../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L459–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L459-L589) `HRESULT DxEffectSpore::RenderSpore ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderSpore`](../../../symbols/72.md#sym-727648912ec29e7e1c98ec7ee735b22cf4ae0e45)
- [L591–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L591-L676) `HRESULT DxEffectSpore::RenderFireFly ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RenderFireFly`](../../../symbols/e5.md#sym-e5005838395c4da9a0716258256c9f566e52f400)
- [L678–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L678-L692) `HRESULT DxEffectSpore::ResetEdit ()` → [`ResetEdit`](../../../symbols/bc.md#sym-bc0a6c7f9647e9aac48ff9d1af204b473ccbc6fd)
- [L694–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L694-L748) `HRESULT DxEffectSpore::CreateParticle ()` → [`CreateParticle`](../../../symbols/6c.md#sym-6cd1c9fecf3aec0f72e19a1ab44a1c31f77703bf)
- [L750–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L750-L836) `HRESULT DxEffectSpore::Update ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Update`](../../../symbols/fb.md#sym-fb91e24fa52d8d2b32937bf04d843f730319a902)
- [L838–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L838-L881) `HRESULT DxEffectSpore::CreateFireFly ()` → [`CreateFireFly`](../../../symbols/2b.md#sym-2b1f3e4139309743eadf73af19ac4834b36155bb)
- [L883–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L883-L1010) `HRESULT DxEffectSpore::UpdateFireFly ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`UpdateFireFly`](../../../symbols/05.md#sym-053f9f65ca53daec9d270200ef9090fe146b61fd)
- [L1012–1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L1012-L1040) `HRESULT DxEffectSpore::SetBoundBox ( LPD3DXMESH pMesh, D3DXMATRIX *matWorld )` → [`SetBoundBox`](../../../symbols/06.md#sym-0688a755f413232239d8478fa699f1b27d6f68c9)
- [L1042–1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L1042-L1051) `void DxEffectSpore::GetAABBSize( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`GetAABBSize`](../../../symbols/89.md#sym-8957c64d8b540f246f788b13ea31481167306ef6)
- [L1053–1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L1053-L1061) `BOOL DxEffectSpore::IsDetectDivision( D3DXVECTOR3 &vDivMax, D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L1063–1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L1063-L1124) `HRESULT DxEffectSpore::CloneData ( DxEffectBase* pSrcEffect, LPDIRECT3DDEVICEQ pd3dDevice )` → [`CloneData`](../../../symbols/5e.md#sym-5ed6fd017e6d0cc4aff6142221afb592bb7ecff9)


### DxEffectSpore::GetProperty — [L39–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L39-L44)

`void DxEffectSpore::GetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD &dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L41) **assignment_expression** `pProp = (PBYTE) &m_Property`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L41) **binary_expression** `(PBYTE) &m_Property`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L42) **assignment_expression** `dwSize = sizeof(SPORE_PROPERTY)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L42) **sizeof_expression** `sizeof(SPORE_PROPERTY)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L43) **assignment_expression** `dwVer = VERSION`


### DxEffectSpore::SetProperty — [L46–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L46-L87)

`void DxEffectSpore::SetProperty ( PBYTE &pProp, DWORD &dwSize, DWORD dwVer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L48) **binary_expression** `dwSize==sizeof(SPORE_PROPERTY)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L48) **binary_expression** `dwVer==VERSION`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L48) **binary_expression** `dwVer==VERSION && dwSize==sizeof(SPORE_PROPERTY)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L48) **if_statement** `if ( dwVer==VERSION && dwSize==sizeof(SPORE_PROPERTY) )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L48) **sizeof_expression** `sizeof(SPORE_PROPERTY)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L50) **call_expression** `memcpy ( &m_Property, pProp, dwSize )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L52) **binary_expression** `dwSize==sizeof(SPORE_PROPERTY_100)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L52) **binary_expression** `dwVer==0x00000100`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L52) **binary_expression** `dwVer==0x00000100 && dwSize==sizeof(SPORE_PROPERTY_100)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L52) **if_statement** `if ( dwVer==0x00000100 && dwSize==sizeof(SPORE_PROPERTY_100) )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L52) **sizeof_expression** `sizeof(SPORE_PROPERTY_100)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L55) **call_expression** `memcpy ( &sProp, pProp, dwSize )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L57) **assignment_expression** `m_dwFlags = USESPORE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L59) **assignment_expression** `m_nFlat = sProp.m_nFlat`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L60) **assignment_expression** `m_nSec = sProp.m_nSec`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L62) **assignment_expression** `m_fScale = sProp.m_fScale`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L63) **assignment_expression** `m_fSpeed = sProp.m_fSpeed`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L65) **assignment_expression** `m_bRotate = sProp.m_bRotate`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L66) **assignment_expression** `m_fRotate = sProp.m_fRotate`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L68) **assignment_expression** `m_fAlphaRate1 = sProp.m_fAlphaRate1`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L69) **assignment_expression** `m_fAlphaRate2 = sProp.m_fAlphaRate2`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L70) **assignment_expression** `m_fAlphaStart = sProp.m_fAlphaStart`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L71) **assignment_expression** `m_fAlphaMid1 = sProp.m_fAlphaMid1`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L72) **assignment_expression** `m_fAlphaMid2 = sProp.m_fAlphaMid2`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L73) **assignment_expression** `m_fAlphaEnd = sProp.m_fAlphaEnd`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L75) **assignment_expression** `m_vColor = sProp.m_vColor`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L77) **assignment_expression** `m_vMax = D3DXVECTOR3 ( sProp.m_fMaxX, sProp.m_fMaxY, sProp.m_fMaxZ )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L77) **call_expression** `D3DXVECTOR3 ( sProp.m_fMaxX, sProp.m_fMaxY, sProp.m_fMaxZ )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L78) **assignment_expression** `m_vMin = D3DXVECTOR3 ( sProp.m_fMinX, sProp.m_fMinY, sProp.m_fMinZ )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L78) **call_expression** `D3DXVECTOR3 ( sProp.m_fMinX, sProp.m_fMinY, sProp.m_fMinZ )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L80) **call_expression** `StringCchCopy( m_szSporeTex, MAX_PATH, sProp.m_szSporeTex )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L81) **call_expression** `StringCchCopy( m_szFireFlyTex, MAX_PATH, "<string>" )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L85) **call_expression** `CDebugSet::ErrorVersion( "<string>", dwVer )`


### DxEffectSpore::DxEffectSpore — [L99–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L99-L113)

`DxEffectSpore::DxEffectSpore() : m_fTime(0.0f), m_fElapsedTime(0.0f), m_pParticleHead(NULL), m_pFireFlyHead(NULL), m_fAddSecOne(0.f), m_fSecOne(0.f), m_nAddNum(0), m_dwFireFlyCount(0), m_pSporeTex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxEffectSpore::~DxEffectSpore — [L115–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L115-L132)

`DxEffectSpore::~DxEffectSpore()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L117) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L119) **if_statement** `if ( DxEffectSpore::VAILEDDEVICE )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L121) **call_expression** `DxEffectSpore::PutSleepParticles ( m_pParticleHead )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L122) **assignment_expression** `m_pParticleHead = NULL`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L124) **call_expression** `DxEffectSpore::PutSleepFireFlys ( m_pFireFlyHead )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L125) **assignment_expression** `m_pFireFlyHead = NULL`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L129) **call_expression** `SAFE_DELETE(m_pParticleHead)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L130) **call_expression** `SAFE_DELETE(m_pFireFlyHead)`


### DxEffectSpore::CreateDevice — [L135–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L135-L243)

`HRESULT DxEffectSpore::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L138) **call_expression** `pd3dDevice->GetDeviceCaps ( &d3dCaps )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L140) **binary_expression** `which<2`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L140) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L140) **init_declarator** `which=0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L140) **update_expression** `which++`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L142) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L144) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L145) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L146) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L147) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, D3DBLEND_ONE )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L149) **binary_expression** `d3dCaps.AlphaCmpCaps & D3DPCMPCAPS_GREATEREQUAL`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L149) **if_statement** `if( d3dCaps.AlphaCmpCaps & D3DPCMPCAPS_GREATEREQUAL )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L151) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHATESTENABLE, TRUE )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L152) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHAREF, 0x80 )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L153) **call_expression** `pd3dDevice->SetRenderState( D3DRS_ALPHAFUNC, D3DCMP_GREATEREQUAL )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L156) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L158) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_MODULATE )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L159) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L160) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L162) **binary_expression** `which==0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L162) **call_expression** `pd3dDevice->EndStateBlock( &m_pSavedStateBlock )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L162) **if_statement** `if( which==0 )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L163) **call_expression** `pd3dDevice->EndStateBlock( &m_pPointStateBlock )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L166) **binary_expression** `which<2`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L166) **for_statement** `for( UINT which=0; which<2; which++ )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L166) **init_declarator** `which=0`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L166) **update_expression** `which++`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L168) **call_expression** `pd3dDevice->BeginStateBlock()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L170) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L171) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ALPHABLENDENABLE, TRUE )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L172) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_SRCBLEND, D3DBLEND_SRCALPHA )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L173) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_DESTBLEND, D3DBLEND_ONE )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L175) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L176) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLORARG2, D3DTA_DIFFUSE )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L177) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_MODULATE )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L179) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L180) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L181) **call_expression** `pd3dDevice->SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_MODULATE )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L183) **binary_expression** `which==0`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L183) **call_expression** `pd3dDevice->EndStateBlock( &m_pFireFlySB_S )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L183) **if_statement** `if( which==0 )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L184) **call_expression** `pd3dDevice->EndStateBlock( &m_pFireFlySB_D )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L187) **call_expression** `SAFE_RELEASE ( m_pSporeVB )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L188) **call_expression** `SAFE_RELEASE ( m_pFireFlyVB )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L189) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L191) **binary_expression** `4*MAX_VERTEX`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L191) **binary_expression** `4*MAX_VERTEX*sizeof(PARTICLEVERTEX)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L191) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L191) **sizeof_expression** `sizeof(PARTICLEVERTEX)`
- [L191–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L191-L192) **call_expression** `pd3dDevice->CreateVertexBuffer ( 4*MAX_VERTEX*sizeof(PARTICLEVERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, PARTICLEVERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pSporeVB, NULL )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L194) **binary_expression** `4*MAX_VERTEX`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L194) **binary_expression** `4*MAX_VERTEX*sizeof(PARTICLEVERTEX)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L194) **binary_expression** `D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L194) **sizeof_expression** `sizeof(PARTICLEVERTEX)`
- [L194–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L194-L195) **call_expression** `pd3dDevice->CreateVertexBuffer ( 4*MAX_VERTEX*sizeof(PARTICLEVERTEX), D3DUSAGE_WRITEONLY\|D3DUSAGE_DYNAMIC, PARTICLEVERTEX::FVF, D3DPOOL_SYSTEMMEM, &m_pFireFlyVB, NULL )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L197) **binary_expression** `6*MAX_VERTEX`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L197) **binary_expression** `6*MAX_VERTEX*sizeof(WORD)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L197) **sizeof_expression** `sizeof(WORD)`
- [L197–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L197-L198) **call_expression** `pd3dDevice->CreateIndexBuffer ( 6*MAX_VERTEX*sizeof(WORD), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_SYSTEMMEM, &m_pIB, NULL )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L201) **call_expression** `m_pSporeVB->Lock ( 0, 0, (VOID**)&pVertices, D3DLOCK_DISCARD )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L201) **cast_expression** `(VOID**)&pVertices`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L202) **binary_expression** `i<MAX_VERTEX`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L202) **for_statement** `for ( DWORD i=0; i<MAX_VERTEX; i++ )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L202) **init_declarator** `i=0`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L202) **update_expression** `i++`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L204) **assignment_expression** `pVertices[i*4+0].t = D3DXVECTOR2 ( 0.f, 0.f )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L204) **binary_expression** `i*4`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L204) **binary_expression** `i*4+0`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L204) **call_expression** `D3DXVECTOR2 ( 0.f, 0.f )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L205) **assignment_expression** `pVertices[i*4+1].t = D3DXVECTOR2 ( 0.f, 1.f )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L205) **binary_expression** `i*4`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L205) **binary_expression** `i*4+1`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L205) **call_expression** `D3DXVECTOR2 ( 0.f, 1.f )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L206) **assignment_expression** `pVertices[i*4+2].t = D3DXVECTOR2 ( 1.f, 0.f )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L206) **binary_expression** `i*4`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L206) **binary_expression** `i*4+2`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L206) **call_expression** `D3DXVECTOR2 ( 1.f, 0.f )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L207) **assignment_expression** `pVertices[i*4+3].t = D3DXVECTOR2 ( 1.f, 1.f )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L207) **binary_expression** `i*4`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L207) **binary_expression** `i*4+3`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L207) **call_expression** `D3DXVECTOR2 ( 1.f, 1.f )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L209) **call_expression** `m_pSporeVB->Unlock ()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L211) **call_expression** `m_pFireFlyVB->Lock ( 0, 0, (VOID**)&pVertices, D3DLOCK_DISCARD )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L211) **cast_expression** `(VOID**)&pVertices`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L212) **binary_expression** `i<MAX_VERTEX`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L212) **for_statement** `for ( DWORD i=0; i<MAX_VERTEX; i++ )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L212) **init_declarator** `i=0`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L212) **update_expression** `i++`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L214) **assignment_expression** `pVertices[i*4+0].t = D3DXVECTOR2 ( 0.f, 0.f )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L214) **binary_expression** `i*4`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L214) **binary_expression** `i*4+0`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L214) **call_expression** `D3DXVECTOR2 ( 0.f, 0.f )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L215) **assignment_expression** `pVertices[i*4+1].t = D3DXVECTOR2 ( 0.f, 1.f )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L215) **binary_expression** `i*4`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L215) **binary_expression** `i*4+1`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L215) **call_expression** `D3DXVECTOR2 ( 0.f, 1.f )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L216) **assignment_expression** `pVertices[i*4+2].t = D3DXVECTOR2 ( 1.f, 0.f )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L216) **binary_expression** `i*4`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L216) **binary_expression** `i*4+2`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L216) **call_expression** `D3DXVECTOR2 ( 1.f, 0.f )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L217) **assignment_expression** `pVertices[i*4+3].t = D3DXVECTOR2 ( 1.f, 1.f )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L217) **binary_expression** `i*4`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L217) **binary_expression** `i*4+3`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L217) **call_expression** `D3DXVECTOR2 ( 1.f, 1.f )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L219) **call_expression** `m_pFireFlyVB->Unlock ()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L223) **call_expression** `m_pIB->Lock ( 0, 0, (VOID**)&pIndices, 0 )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L223) **cast_expression** `(VOID**)&pIndices`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L224) **binary_expression** `i<MAX_VERTEX`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L224) **for_statement** `for ( DWORD i=0; i<MAX_VERTEX; i++ )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L224) **init_declarator** `i=0`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L224) **update_expression** `i++`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L226) **assignment_expression** `*pIndices++ = (WORD)((i*4)+0)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L226) **binary_expression** `(i*4)+0`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L226) **binary_expression** `i*4`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L226) **call_expression** `(WORD)((i*4)+0)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L226) **update_expression** `pIndices++`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L227) **assignment_expression** `*pIndices++ = (WORD)((i*4)+1)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L227) **binary_expression** `(i*4)+1`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L227) **binary_expression** `i*4`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L227) **call_expression** `(WORD)((i*4)+1)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L227) **update_expression** `pIndices++`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L228) **assignment_expression** `*pIndices++ = (WORD)((i*4)+2)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L228) **binary_expression** `(i*4)+2`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L228) **binary_expression** `i*4`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L228) **call_expression** `(WORD)((i*4)+2)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L228) **update_expression** `pIndices++`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L230) **assignment_expression** `*pIndices++ = (WORD)((i*4)+1)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L230) **binary_expression** `(i*4)+1`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L230) **binary_expression** `i*4`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L230) **call_expression** `(WORD)((i*4)+1)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L230) **update_expression** `pIndices++`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L231) **assignment_expression** `*pIndices++ = (WORD)((i*4)+3)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L231) **binary_expression** `(i*4)+3`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L231) **binary_expression** `i*4`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L231) **call_expression** `(WORD)((i*4)+3)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L231) **update_expression** `pIndices++`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L232) **assignment_expression** `*pIndices++ = (WORD)((i*4)+2)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L232) **binary_expression** `(i*4)+2`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L232) **binary_expression** `i*4`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L232) **call_expression** `(WORD)((i*4)+2)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L232) **update_expression** `pIndices++`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L234) **call_expression** `m_pIB->Unlock ()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L237) **assignment_expression** `m_pParticlePool = new CMemPool<PARTICLE>`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L237) **new_expression** `new CMemPool<PARTICLE>`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L238) **assignment_expression** `m_pFireFlyPool = new CMemPool<FIREFLY>`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L238) **new_expression** `new CMemPool<FIREFLY>`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L240) **assignment_expression** `VAILEDDEVICE = TRUE`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L242) **return_statement** `return S_OK;`


### DxEffectSpore::ReleaseDevice — [L245–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L245-L262)

`HRESULT DxEffectSpore::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L247) **call_expression** `SAFE_RELEASE( m_pSavedStateBlock )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L248) **call_expression** `SAFE_RELEASE( m_pPointStateBlock )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L249) **call_expression** `SAFE_RELEASE( m_pFireFlySB_S )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L250) **call_expression** `SAFE_RELEASE( m_pFireFlySB_D )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L252) **call_expression** `SAFE_RELEASE ( m_pSporeVB )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L253) **call_expression** `SAFE_RELEASE ( m_pFireFlyVB )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L254) **call_expression** `SAFE_RELEASE ( m_pIB )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L256) **call_expression** `SAFE_DELETE(m_pParticlePool)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L257) **call_expression** `SAFE_DELETE(m_pFireFlyPool)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L259) **assignment_expression** `VAILEDDEVICE = FALSE`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L261) **return_statement** `return S_OK;`


### DxEffectSpore::AdaptToDxFrameChild — [L264–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L264-L287)

`HRESULT DxEffectSpore::AdaptToDxFrameChild ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L266) **init_declarator** `hr = S_OK`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L269) **binary_expression** `pframeCur->pmsMeshs != NULL`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L269) **if_statement** `if ( pframeCur->pmsMeshs != NULL )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L271) **assignment_expression** `pmsMeshs = pframeCur->pmsMeshs`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L273) **binary_expression** `pmsMeshs != NULL`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L273) **while_statement** `while ( pmsMeshs != NULL )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L275) **if_statement** `if ( pmsMeshs->m_pLocalMesh )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L277) **call_expression** `SetBoundBox ( pmsMeshs->m_pLocalMesh, &pframeCur->matCombined )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L280) **call_expression** `ResetEdit ()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L282) **assignment_expression** `pmsMeshs = pmsMeshs->pMeshNext`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L286) **return_statement** `return S_OK;`


### DxEffectSpore::AdaptToDxFrame — [L289–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L289-L306)

`HRESULT DxEffectSpore::AdaptToDxFrame ( DxFrame *pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L291) **if_statement** `if ( !pFrame )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L291) **return_statement** `return S_OK;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L291) **unary_expression** `!pFrame`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L293) **assignment_expression** `this->pLocalFrameEffNext = pFrame->pEffectNext`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L294) **assignment_expression** `pFrame->pEffectNext = this`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L296) **if_statement** `if ( pFrame->szName )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L298) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L299) **binary_expression** `strlen(pFrame->szName)+1`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L299) **call_expression** `strlen(pFrame->szName)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L299) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L300) **assignment_expression** `m_szAdaptFrame = new char[nStrLen]`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L300) **new_expression** `new char[nStrLen]`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L302) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L305) **call_expression** `AdaptToDxFrameChild ( pFrame, pd3dDevice )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L305) **return_statement** `return AdaptToDxFrameChild ( pFrame, pd3dDevice );`


### DxEffectSpore::AdaptToEffList — [L308–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L308-L322)

`HRESULT DxEffectSpore::AdaptToEffList ( const DxFrame *const pFrame, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L310) **call_expression** `GASSERT ( pFrame )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L312) **if_statement** `if ( pFrame->szName )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L314) **call_expression** `SAFE_DELETE_ARRAY(m_szAdaptFrame)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L315) **binary_expression** `strlen(pFrame->szName)+1`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L315) **call_expression** `strlen(pFrame->szName)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L315) **init_declarator** `nStrLen = strlen(pFrame->szName)+1`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L316) **assignment_expression** `m_szAdaptFrame = new char[nStrLen]`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L316) **new_expression** `new char[nStrLen]`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L318) **call_expression** `StringCchCopy( m_szAdaptFrame, nStrLen, pFrame->szName )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L321) **return_statement** `return S_OK;`


### DxEffectSpore::PutSleepParticles — [L324–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L324-L342)

`void DxEffectSpore::PutSleepParticles ( PARTICLE* pParticles )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L326) **if_statement** `if ( !pParticles )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L326) **return_statement** `return;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L326) **unary_expression** `!pParticles`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L330) **binary_expression** `VAILEDDEVICE && m_pParticlePool`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L330) **if_statement** `if ( VAILEDDEVICE && m_pParticlePool )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L332) **init_declarator** `* pCur = pParticles`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L333) **while_statement** `while ( pCur )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L335) **init_declarator** `* pRelease = pCur`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L336) **assignment_expression** `pCur = pCur->pNext`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L338) **assignment_expression** `pRelease->pNext = NULL`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L339) **call_expression** `m_pParticlePool->Release(pRelease)`


### DxEffectSpore::PutSleepParticle — [L344–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L344-L355)

`void DxEffectSpore::PutSleepParticle ( PARTICLE* pParticle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L346) **if_statement** `if ( !pParticle )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L346) **return_statement** `return;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L346) **unary_expression** `!pParticle`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L350) **binary_expression** `VAILEDDEVICE && m_pParticlePool`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L350) **if_statement** `if ( VAILEDDEVICE && m_pParticlePool )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L352) **assignment_expression** `pParticle->pNext = NULL`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L353) **call_expression** `m_pParticlePool->Release(pParticle)`


### DxEffectSpore::PutSleepFireFlys — [L357–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L357-L375)

`void DxEffectSpore::PutSleepFireFlys ( FIREFLY* pFireFlys )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L359) **if_statement** `if ( !pFireFlys )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L359) **return_statement** `return;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L359) **unary_expression** `!pFireFlys`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L363) **binary_expression** `VAILEDDEVICE && m_pFireFlyPool`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L363) **if_statement** `if ( VAILEDDEVICE && m_pFireFlyPool )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L365) **init_declarator** `* pCur = pFireFlys`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L366) **while_statement** `while ( pCur )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L368) **init_declarator** `* pRelease = pCur`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L369) **assignment_expression** `pCur = pCur->pNext`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L371) **assignment_expression** `pRelease->pNext = NULL`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L372) **call_expression** `m_pFireFlyPool->Release(pRelease)`


### DxEffectSpore::PutSleepFireFly — [L377–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L377-L388)

`void DxEffectSpore::PutSleepFireFly ( FIREFLY* pFireFly )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L379) **if_statement** `if ( !pFireFly )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L379) **return_statement** `return;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L379) **unary_expression** `!pFireFly`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L383) **binary_expression** `VAILEDDEVICE && m_pFireFlyPool`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L383) **if_statement** `if ( VAILEDDEVICE && m_pFireFlyPool )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L385) **assignment_expression** `pFireFly->pNext = NULL`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L386) **call_expression** `m_pFireFlyPool->Release(pFireFly)`


### DxEffectSpore::InitDeviceObjects — [L390–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L390-L403)

`HRESULT DxEffectSpore::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L394) **call_expression** `TextureManager::LoadTexture ( m_szSporeTex, pd3dDevice, m_pSporeTex, 0, 0 )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L396) **call_expression** `TextureManager::LoadTexture ( m_szFireFlyTex, pd3dDevice, m_pFireFlyTex, 0, 0 )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L398) **assignment_expression** `m_vFireFly_Color_D = m_vFireFly_Color_2 - m_vFireFly_Color_1`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L398) **binary_expression** `m_vFireFly_Color_2 - m_vFireFly_Color_1`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L400) **call_expression** `ResetEdit ()`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L402) **return_statement** `return S_OK;`


### DxEffectSpore::DeleteDeviceObjects — [L405–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L405-L412)

`HRESULT DxEffectSpore::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L408) **call_expression** `TextureManager::ReleaseTexture( m_szSporeTex, m_pSporeTex )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L409) **call_expression** `TextureManager::ReleaseTexture( m_szFireFlyTex, m_pFireFlyTex )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L411) **return_statement** `return S_OK;`


### DxEffectSpore::FrameMove — [L414–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L414-L421)

`HRESULT DxEffectSpore::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L416) **assignment_expression** `m_fTime = fTime`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L417) **assignment_expression** `m_fElapsedTime += fElapsedTime`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L418) **assignment_expression** `m_fAddSecOne += fElapsedTime`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L420) **return_statement** `return S_OK;`


### DxEffectSpore::Render — [L423–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L423-L457)

`HRESULT DxEffectSpore::Render ( DxFrame *pframeCur, LPDIRECT3DDEVICEQ pd3dDevice, DxFrameMesh *pFrameMesh, DxLandMan* pLandMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L425) **binary_expression** `m_fAddSecOne > m_fSecOne`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L425) **binary_expression** `m_fAddSecOne > m_fSecOne && m_fSecOne > 0`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L425) **binary_expression** `m_fSecOne > 0`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L425) **while_statement** `while ( m_fAddSecOne > m_fSecOne && m_fSecOne > 0 )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L428) **binary_expression** `m_dwFlags & USESPORE`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L428) **if_statement** `if ( m_dwFlags & USESPORE )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L430) **call_expression** `CreateParticle ()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L442) **assignment_expression** `m_fAddSecOne -= m_fSecOne`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L445) **binary_expression** `m_fElapsedTime > 0.03f`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L445) **if_statement** `if ( m_fElapsedTime > 0.03f )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L447) **call_expression** `Update ( pd3dDevice )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L450) **assignment_expression** `m_fElapsedTime = 0.0f`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L453) **call_expression** `RenderSpore ( pd3dDevice )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L456) **return_statement** `return S_OK;`


### DxEffectSpore::RenderSpore — [L459–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L459-L589)

`HRESULT DxEffectSpore::RenderSpore ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L461) **if_statement** `if ( !m_pSporeVB )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L461) **return_statement** `return S_OK;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L461) **unary_expression** `!m_pSporeVB`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L463) **call_expression** `PROFILE_BEGIN("<string>")`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L469) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L470) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &matIdentity )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L473) **call_expression** `m_pSavedStateBlock->Capture()`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L476) **call_expression** `m_pPointStateBlock->Apply()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L479) **assignment_expression** `dwFVFSize = PARTICLEVERTEX::FVF`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L480) **assignment_expression** `dwFVFSize = D3DXGetFVFVertexSize ( dwFVFSize )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L480) **call_expression** `D3DXGetFVFVertexSize ( dwFVFSize )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L482) **call_expression** `pd3dDevice->SetIndices ( m_pIB )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L483) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pSporeVB, 0, dwFVFSize )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L484) **call_expression** `pd3dDevice->SetFVF ( PARTICLEVERTEX::FVF )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L486) **call_expression** `pd3dDevice->SetTexture( 0, m_pSporeTex )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L488) **assignment_expression** `dwFaces = 0`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L494) **call_expression** `DxViewPort::GetInstance()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L494) **call_expression** `DxViewPort::GetInstance().GetFromPt()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L494) **init_declarator** `& vFromPt = DxViewPort::GetInstance().GetFromPt()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L496) **init_declarator** `* pParticle = m_pParticleHead`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L498) **if_statement** `if ( m_bRotate ) // 회전 한다.`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L500) **assignment_expression** `fScale = m_fScale*0.7f`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L500) **binary_expression** `m_fScale*0.7f`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L502) **call_expression** `m_pSporeVB->Lock ( 0, 0, (VOID**)&pVertices, 0 )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L502) **cast_expression** `(VOID**)&pVertices`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L503) **while_statement** `while ( pParticle )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L505) **assignment_expression** `matLocal = DxBillboardLookAt ( &pParticle->vNowPos, DxViewPort::GetInstance().GetMatView() )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L505) **call_expression** `DxBillboardLookAt ( &pParticle->vNowPos, DxViewPort::GetInstance().GetMatView() )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L505) **call_expression** `DxViewPort::GetInstance()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L505) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L507) **assignment_expression** `vLocal = D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate), fScale*cosf(pParticle->fTexRotate), 0.f )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L507) **binary_expression** `fScale*cosf(pParticle->fTexRotate)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L507) **binary_expression** `fScale*sinf(pParticle->fTexRotate)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L507) **call_expression** `D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate), fScale*cosf(pParticle->fTexRotate), 0.f )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L507) **call_expression** `cosf(pParticle->fTexRotate)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L507) **call_expression** `sinf(pParticle->fTexRotate)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L508) **binary_expression** `dwFaces*4`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L508) **binary_expression** `dwFaces*4+0`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L508) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+0].p, &vLocal, &matLocal )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **assignment_expression** `vLocal = D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate+(D3DX_PI/2.f)), fScale*cosf(pParticle->fTexRotate+(D3DX_PI/2.f)), 0.f )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **binary_expression** `D3DX_PI/2.f`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **binary_expression** `fScale*cosf(pParticle->fTexRotate+(D3DX_PI/2.f))`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **binary_expression** `fScale*sinf(pParticle->fTexRotate+(D3DX_PI/2.f))`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **binary_expression** `pParticle->fTexRotate+(D3DX_PI/2.f)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **call_expression** `D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate+(D3DX_PI/2.f)), fScale*cosf(pParticle->fTexRotate+(D3DX_PI/2.f)), 0.f )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **call_expression** `cosf(pParticle->fTexRotate+(D3DX_PI/2.f))`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L509) **call_expression** `sinf(pParticle->fTexRotate+(D3DX_PI/2.f))`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L510) **binary_expression** `dwFaces*4`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L510) **binary_expression** `dwFaces*4+1`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L510) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+1].p, &vLocal, &matLocal )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **assignment_expression** `vLocal = D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate+(D3DX_PI*1.5f)), fScale*cosf(pParticle->fTexRotate+(D3DX_PI*1.5f)), 0.f )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **binary_expression** `D3DX_PI*1.5f`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **binary_expression** `fScale*cosf(pParticle->fTexRotate+(D3DX_PI*1.5f))`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **binary_expression** `fScale*sinf(pParticle->fTexRotate+(D3DX_PI*1.5f))`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **binary_expression** `pParticle->fTexRotate+(D3DX_PI*1.5f)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **call_expression** `D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate+(D3DX_PI*1.5f)), fScale*cosf(pParticle->fTexRotate+(D3DX_PI*1.5f)), 0.f )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **call_expression** `cosf(pParticle->fTexRotate+(D3DX_PI*1.5f))`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L511) **call_expression** `sinf(pParticle->fTexRotate+(D3DX_PI*1.5f))`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L512) **binary_expression** `dwFaces*4`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L512) **binary_expression** `dwFaces*4+2`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L512) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+2].p, &vLocal, &matLocal )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L513) **assignment_expression** `vLocal = D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate+D3DX_PI), fScale*cosf(pParticle->fTexRotate+D3DX_PI), 0.f )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L513) **binary_expression** `fScale*cosf(pParticle->fTexRotate+D3DX_PI)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L513) **binary_expression** `fScale*sinf(pParticle->fTexRotate+D3DX_PI)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L513) **binary_expression** `pParticle->fTexRotate+D3DX_PI`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L513) **call_expression** `D3DXVECTOR3( fScale*sinf(pParticle->fTexRotate+D3DX_PI), fScale*cosf(pParticle->fTexRotate+D3DX_PI), 0.f )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L513) **call_expression** `cosf(pParticle->fTexRotate+D3DX_PI)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L513) **call_expression** `sinf(pParticle->fTexRotate+D3DX_PI)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L514) **binary_expression** `dwFaces*4`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L514) **binary_expression** `dwFaces*4+3`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L514) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+3].p, &vLocal, &matLocal )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516) **binary_expression** `(((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516) **binary_expression** `((int)(pParticle->Diffuse.w*255))<<24`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516) **binary_expression** `((int)(pParticle->Diffuse.x*255))<<16`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516) **binary_expression** `pParticle->Diffuse.w*255`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516) **binary_expression** `pParticle->Diffuse.x*255`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516) **cast_expression** `(int)(pParticle->Diffuse.w*255)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516) **cast_expression** `(int)(pParticle->Diffuse.x*255)`
- [L516–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516-L517) **assignment_expression** `dwDiffuse = (((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16) + (((int)(pParticle->Diffuse.y*255))<<8) + (int)(pParticle->Diffuse.z*255)`
- [L516–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516-L517) **binary_expression** `(((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16) + (((int)(pParticle->Diffuse.y*255))<<8)`
- [L516–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L516-L517) **binary_expression** `(((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16) + (((int)(pParticle->Diffuse.y*255))<<8) + (int)(pParticle->Diffuse.z*255)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L517) **binary_expression** `((int)(pParticle->Diffuse.y*255))<<8`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L517) **binary_expression** `pParticle->Diffuse.y*255`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L517) **binary_expression** `pParticle->Diffuse.z*255`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L517) **cast_expression** `(int)(pParticle->Diffuse.y*255)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L517) **cast_expression** `(int)(pParticle->Diffuse.z*255)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L519) **assignment_expression** `pVertices[dwFaces*4+0].d = dwDiffuse`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L519) **binary_expression** `dwFaces*4`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L519) **binary_expression** `dwFaces*4+0`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L520) **assignment_expression** `pVertices[dwFaces*4+1].d = dwDiffuse`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L520) **binary_expression** `dwFaces*4`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L520) **binary_expression** `dwFaces*4+1`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L521) **assignment_expression** `pVertices[dwFaces*4+2].d = dwDiffuse`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L521) **binary_expression** `dwFaces*4`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L521) **binary_expression** `dwFaces*4+2`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L522) **assignment_expression** `pVertices[dwFaces*4+3].d = dwDiffuse`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L522) **binary_expression** `dwFaces*4`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L522) **binary_expression** `dwFaces*4+3`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L524) **assignment_expression** `pParticle = pParticle->pNext`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L525) **update_expression** `dwFaces++`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L527) **binary_expression** `dwFaces >= MAX_VERTEX`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L527) **if_statement** `if ( dwFaces >= MAX_VERTEX )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L529) **call_expression** `m_pSporeVB->Unlock ()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L530) **binary_expression** `dwFaces*2`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L530) **binary_expression** `dwFaces*4`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L530) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, dwFaces*4, 0, dwFaces*2 )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L532) **goto_statement** `goto _RETURN;`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L535) **call_expression** `m_pSporeVB->Unlock ()`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L540) **assignment_expression** `fScale = m_fScale*0.4f`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L540) **binary_expression** `m_fScale*0.4f`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L542) **call_expression** `m_pSporeVB->Lock ( 0, 0, (VOID**)&pVertices, 0 )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L542) **cast_expression** `(VOID**)&pVertices`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L543) **while_statement** `while ( pParticle )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L545) **assignment_expression** `matLocal = DxBillboardLookAt ( &pParticle->vNowPos, DxViewPort::GetInstance().GetMatView() )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L545) **call_expression** `DxBillboardLookAt ( &pParticle->vNowPos, DxViewPort::GetInstance().GetMatView() )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L545) **call_expression** `DxViewPort::GetInstance()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L545) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L547) **assignment_expression** `vLocal = D3DXVECTOR3( -fScale, fScale, 0.f )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L547) **call_expression** `D3DXVECTOR3( -fScale, fScale, 0.f )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L547) **unary_expression** `-fScale`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L548) **binary_expression** `dwFaces*4`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L548) **binary_expression** `dwFaces*4+0`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L548) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+0].p, &vLocal, &matLocal )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L549) **assignment_expression** `vLocal = D3DXVECTOR3( fScale, fScale, 0.f )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L549) **call_expression** `D3DXVECTOR3( fScale, fScale, 0.f )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L550) **binary_expression** `dwFaces*4`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L550) **binary_expression** `dwFaces*4+1`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L550) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+1].p, &vLocal, &matLocal )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L551) **assignment_expression** `vLocal = D3DXVECTOR3( -fScale, -fScale, 0.f )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L551) **call_expression** `D3DXVECTOR3( -fScale, -fScale, 0.f )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L551) **unary_expression** `-fScale`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L552) **binary_expression** `dwFaces*4`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L552) **binary_expression** `dwFaces*4+2`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L552) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+2].p, &vLocal, &matLocal )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L553) **assignment_expression** `vLocal = D3DXVECTOR3( fScale, -fScale, 0.f )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L553) **call_expression** `D3DXVECTOR3( fScale, -fScale, 0.f )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L553) **unary_expression** `-fScale`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L554) **binary_expression** `dwFaces*4`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L554) **binary_expression** `dwFaces*4+3`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L554) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+3].p, &vLocal, &matLocal )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556) **binary_expression** `(((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556) **binary_expression** `((int)(pParticle->Diffuse.w*255))<<24`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556) **binary_expression** `((int)(pParticle->Diffuse.x*255))<<16`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556) **binary_expression** `pParticle->Diffuse.w*255`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556) **binary_expression** `pParticle->Diffuse.x*255`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556) **cast_expression** `(int)(pParticle->Diffuse.w*255)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556) **cast_expression** `(int)(pParticle->Diffuse.x*255)`
- [L556–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556-L557) **assignment_expression** `dwDiffuse = (((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16) + (((int)(pParticle->Diffuse.y*255))<<8) + (int)(pParticle->Diffuse.z*255)`
- [L556–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556-L557) **binary_expression** `(((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16) + (((int)(pParticle->Diffuse.y*255))<<8)`
- [L556–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L556-L557) **binary_expression** `(((int)(pParticle->Diffuse.w*255))<<24) + (((int)(pParticle->Diffuse.x*255))<<16) + (((int)(pParticle->Diffuse.y*255))<<8) + (int)(pParticle->Diffuse.z*255)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L557) **binary_expression** `((int)(pParticle->Diffuse.y*255))<<8`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L557) **binary_expression** `pParticle->Diffuse.y*255`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L557) **binary_expression** `pParticle->Diffuse.z*255`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L557) **cast_expression** `(int)(pParticle->Diffuse.y*255)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L557) **cast_expression** `(int)(pParticle->Diffuse.z*255)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L559) **assignment_expression** `pVertices[dwFaces*4+0].d = dwDiffuse`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L559) **binary_expression** `dwFaces*4`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L559) **binary_expression** `dwFaces*4+0`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L560) **assignment_expression** `pVertices[dwFaces*4+1].d = dwDiffuse`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L560) **binary_expression** `dwFaces*4`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L560) **binary_expression** `dwFaces*4+1`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L561) **assignment_expression** `pVertices[dwFaces*4+2].d = dwDiffuse`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L561) **binary_expression** `dwFaces*4`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L561) **binary_expression** `dwFaces*4+2`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L562) **assignment_expression** `pVertices[dwFaces*4+3].d = dwDiffuse`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L562) **binary_expression** `dwFaces*4`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L562) **binary_expression** `dwFaces*4+3`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L564) **assignment_expression** `pParticle = pParticle->pNext`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L565) **update_expression** `dwFaces++`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L567) **binary_expression** `dwFaces >= MAX_VERTEX`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L567) **if_statement** `if ( dwFaces >= MAX_VERTEX )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L569) **call_expression** `m_pSporeVB->Unlock ()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L570) **binary_expression** `dwFaces*2`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L570) **binary_expression** `dwFaces*4`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L570) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, dwFaces*4, 0, dwFaces*2 )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L572) **goto_statement** `goto _RETURN;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L575) **call_expression** `m_pSporeVB->Unlock ()`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L578) **binary_expression** `dwFaces*2`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L578) **binary_expression** `dwFaces*4`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L578) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, dwFaces*4, 0, dwFaces*2 )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L578) **if_statement** `if ( dwFaces )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L584) **call_expression** `m_pSavedStateBlock->Apply()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L586) **call_expression** `PROFILE_END("<string>")`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L588) **return_statement** `return S_OK;`


### DxEffectSpore::RenderFireFly — [L591–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L591-L676)

`HRESULT DxEffectSpore::RenderFireFly ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L593) **if_statement** `if ( !m_pFireFlyVB )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L593) **return_statement** `return S_OK;`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L593) **unary_expression** `!m_pFireFlyVB`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L595) **call_expression** `PROFILE_BEGIN("<string>")`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L601) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L602) **call_expression** `pd3dDevice->SetTransform( D3DTS_WORLD, &matIdentity )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L605) **call_expression** `m_pFireFlySB_S->Capture()`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L606) **call_expression** `m_pFireFlySB_D->Apply()`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L609) **assignment_expression** `dwFVFSize = PARTICLEVERTEX::FVF`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L610) **assignment_expression** `dwFVFSize = D3DXGetFVFVertexSize ( dwFVFSize )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L610) **call_expression** `D3DXGetFVFVertexSize ( dwFVFSize )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L612) **call_expression** `pd3dDevice->SetIndices ( m_pIB )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L613) **call_expression** `pd3dDevice->SetStreamSource ( 0, m_pFireFlyVB, 0, dwFVFSize )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L614) **call_expression** `pd3dDevice->SetFVF ( PARTICLEVERTEX::FVF )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L616) **call_expression** `pd3dDevice->SetTexture( 0, m_pFireFlyTex )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L618) **assignment_expression** `dwFaces = 0`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L624) **call_expression** `DxViewPort::GetInstance()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L624) **call_expression** `DxViewPort::GetInstance().GetFromPt()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L624) **init_declarator** `& vFromPt = DxViewPort::GetInstance().GetFromPt()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L626) **init_declarator** `* pParticle = m_pFireFlyHead`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L629) **call_expression** `m_pFireFlyVB->Lock ( 0, 0, (VOID**)&pVertices, 0 )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L629) **cast_expression** `(VOID**)&pVertices`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L630) **while_statement** `while ( pParticle )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L632) **assignment_expression** `fScale = pParticle->fSize`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L634) **assignment_expression** `matLocal = DxBillboardLookAt ( &pParticle->vNowPos, DxViewPort::GetInstance().GetMatView() )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L634) **call_expression** `DxBillboardLookAt ( &pParticle->vNowPos, DxViewPort::GetInstance().GetMatView() )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L634) **call_expression** `DxViewPort::GetInstance()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L634) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L636) **assignment_expression** `vLocal = D3DXVECTOR3( -fScale, fScale, 0.f )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L636) **call_expression** `D3DXVECTOR3( -fScale, fScale, 0.f )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L636) **unary_expression** `-fScale`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L637) **binary_expression** `dwFaces*4`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L637) **binary_expression** `dwFaces*4+0`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L637) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+0].p, &vLocal, &matLocal )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L638) **assignment_expression** `vLocal = D3DXVECTOR3( fScale, fScale, 0.f )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L638) **call_expression** `D3DXVECTOR3( fScale, fScale, 0.f )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L639) **binary_expression** `dwFaces*4`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L639) **binary_expression** `dwFaces*4+1`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L639) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+1].p, &vLocal, &matLocal )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L640) **assignment_expression** `vLocal = D3DXVECTOR3( -fScale, -fScale, 0.f )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L640) **call_expression** `D3DXVECTOR3( -fScale, -fScale, 0.f )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L640) **unary_expression** `-fScale`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L641) **binary_expression** `dwFaces*4`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L641) **binary_expression** `dwFaces*4+2`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L641) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+2].p, &vLocal, &matLocal )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L642) **assignment_expression** `vLocal = D3DXVECTOR3( fScale, -fScale, 0.f )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L642) **call_expression** `D3DXVECTOR3( fScale, -fScale, 0.f )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L642) **unary_expression** `-fScale`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L643) **binary_expression** `dwFaces*4`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L643) **binary_expression** `dwFaces*4+3`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L643) **call_expression** `D3DXVec3TransformCoord ( &pVertices[dwFaces*4+3].p, &vLocal, &matLocal )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645) **binary_expression** `(((int)(pParticle->vColor.w))<<24) + (((int)(pParticle->vColor.x))<<16)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645) **binary_expression** `((int)(pParticle->vColor.w))<<24`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645) **binary_expression** `((int)(pParticle->vColor.x))<<16`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645) **cast_expression** `(int)(pParticle->vColor.w)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645) **cast_expression** `(int)(pParticle->vColor.x)`
- [L645–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645-L646) **assignment_expression** `dwDiffuse = (((int)(pParticle->vColor.w))<<24) + (((int)(pParticle->vColor.x))<<16) + (((int)(pParticle->vColor.y))<<8) + (int)(pParticle->vColor.z)`
- [L645–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645-L646) **binary_expression** `(((int)(pParticle->vColor.w))<<24) + (((int)(pParticle->vColor.x))<<16) + (((int)(pParticle->vColor.y))<<8)`
- [L645–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L645-L646) **binary_expression** `(((int)(pParticle->vColor.w))<<24) + (((int)(pParticle->vColor.x))<<16) + (((int)(pParticle->vColor.y))<<8) + (int)(pParticle->vColor.z)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L646) **binary_expression** `((int)(pParticle->vColor.y))<<8`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L646) **cast_expression** `(int)(pParticle->vColor.y)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L646) **cast_expression** `(int)(pParticle->vColor.z)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L648) **assignment_expression** `pVertices[dwFaces*4+0].d = dwDiffuse`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L648) **binary_expression** `dwFaces*4`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L648) **binary_expression** `dwFaces*4+0`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L649) **assignment_expression** `pVertices[dwFaces*4+1].d = dwDiffuse`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L649) **binary_expression** `dwFaces*4`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L649) **binary_expression** `dwFaces*4+1`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L650) **assignment_expression** `pVertices[dwFaces*4+2].d = dwDiffuse`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L650) **binary_expression** `dwFaces*4`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L650) **binary_expression** `dwFaces*4+2`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L651) **assignment_expression** `pVertices[dwFaces*4+3].d = dwDiffuse`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L651) **binary_expression** `dwFaces*4`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L651) **binary_expression** `dwFaces*4+3`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L653) **assignment_expression** `pParticle = pParticle->pNext`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L654) **update_expression** `dwFaces++`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L656) **binary_expression** `dwFaces >= MAX_VERTEX`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L656) **if_statement** `if ( dwFaces >= MAX_VERTEX )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L658) **call_expression** `m_pFireFlyVB->Unlock ()`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L659) **binary_expression** `dwFaces*2`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L659) **binary_expression** `dwFaces*4`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L659) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, dwFaces*4, 0, dwFaces*2 )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L661) **goto_statement** `goto _RETURN;`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L664) **call_expression** `m_pFireFlyVB->Unlock ()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L666) **binary_expression** `dwFaces*2`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L666) **binary_expression** `dwFaces*4`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L666) **call_expression** `pd3dDevice->DrawIndexedPrimitive ( D3DPT_TRIANGLELIST, 0, 0, dwFaces*4, 0, dwFaces*2 )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L666) **if_statement** `if ( dwFaces )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L671) **call_expression** `m_pFireFlySB_S->Apply()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L673) **call_expression** `PROFILE_END("<string>")`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L675) **return_statement** `return S_OK;`


### DxEffectSpore::ResetEdit — [L678–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L678-L692)

`HRESULT DxEffectSpore::ResetEdit ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L680) **assignment_expression** `m_fAlpha = m_fAlphaStart`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L682) **assignment_expression** `m_fAlphaTime1 = MAX_LIFE*m_fAlphaRate1*0.01f`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L682) **binary_expression** `MAX_LIFE*m_fAlphaRate1`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L682) **binary_expression** `MAX_LIFE*m_fAlphaRate1*0.01f`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L683) **assignment_expression** `m_fAlphaTime2 = MAX_LIFE*m_fAlphaRate2*0.01f`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L683) **binary_expression** `MAX_LIFE*m_fAlphaRate2`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L683) **binary_expression** `MAX_LIFE*m_fAlphaRate2*0.01f`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L685) **assignment_expression** `m_fAlphaLDelta1 = (m_fAlphaMid1-m_fAlphaStart)/m_fAlphaTime1`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L685) **binary_expression** `(m_fAlphaMid1-m_fAlphaStart)/m_fAlphaTime1`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L685) **binary_expression** `m_fAlphaMid1-m_fAlphaStart`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L686) **assignment_expression** `m_fAlphaLDelta2 = (m_fAlphaMid2-m_fAlphaMid1)/(m_fAlphaTime2-m_fAlphaTime1)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L686) **binary_expression** `(m_fAlphaMid2-m_fAlphaMid1)/(m_fAlphaTime2-m_fAlphaTime1)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L686) **binary_expression** `m_fAlphaMid2-m_fAlphaMid1`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L686) **binary_expression** `m_fAlphaTime2-m_fAlphaTime1`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L687) **assignment_expression** `m_fAlphaLDelta3 = (m_fAlphaEnd-m_fAlphaMid2)/(MAX_LIFE-m_fAlphaTime2)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L687) **binary_expression** `(m_fAlphaEnd-m_fAlphaMid2)/(MAX_LIFE-m_fAlphaTime2)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L687) **binary_expression** `MAX_LIFE-m_fAlphaTime2`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L687) **binary_expression** `m_fAlphaEnd-m_fAlphaMid2`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L689) **assignment_expression** `m_fSecOne = 1.f/(float)m_nSec`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L689) **binary_expression** `1.f/(float)m_nSec`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L689) **cast_expression** `(float)m_nSec`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L691) **return_statement** `return S_OK;`


### DxEffectSpore::CreateParticle — [L694–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L694-L748)

`HRESULT DxEffectSpore::CreateParticle ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L696) **init_declarator** `nRandHeight = 0`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L700) **assignment_expression** `nRandHeight = rand()%10-10`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L700) **binary_expression** `m_nFlat == 0`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L700) **binary_expression** `rand()%10`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L700) **binary_expression** `rand()%10-10`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L700) **call_expression** `rand()`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L700) **if_statement** `if ( m_nFlat == 0 )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L701) **assignment_expression** `nRandHeight = rand()%30-20`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L701) **binary_expression** `rand()%30`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L701) **binary_expression** `rand()%30-20`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L701) **call_expression** `rand()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L705) **call_expression** `DxViewPort::GetInstance()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L705) **call_expression** `DxViewPort::GetInstance().GetLookatPt ()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L705) **init_declarator** `&vLookatPt = DxViewPort::GetInstance().GetLookatPt ()`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **assignment_expression** `vPos = D3DXVECTOR3( (float)((rand()%400)-200)+vLookatPt.x, vLookatPt.y+nRandHeight, (float)((rand()%400)-200)+vLookatPt.z )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **binary_expression** `(float)((rand()%400)-200)+vLookatPt.x`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **binary_expression** `(float)((rand()%400)-200)+vLookatPt.z`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **binary_expression** `(rand()%400)-200`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **binary_expression** `rand()%400`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **binary_expression** `vLookatPt.y+nRandHeight`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **call_expression** `D3DXVECTOR3( (float)((rand()%400)-200)+vLookatPt.x, vLookatPt.y+nRandHeight, (float)((rand()%400)-200)+vLookatPt.z )`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **call_expression** `rand()`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L707) **cast_expression** `(float)((rand()%400)-200)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **binary_expression** `vPos.x < m_vMax.x`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **binary_expression** `vPos.x < m_vMax.x && vPos.x > m_vMin.x`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **binary_expression** `vPos.x < m_vMax.x && vPos.x > m_vMin.x && vPos.z < m_vMax.z`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **binary_expression** `vPos.x < m_vMax.x && vPos.x > m_vMin.x && vPos.z < m_vMax.z && vPos.z > m_vMin.z`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **binary_expression** `vPos.x > m_vMin.x`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **binary_expression** `vPos.z < m_vMax.z`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **binary_expression** `vPos.z > m_vMin.z`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L711) **if_statement** `if ( vPos.x < m_vMax.x && vPos.x > m_vMin.x && vPos.z < m_vMax.z && vPos.z > m_vMin.z )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L713) **call_expression** `GASSERT(m_pParticlePool)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L715) **init_declarator** `* pParticle = NULL`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L719) **assignment_expression** `pParticle = m_pParticlePool->New()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L719) **call_expression** `m_pParticlePool->New()`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L723) **assignment_expression** `pParticle->pNext = m_pParticleHead`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L724) **assignment_expression** `m_pParticleHead = pParticle`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L726) **assignment_expression** `pParticle->vNowPos = D3DXVECTOR3 ( vPos.x, vPos.y, vPos.z )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L726) **call_expression** `D3DXVECTOR3 ( vPos.x, vPos.y, vPos.z )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L727) **assignment_expression** `pParticle->fPrevY = 0.f`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L728) **assignment_expression** `pParticle->iState = 0`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L729) **assignment_expression** `pParticle->nRand = m_nAddNum`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L730) **assignment_expression** `pParticle->iLeft = ((int)m_fTime+pParticle->nRand)%4 + 1`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L730) **binary_expression** `((int)m_fTime+pParticle->nRand)%4`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L730) **binary_expression** `((int)m_fTime+pParticle->nRand)%4 + 1`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L730) **binary_expression** `(int)m_fTime+pParticle->nRand`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L730) **cast_expression** `(int)m_fTime`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L731) **assignment_expression** `pParticle->iRight = ((int)m_fTime+pParticle->nRand)%4 + 1`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L731) **binary_expression** `((int)m_fTime+pParticle->nRand)%4`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L731) **binary_expression** `((int)m_fTime+pParticle->nRand)%4 + 1`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L731) **binary_expression** `(int)m_fTime+pParticle->nRand`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L731) **cast_expression** `(int)m_fTime`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L732) **assignment_expression** `pParticle->fSpeed = m_fSpeed`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L733) **assignment_expression** `pParticle->fLife = 0.f`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L734) **assignment_expression** `pParticle->fTexRotate = 0.f`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L735) **assignment_expression** `pParticle->Diffuse.w = m_fAlphaStart`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L736) **assignment_expression** `pParticle->Diffuse.x = m_vColor.x*DIV_1_255`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L736) **binary_expression** `m_vColor.x*DIV_1_255`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L737) **assignment_expression** `pParticle->Diffuse.y = m_vColor.y*DIV_1_255`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L737) **binary_expression** `m_vColor.y*DIV_1_255`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L738) **assignment_expression** `pParticle->Diffuse.z = m_vColor.z*DIV_1_255`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L738) **binary_expression** `m_vColor.z*DIV_1_255`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L740) **update_expression** `m_nAddNum++`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L742) **binary_expression** `m_nAddNum >= INT_MAX`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L742) **if_statement** `if ( m_nAddNum >= INT_MAX) // 오버`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L743) **assignment_expression** `m_nAddNum = 0`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L747) **return_statement** `return S_OK;`


### DxEffectSpore::Update — [L750–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L750-L836)

`HRESULT DxEffectSpore::Update ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L753) **call_expression** `DxWeatherMan::GetInstance()`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L753) **call_expression** `DxWeatherMan::GetInstance()->GetWindDirec ()`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L753) **init_declarator** `*vDirctWind = DxWeatherMan::GetInstance()->GetWindDirec ()`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L756) **init_declarator** `* pParticlePrev = NULL`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L757) **init_declarator** `* pParticle = m_pParticleHead`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L758) **while_statement** `while ( pParticle )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L761) **binary_expression** `MAX_LIFE < pParticle->fLife`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L761) **if_statement** `if ( MAX_LIFE < pParticle->fLife \|\| (pParticle->vNowPos.x > m_vMax.x \|\| pParticle->vNowPos.x < m_vMin.x \|\| pParticle->vNowPos.z > m_vMax.z \|\| pParticle->vNowPos.z < m_vMin.z) )`
- [L761–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L761-L762) **binary_expression** `MAX_LIFE < pParticle->fLife \|\| (pParticle->vNowPos.x > m_vMax.x \|\| pParticle->vNowPos.x < m_vMin.x \|\| pParticle->vNowPos.z > m_vMax.z \|\| pParticle->vNowPos.z < m_vMin.z)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L762) **binary_expression** `pParticle->vNowPos.x < m_vMin.x`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L762) **binary_expression** `pParticle->vNowPos.x > m_vMax.x`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L762) **binary_expression** `pParticle->vNowPos.x > m_vMax.x \|\| pParticle->vNowPos.x < m_vMin.x`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L762) **binary_expression** `pParticle->vNowPos.x > m_vMax.x \|\| pParticle->vNowPos.x < m_vMin.x \|\| pParticle->vNowPos.z > m_vMax.z`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L762) **binary_expression** `pParticle->vNowPos.x > m_vMax.x \|\| pParticle->vNowPos.x < m_vMin.x \|\| pParticle->vNowPos.z > m_vMax.z \|\| pParticle->vNowPos.z < m_vMin.z`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L762) **binary_expression** `pParticle->vNowPos.z < m_vMin.z`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L762) **binary_expression** `pParticle->vNowPos.z > m_vMax.z`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L764) **init_declarator** `* pParticleThis = pParticle`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L768) **binary_expression** `pParticle == m_pParticleHead`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L768) **if_statement** `if ( pParticle == m_pParticleHead )`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L770) **assignment_expression** `m_pParticleHead = pParticle->pNext`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L771) **assignment_expression** `pParticlePrev = NULL`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L773) **assignment_expression** `pParticle = m_pParticleHead`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L777) **assignment_expression** `pParticlePrev->pNext = pParticle->pNext`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L779) **assignment_expression** `pParticle = pParticlePrev->pNext`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L784) **call_expression** `PutSleepParticle ( pParticleThis )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L786) **continue_statement** `continue;`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L791) **binary_expression** `pParticle->iState == 1`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L791) **if_statement** `if ( pParticle->iState == 1 )`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp#L793) **assignment_expression** `pParticle->vNowPos.x += ( sinf((m_fTime+pParticle->nRand)*0.5f)*0.1f + vDirctWind->x*0.3f ) * pParticle->fSpeed`
