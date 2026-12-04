# RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp — part 1

[Back to file index](DxEffCharBonePosEff.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L2) `string` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L4) `../DxCommon/DxInputDevice.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L7) `../../DxCommon/TextureManager.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L8) `../Common/SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L9) `../DxCommon/DxDynamicVB.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxDynamicVB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L10) `../G-Logic/GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L12) `../DxCommon/EDITMESHS.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L13) `../DxCommon/DxViewPort.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L14) `./DxEffCharBonePosEff.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.h)


## Types, fields, declarations, enumerators and macros
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L18-L19) **preproc_def** `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L21) **declaration** `extern std::string g_strPICK_BONE;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L22) **declaration** `extern BOOL g_bOBJECT100;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L23) **declaration** `extern BOOL g_bCHAR_EDIT_RUN;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L24) **declaration** `extern BOOL g_bPREVIEW_CHAR_RENDER;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L26) **declaration** `DWORD DxEffCharBonePosEff::TYPEID = EMEFFCHAR_BONEPOSEFF;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L27) **declaration** `DWORD DxEffCharBonePosEff::VERSION = 0x0100;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L28) **declaration** `char DxEffCharBonePosEff::NAME[MAX_PATH] = "<string>";`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L30) **declaration** `DxEffCharBonePosEff::PARTICLEPOOL* DxEffCharBonePosEff::m_pParticlePool = NULL;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L31) **declaration** `VERTEXCOLORTEX2 DxEffCharBonePosEff::m_pVertices[MAX_FACE*4];`


## Conditional compilation and directives
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L17) `#ifdef _DEBUG`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L18) `#define new DEBUG_NEW`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L19) `#endif`


## Function list
- [L33–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L33-L46) `DxEffCharBonePosEff::DxEffCharBonePosEff(void) : DxEffChar(), m_fElapsedTime(0.f), m_nPrevKeyTime(-1), m_pParticleHEAD(NULL), m_pTexture(NULL), m_fParticleADD(0.f), m_fSizeDiff(0.f), m_fLifeDiff(0.f), m_fVelocityDiff(0.f), m_fRotateDiff(0.f), m_pBoneTran(NULL)` → [`DxEffCharBonePosEff`](../../../../symbols/60.md#sym-60cd1230dbbddab18a3289937eb7e86b20006c59)
- [L48–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L48-L60) `DxEffCharBonePosEff::~DxEffCharBonePosEff(void)` → [`~DxEffCharBonePosEff`](../../../../symbols/cc.md#sym-cc6553090a891501b1d26e3c2e0ff631a1ea2baf)
- [L62–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L62-L77) `DxEffChar* DxEffCharBonePosEff::CloneInstance ( LPDIRECT3DDEVICEQ pd3dDevice, DxCharPart* pCharPart, DxSkinPiece* pSkinPiece )` → [`CloneInstance`](../../../../symbols/88.md#sym-88be3133f7c26a7132a8ef5dccd52b6715d37e74)
- [L79–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L79-L84) `HRESULT DxEffCharBonePosEff::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`CreateDevice`](../../../../symbols/de.md#sym-de276deff051fa8de7db996639006882912c22cb)
- [L86–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L86-L91) `HRESULT DxEffCharBonePosEff::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`ReleaseDevice`](../../../../symbols/f9.md#sym-f949418f7280417adfaf7ab0ddc3a64d3d8a5daa)
- [L93–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L93-L96) `HRESULT DxEffCharBonePosEff::OneTimeSceneInit ()` → [`OneTimeSceneInit`](../../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L98–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L98-L108) `HRESULT DxEffCharBonePosEff::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L110–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L110-L120) `HRESULT DxEffCharBonePosEff::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L122-L125) `HRESULT DxEffCharBonePosEff::InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L127–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L127-L145) `HRESULT DxEffCharBonePosEff::DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L147-L150) `HRESULT DxEffCharBonePosEff::FinalCleanup ()` → [`FinalCleanup`](../../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L152–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L152-L161) `HRESULT DxEffCharBonePosEff::FrameMove( float fTime, float fElapsedTime )` → [`FrameMove`](../../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L163–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L163-L377) `void DxEffCharBonePosEff::RenderEff( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATRIX pMatrix, const float fScale )` → [`RenderEff`](../../../../symbols/1f.md#sym-1fc917ab95cf98e346997671d20d816dc7466429)
- [L379–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L379-L388) `void DxEffCharBonePosEff::ComputeCreatePos( const D3DXVECTOR3& vOffSet )` → [`ComputeCreatePos`](../../../../symbols/31.md#sym-313b35f69d31bd672f569b9b79603a5c97cd6e23)
- [L390–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L390-L460) `void DxEffCharBonePosEff::CreateFrameMoveParticle( float fElapsedTime )` → [`CreateFrameMoveParticle`](../../../../symbols/93.md#sym-93d6240aeb8d9a6945c47a2fb3a5772a5673fb68)
- [L463–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L463-L517) `void DxEffCharBonePosEff::DxCreateParticle( DWORD dwNUM )` → [`DxCreateParticle`](../../../../symbols/b9.md#sym-b9098204a1c4b016ffd265dd4cc3a185cd41f4ae)
- [L520–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L520-L560) `BOOL DxEffCharBonePosEff::DXPARTICLE::FrameMove( EFFCHAR_PROPERTY_BONEPOSEFF& sProp, DXDATA& sData, const float fElpasedTime )` → [`FrameMove`](../../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L562–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L562-L601) `BOOL DxEffCharBonePosEff::DXPARTICLE::FrameMoveAbsolute( EFFCHAR_PROPERTY_BONEPOSEFF& sProp, DXDATA& sData, const float fElpasedTime )` → [`FrameMoveAbsolute`](../../../../symbols/2f.md#sym-2f8d4a543bb1ceb1eb1d874f155de96cff08acd9)
- [L603–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L603-L631) `void DxEffCharBonePosEff::DXPARTICLE::ComputeCreatePos( LPD3DXMATRIX pMatrix, const D3DXVECTOR3& vOffSet )` → [`ComputeCreatePos`](../../../../symbols/31.md#sym-313b35f69d31bd672f569b9b79603a5c97cd6e23)
- [L634–657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L634-L657) `D3DXMATRIX DxEffCharBonePosEff::GetInfluenceMatrix()` → [`GetInfluenceMatrix`](../../../../symbols/4a.md#sym-4aac0dc39cc0ffa210c417ac040b5ad11ae4b92b)
- [L659–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L659-L676) `D3DXVECTOR3 DxEffCharBonePosEff::SetChangeMatrix( const D3DXMATRIX& matWorld )` → [`SetChangeMatrix`](../../../../symbols/47.md#sym-47303b8835e13cb629b270b165d71ebe3c3fae1d)
- [L679–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L679-L684) `void DxEffCharBonePosEff::ResetLocalPos()` → [`ResetLocalPos`](../../../../symbols/1b.md#sym-1bf071a1d82be517efe4496f1fe3402a202e0b1e)
- [L686–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L686-L720) `HRESULT DxEffCharBonePosEff::LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice )` → [`LoadFile`](../../../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L722–734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L722-L734) `HRESULT DxEffCharBonePosEff::SaveFile ( basestream &SFile )` → [`SaveFile`](../../../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31)


### DxEffCharBonePosEff::DxEffCharBonePosEff — [L33–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L33-L46)

`DxEffCharBonePosEff::DxEffCharBonePosEff(void) : DxEffChar(), m_fElapsedTime(0.f), m_nPrevKeyTime(-1), m_pParticleHEAD(NULL), m_pTexture(NULL), m_fParticleADD(0.f), m_fSizeDiff(0.f), m_fLifeDiff(0.f), m_fVelocityDiff(0.f), m_fRotateDiff(0.f), m_pBoneTran(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DxEffCharBonePosEff::~DxEffCharBonePosEff — [L48–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L48-L60)

`DxEffCharBonePosEff::~DxEffCharBonePosEff(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L50) **call_expression** `CleanUp ()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L52) **init_declarator** `* pDel = NULL`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L53) **init_declarator** `* pCur = m_pParticleHEAD`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L54) **while_statement** `while( pCur )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L56) **assignment_expression** `pDel = pCur`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L57) **assignment_expression** `pCur = pCur->m_pNext`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L58) **call_expression** `SAFE_DELETE( pDel )`


### DxEffCharBonePosEff::CloneInstance — [L62–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L62-L77)

`DxEffChar* DxEffCharBonePosEff::CloneInstance ( LPDIRECT3DDEVICEQ pd3dDevice, DxCharPart* pCharPart, DxSkinPiece* pSkinPiece )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L65) **init_declarator** `*pEffCharSingle = new DxEffCharBonePosEff`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L65) **new_expression** `new DxEffCharBonePosEff`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L66) **call_expression** `pEffCharSingle->SetLinkObj ( pCharPart, pSkinPiece )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L67) **call_expression** `pEffCharSingle->SetProperty ( &m_Property )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L69) **assignment_expression** `hr = pEffCharSingle->Create ( pd3dDevice )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L69) **call_expression** `pEffCharSingle->Create ( pd3dDevice )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L70) **call_expression** `FAILED(hr)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L70) **if_statement** `if ( FAILED(hr) )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L72) **call_expression** `SAFE_DELETE(pEffCharSingle)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L73) **return_statement** `return NULL;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L76) **return_statement** `return pEffCharSingle;`


### DxEffCharBonePosEff::CreateDevice — [L79–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L79-L84)

`HRESULT DxEffCharBonePosEff::CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L81) **assignment_expression** `m_pParticlePool = new CMemPool<DXPARTICLE>`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L81) **new_expression** `new CMemPool<DXPARTICLE>`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L83) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::ReleaseDevice — [L86–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L86-L91)

`HRESULT DxEffCharBonePosEff::ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L88) **call_expression** `SAFE_DELETE( m_pParticlePool )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L90) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::OneTimeSceneInit — [L93–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L93-L96)

`HRESULT DxEffCharBonePosEff::OneTimeSceneInit ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L95) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::InitDeviceObjects — [L98–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L98-L108)

`HRESULT DxEffCharBonePosEff::InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L100) **assignment_expression** `m_fSizeDiff = m_vSize.y - m_vSize.x`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L100) **binary_expression** `m_vSize.y - m_vSize.x`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L101) **assignment_expression** `m_fLifeDiff = m_vLife.y - m_vLife.x`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L101) **binary_expression** `m_vLife.y - m_vLife.x`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L102) **assignment_expression** `m_fVelocityDiff = m_vVelocity.y - m_vVelocity.x`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L102) **binary_expression** `m_vVelocity.y - m_vVelocity.x`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L103) **assignment_expression** `m_fRotateDiff = m_vRotate.y - m_vRotate.x`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L103) **binary_expression** `m_vRotate.y - m_vRotate.x`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L105) **call_expression** `TextureManager::LoadTexture( m_szTexture, pd3dDevice, m_pTexture, 0, 0, FALSE )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L107) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::RestoreDeviceObjects — [L110–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L110-L120)

`HRESULT DxEffCharBonePosEff::RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L112) **assignment_expression** `m_sPlayData.dwColorR = (m_dwColor&0xff0000)>>16`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L112) **binary_expression** `(m_dwColor&0xff0000)>>16`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L112) **binary_expression** `m_dwColor&0xff0000`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L113) **assignment_expression** `m_sPlayData.dwColorG = (m_dwColor&0xff00)>>8`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L113) **binary_expression** `(m_dwColor&0xff00)>>8`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L113) **binary_expression** `m_dwColor&0xff00`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L114) **assignment_expression** `m_sPlayData.dwColorB = m_dwColor&0xff`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L114) **binary_expression** `m_dwColor&0xff`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L115) **assignment_expression** `m_sPlayData.dwColorBASE = m_dwColor`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L117) **binary_expression** `m_dwFlag & USE_SEQUENCE`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L117) **call_expression** `m_sSequenceUV.CreateData( m_dwSequenceCol, m_dwSequenceRow )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L117) **if_statement** `if( m_dwFlag & USE_SEQUENCE )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L119) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::InvalidateDeviceObjects — [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L122-L125)

`HRESULT DxEffCharBonePosEff::InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L124) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::DeleteDeviceObjects — [L127–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L127-L145)

`HRESULT DxEffCharBonePosEff::DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L129) **call_expression** `TextureManager::ReleaseTexture( m_szTexture, m_pTexture )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L131) **if_statement** `if( !m_pParticlePool )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L131) **return_statement** `return S_OK;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L131) **unary_expression** `!m_pParticlePool`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L134) **init_declarator** `* pCur = m_pParticleHEAD`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L135) **while_statement** `while( pCur )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L137) **assignment_expression** `pDel = pCur`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L138) **assignment_expression** `pCur = pCur->m_pNext`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L139) **call_expression** `m_pParticlePool->Release( pDel )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L142) **assignment_expression** `m_pParticleHEAD = NULL`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L144) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::FinalCleanup — [L147–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L147-L150)

`HRESULT DxEffCharBonePosEff::FinalCleanup ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L149) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::FrameMove — [L152–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L152-L161)

`HRESULT DxEffCharBonePosEff::FrameMove( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L154) **init_declarator** `hr = S_OK`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L156) **assignment_expression** `m_fElapsedTime = fElapsedTime`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L157) **if_statement** `if( !m_pBoneTran )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L157) **return_statement** `return S_OK;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L157) **unary_expression** `!m_pBoneTran`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L158) **assignment_expression** `m_fElapsedTime = 0.033f`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L158) **binary_expression** `m_fElapsedTime > 0.033f`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L158) **if_statement** `if( m_fElapsedTime > 0.033f )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L160) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::RenderEff — [L163–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L163-L377)

`void DxEffCharBonePosEff::RenderEff( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATRIX pMatrix, const float fScale )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L165) **if_statement** `if( g_bCHAR_EDIT_RUN )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L167) **binary_expression** `m_pSkeleton && !g_bOBJECT100`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L167) **if_statement** `if( m_pSkeleton && !g_bOBJECT100 )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L167) **unary_expression** `!g_bOBJECT100`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L169) **call_expression** `g_strPICK_BONE.c_str()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L169) **call_expression** `m_pSkeleton->CheckSphere( pd3dDevice, g_strPICK_BONE.c_str() )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L171) **assignment_expression** `m_pBoneTran = m_pSkeleton->FindBone( m_szBoneName )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L171) **call_expression** `m_pSkeleton->FindBone( m_szBoneName )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L175) **if_statement** `if( !m_pBoneTran )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L175) **unary_expression** `!m_pBoneTran`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L177) **init_declarator** `vPos( 0.f, 0.f, 0.f )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L178) **assignment_expression** `m_pBoneTran = m_pSkeleton->FindBone( m_szBoneName )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L178) **call_expression** `m_pSkeleton->FindBone( m_szBoneName )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L182) **if_statement** `if( !m_pBoneTran )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L182) **return_statement** `return;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L182) **unary_expression** `!m_pBoneTran`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L185) **init_declarator** `vOffSetPos(0.f,0.f,0.f)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L186) **assignment_expression** `vOffSetPos = m_vLocalPos`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L186) **binary_expression** `m_dwFlag & USE_BONEOFFSETPOS`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L186) **if_statement** `if( m_dwFlag & USE_BONEOFFSETPOS )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L189) **binary_expression** `m_dwFlag & USE_REMAIN`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L189) **if_statement** `if( m_dwFlag & USE_REMAIN )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L191) **binary_expression** `m_nPrevKeyTime != m_dwKeyTime`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L191) **if_statement** `if( m_nPrevKeyTime != m_dwKeyTime )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L193) **call_expression** `ComputeCreatePos( vOffSetPos )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L194) **assignment_expression** `m_nPrevKeyTime = m_dwKeyTime`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L199) **call_expression** `CreateFrameMoveParticle( m_fElapsedTime )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L201) **init_declarator** `nCount(0)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L202) **init_declarator** `fSize(0.f)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L203) **init_declarator** `vLocal(0.f,0.f,0.f)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L204) **init_declarator** `vUp(0.f,1.f,0.f)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L208) **init_declarator** `vTexUV00(0.f,0.f)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L209) **init_declarator** `vTexUV10(0.f,0.f)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L210) **init_declarator** `vTexUV01(0.f,0.f)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L211) **init_declarator** `vTexUV11(0.f,0.f)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L212) **init_declarator** `fOffsetWidth(0.f)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L213) **init_declarator** `fOffsetHeight(0.f)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L214) **binary_expression** `m_dwFlag & USE_SEQUENCE`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L214) **if_statement** `if( m_dwFlag & USE_SEQUENCE )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L216) **assignment_expression** `fOffsetWidth = m_sSequenceUV.GetOffsetWidth()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L216) **call_expression** `m_sSequenceUV.GetOffsetWidth()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L217) **assignment_expression** `fOffsetHeight = m_sSequenceUV.GetOffsetHeight()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L217) **call_expression** `m_sSequenceUV.GetOffsetHeight()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L221) **init_declarator** `vBasePos(0.f,0.f,0.f)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L222) **call_expression** `DxBillboardLookAt( &vBasePos, DxViewPort::GetInstance().GetMatView() )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L222) **call_expression** `DxViewPort::GetInstance()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L222) **call_expression** `DxViewPort::GetInstance().GetMatView()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L222) **init_declarator** `matLocal = DxBillboardLookAt( &vBasePos, DxViewPort::GetInstance().GetMatView() )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L224) **if_statement** `if ( g_bPREVIEW_CHAR_RENDER )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L226) **call_expression** `D3DXVECTOR3( 0.0f, 0.3f, -35.0f )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L226) **init_declarator** `vFromPtLocal = D3DXVECTOR3( 0.0f, 0.3f, -35.0f )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L227) **call_expression** `D3DXVECTOR3( -0.02f, 0.0f, 5.0f )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L227) **init_declarator** `vLookatPtLocal = D3DXVECTOR3( -0.02f, 0.0f, 5.0f )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L228) **call_expression** `D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L228) **init_declarator** `vUpVecLocal = D3DXVECTOR3( 0.0f, 1.0f, 0.0f )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L230) **call_expression** `D3DXMatrixIdentity ( &matViewLocal )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L231) **call_expression** `D3DXMatrixLookAtLH ( &matViewLocal, &vFromPtLocal, &vLookatPtLocal, &vUpVecLocal )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L233) **assignment_expression** `matLocal = DxBillboardLookAt( &vBasePos, matViewLocal )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L233) **call_expression** `DxBillboardLookAt( &vBasePos, matViewLocal )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L236) **binary_expression** `D3DX_PI*0.5f`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L236) **init_declarator** `fHalfPI = D3DX_PI*0.5f`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L237) **binary_expression** `D3DX_PI*1.5f`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L237) **init_declarator** `fOneHalfPI = D3DX_PI*1.5f`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L240) **init_declarator** `* pCur = m_pParticleHEAD`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L241) **while_statement** `while( pCur )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L243) **binary_expression** `nCount >= MAX_FACE`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L243) **break_statement** `break;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L243) **if_statement** `if( nCount >= MAX_FACE )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L246) **binary_expression** `m_dwFlag & USE_ROTATE`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L246) **if_statement** `if( m_dwFlag & USE_ROTATE )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L249) **assignment_expression** `pCur->m_fRotate += pCur->m_fRotateVel*m_fElapsedTime`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L249) **binary_expression** `pCur->m_fRotateVel*m_fElapsedTime`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L252) **assignment_expression** `fSize = pCur->m_fSize*fScale`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L252) **binary_expression** `pCur->m_fSize*fScale`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L255) **assignment_expression** `vLocal = D3DXVECTOR3( fSize*sinf(pCur->m_fRotate), fSize*cosf(pCur->m_fRotate), 0.f )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L255) **binary_expression** `fSize*cosf(pCur->m_fRotate)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L255) **binary_expression** `fSize*sinf(pCur->m_fRotate)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L255) **call_expression** `D3DXVECTOR3( fSize*sinf(pCur->m_fRotate), fSize*cosf(pCur->m_fRotate), 0.f )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L255) **call_expression** `cosf(pCur->m_fRotate)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L255) **call_expression** `sinf(pCur->m_fRotate)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L256) **binary_expression** `(nCount*4)+0`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L256) **binary_expression** `nCount*4`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L256) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+0].vPos, &vLocal, &matLocal )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L257) **assignment_expression** `vLocal = D3DXVECTOR3( fSize*sinf(pCur->m_fRotate+fHalfPI), fSize*cosf(pCur->m_fRotate+fHalfPI), 0.f )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L257) **binary_expression** `fSize*cosf(pCur->m_fRotate+fHalfPI)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L257) **binary_expression** `fSize*sinf(pCur->m_fRotate+fHalfPI)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L257) **binary_expression** `pCur->m_fRotate+fHalfPI`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L257) **call_expression** `D3DXVECTOR3( fSize*sinf(pCur->m_fRotate+fHalfPI), fSize*cosf(pCur->m_fRotate+fHalfPI), 0.f )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L257) **call_expression** `cosf(pCur->m_fRotate+fHalfPI)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L257) **call_expression** `sinf(pCur->m_fRotate+fHalfPI)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L258) **binary_expression** `(nCount*4)+1`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L258) **binary_expression** `nCount*4`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L258) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+1].vPos, &vLocal, &matLocal )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L259) **assignment_expression** `vLocal = D3DXVECTOR3( fSize*sinf(pCur->m_fRotate+fOneHalfPI), fSize*cosf(pCur->m_fRotate+fOneHalfPI), 0.f )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L259) **binary_expression** `fSize*cosf(pCur->m_fRotate+fOneHalfPI)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L259) **binary_expression** `fSize*sinf(pCur->m_fRotate+fOneHalfPI)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L259) **binary_expression** `pCur->m_fRotate+fOneHalfPI`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L259) **call_expression** `D3DXVECTOR3( fSize*sinf(pCur->m_fRotate+fOneHalfPI), fSize*cosf(pCur->m_fRotate+fOneHalfPI), 0.f )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L259) **call_expression** `cosf(pCur->m_fRotate+fOneHalfPI)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L259) **call_expression** `sinf(pCur->m_fRotate+fOneHalfPI)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L260) **binary_expression** `(nCount*4)+2`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L260) **binary_expression** `nCount*4`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L260) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+2].vPos, &vLocal, &matLocal )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L261) **assignment_expression** `vLocal = D3DXVECTOR3( fSize*sinf(pCur->m_fRotate+D3DX_PI), fSize*cosf(pCur->m_fRotate+D3DX_PI), 0.f )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L261) **binary_expression** `fSize*cosf(pCur->m_fRotate+D3DX_PI)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L261) **binary_expression** `fSize*sinf(pCur->m_fRotate+D3DX_PI)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L261) **binary_expression** `pCur->m_fRotate+D3DX_PI`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L261) **call_expression** `D3DXVECTOR3( fSize*sinf(pCur->m_fRotate+D3DX_PI), fSize*cosf(pCur->m_fRotate+D3DX_PI), 0.f )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L261) **call_expression** `cosf(pCur->m_fRotate+D3DX_PI)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L261) **call_expression** `sinf(pCur->m_fRotate+D3DX_PI)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L262) **binary_expression** `(nCount*4)+3`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L262) **binary_expression** `nCount*4`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L262) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+3].vPos, &vLocal, &matLocal )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L267) **assignment_expression** `fSize = pCur->m_fSize*fScale`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L267) **binary_expression** `pCur->m_fSize*fScale`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L270) **assignment_expression** `vLocal = D3DXVECTOR3( -fSize, fSize, 0.f )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L270) **call_expression** `D3DXVECTOR3( -fSize, fSize, 0.f )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L270) **unary_expression** `-fSize`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L271) **binary_expression** `(nCount*4)+0`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L271) **binary_expression** `nCount*4`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L271) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+0].vPos, &vLocal, &matLocal )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L272) **assignment_expression** `vLocal = D3DXVECTOR3( fSize, fSize, 0.f )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L272) **call_expression** `D3DXVECTOR3( fSize, fSize, 0.f )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L273) **binary_expression** `(nCount*4)+1`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L273) **binary_expression** `nCount*4`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L273) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+1].vPos, &vLocal, &matLocal )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L274) **assignment_expression** `vLocal = D3DXVECTOR3( -fSize, -fSize, 0.f )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L274) **call_expression** `D3DXVECTOR3( -fSize, -fSize, 0.f )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L274) **unary_expression** `-fSize`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L275) **binary_expression** `(nCount*4)+2`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L275) **binary_expression** `nCount*4`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L275) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+2].vPos, &vLocal, &matLocal )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L276) **assignment_expression** `vLocal = D3DXVECTOR3( fSize, -fSize, 0.f )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L276) **call_expression** `D3DXVECTOR3( fSize, -fSize, 0.f )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L276) **unary_expression** `-fSize`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L277) **binary_expression** `(nCount*4)+3`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L277) **binary_expression** `nCount*4`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L277) **call_expression** `D3DXVec3TransformCoord( &m_pVertices[(nCount*4)+3].vPos, &vLocal, &matLocal )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L280) **binary_expression** `m_dwFlag&USE_REMAIN`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L280) **if_statement** `if( m_dwFlag&USE_REMAIN )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L282) **assignment_expression** `vBasePos = pCur->m_vPos`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L286) **assignment_expression** `vBasePos = pCur->m_vPos + vOffSetPos`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L286) **binary_expression** `pCur->m_vPos + vOffSetPos`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L287) **call_expression** `D3DXVec3TransformCoord( &vBasePos, &vBasePos, &m_pBoneTran->matCombined )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L290) **assignment_expression** `m_pVertices[(nCount*4)+0].vPos += vBasePos`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L290) **binary_expression** `(nCount*4)+0`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L290) **binary_expression** `nCount*4`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L291) **assignment_expression** `m_pVertices[(nCount*4)+1].vPos += vBasePos`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L291) **binary_expression** `(nCount*4)+1`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L291) **binary_expression** `nCount*4`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L292) **assignment_expression** `m_pVertices[(nCount*4)+2].vPos += vBasePos`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L292) **binary_expression** `(nCount*4)+2`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L292) **binary_expression** `nCount*4`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L293) **assignment_expression** `m_pVertices[(nCount*4)+3].vPos += vBasePos`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L293) **binary_expression** `(nCount*4)+3`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L293) **binary_expression** `nCount*4`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L295) **init_declarator** `& dwColor = pCur->m_dwColor`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L296) **assignment_expression** `m_pVertices[(nCount*4)+0].dwColor = dwColor`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L296) **binary_expression** `(nCount*4)+0`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L296) **binary_expression** `nCount*4`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L297) **assignment_expression** `m_pVertices[(nCount*4)+1].dwColor = dwColor`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L297) **binary_expression** `(nCount*4)+1`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L297) **binary_expression** `nCount*4`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L298) **assignment_expression** `m_pVertices[(nCount*4)+2].dwColor = dwColor`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L298) **binary_expression** `(nCount*4)+2`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L298) **binary_expression** `nCount*4`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L299) **assignment_expression** `m_pVertices[(nCount*4)+3].dwColor = dwColor`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L299) **binary_expression** `(nCount*4)+3`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L299) **binary_expression** `nCount*4`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L301) **binary_expression** `m_dwFlag & USE_SEQUENCE`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L301) **if_statement** `if( m_dwFlag & USE_SEQUENCE )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L303) **assignment_expression** `pTexUV = m_sSequenceUV.GetTexUV( m_sSequenceUV.GetTexCount(pCur->m_fRate) )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L303) **call_expression** `m_sSequenceUV.GetTexCount(pCur->m_fRate)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L303) **call_expression** `m_sSequenceUV.GetTexUV( m_sSequenceUV.GetTexCount(pCur->m_fRate) )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L304) **if_statement** `if( !pTexUV )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L304) **unary_expression** `!pTexUV`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L306) **assignment_expression** `pCur = pCur->m_pNext`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L307) **continue_statement** `continue;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L309) **assignment_expression** `vTexUV00 = vTexUV10 = vTexUV01 = vTexUV11 = *pTexUV`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L309) **assignment_expression** `vTexUV01 = vTexUV11 = *pTexUV`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L309) **assignment_expression** `vTexUV10 = vTexUV01 = vTexUV11 = *pTexUV`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L309) **assignment_expression** `vTexUV11 = *pTexUV`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L311) **assignment_expression** `vTexUV10.x += fOffsetWidth`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L312) **assignment_expression** `vTexUV01.y += fOffsetHeight`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L313) **assignment_expression** `vTexUV11.x += fOffsetWidth`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L314) **assignment_expression** `vTexUV11.y += fOffsetHeight`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L316) **assignment_expression** `m_pVertices[(nCount*4)+0].vTex01 = vTexUV00`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L316) **binary_expression** `(nCount*4)+0`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L316) **binary_expression** `nCount*4`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L317) **assignment_expression** `m_pVertices[(nCount*4)+1].vTex01 = vTexUV10`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L317) **binary_expression** `(nCount*4)+1`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L317) **binary_expression** `nCount*4`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L318) **assignment_expression** `m_pVertices[(nCount*4)+2].vTex01 = vTexUV01`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L318) **binary_expression** `(nCount*4)+2`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L318) **binary_expression** `nCount*4`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L319) **assignment_expression** `m_pVertices[(nCount*4)+3].vTex01 = vTexUV11`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L319) **binary_expression** `(nCount*4)+3`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L319) **binary_expression** `nCount*4`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L323) **assignment_expression** `m_pVertices[(nCount*4)+0].vTex01 = D3DXVECTOR2( 0.f, 0.f )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L323) **binary_expression** `(nCount*4)+0`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L323) **binary_expression** `nCount*4`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L323) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L324) **assignment_expression** `m_pVertices[(nCount*4)+1].vTex01 = D3DXVECTOR2( 1.f, 0.f )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L324) **binary_expression** `(nCount*4)+1`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L324) **binary_expression** `nCount*4`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L324) **call_expression** `D3DXVECTOR2( 1.f, 0.f )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L325) **assignment_expression** `m_pVertices[(nCount*4)+2].vTex01 = D3DXVECTOR2( 0.f, 1.f )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L325) **binary_expression** `(nCount*4)+2`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L325) **binary_expression** `nCount*4`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L325) **call_expression** `D3DXVECTOR2( 0.f, 1.f )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L326) **assignment_expression** `m_pVertices[(nCount*4)+3].vTex01 = D3DXVECTOR2( 1.f, 1.f )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L326) **binary_expression** `(nCount*4)+3`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L326) **binary_expression** `nCount*4`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L326) **call_expression** `D3DXVECTOR2( 1.f, 1.f )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L329) **assignment_expression** `m_pVertices[(nCount*4)+0].vTex02 = D3DXVECTOR2( 0.f, 0.f )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L329) **binary_expression** `(nCount*4)+0`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L329) **binary_expression** `nCount*4`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L329) **call_expression** `D3DXVECTOR2( 0.f, 0.f )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L330) **assignment_expression** `m_pVertices[(nCount*4)+1].vTex02 = D3DXVECTOR2( 1.f, 0.f )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L330) **binary_expression** `(nCount*4)+1`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L330) **binary_expression** `nCount*4`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L330) **call_expression** `D3DXVECTOR2( 1.f, 0.f )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L331) **assignment_expression** `m_pVertices[(nCount*4)+2].vTex02 = D3DXVECTOR2( 0.f, 1.f )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L331) **binary_expression** `(nCount*4)+2`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L331) **binary_expression** `nCount*4`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L331) **call_expression** `D3DXVECTOR2( 0.f, 1.f )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L332) **assignment_expression** `m_pVertices[(nCount*4)+3].vTex02 = D3DXVECTOR2( 1.f, 1.f )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L332) **binary_expression** `(nCount*4)+3`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L332) **binary_expression** `nCount*4`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L332) **call_expression** `D3DXVECTOR2( 1.f, 1.f )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L334) **assignment_expression** `pCur = pCur->m_pNext`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L335) **update_expression** `++nCount`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L339) **binary_expression** `nCount > 0`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L339) **if_statement** `if( nCount > 0 )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L341) **call_expression** `OPTMManager::GetInstance()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L341) **call_expression** `OPTMManager::GetInstance().m_sCharParticle.GetData()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L341) **init_declarator** `* pData = OPTMManager::GetInstance().m_sCharParticle.GetData()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L344) **init_declarator** `dwFlag = D3DLOCK_NOOVERWRITE`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L345) **binary_expression** `nCount*sizeof(VERTEXCOLORTEX2)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L345) **binary_expression** `nCount*sizeof(VERTEXCOLORTEX2)*4`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L345) **init_declarator** `dwVertexSizeFULL = nCount*sizeof(VERTEXCOLORTEX2)*4`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L345) **sizeof_expression** `sizeof(VERTEXCOLORTEX2)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L346) **binary_expression** `DxDynamicVB::m_sVB.nOffsetToLock + dwVertexSizeFULL`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L346) **binary_expression** `DxDynamicVB::m_sVB.nOffsetToLock + dwVertexSizeFULL > DxDynamicVB::m_sVB.nFullByte`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L346) **if_statement** `if( DxDynamicVB::m_sVB.nOffsetToLock + dwVertexSizeFULL > DxDynamicVB::m_sVB.nFullByte )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L349) **call_expression** `OPTMManager::GetInstance()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L349) **call_expression** `OPTMManager::GetInstance().Render( pd3dDevice )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L351) **assignment_expression** `dwFlag = D3DLOCK_DISCARD`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L352) **assignment_expression** `DxDynamicVB::m_sVB.nVertexCount = 0`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L353) **assignment_expression** `DxDynamicVB::m_sVB.nOffsetToLock = 0`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L357) **assignment_expression** `pData->pTex = m_pTexture`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L358) **assignment_expression** `pData->nVertexCount = DxDynamicVB::m_sVB.nVertexCount`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L359) **assignment_expression** `pData->nFaceCount = nCount`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L363) **call_expression** `DxDynamicVB::m_sVB.pVB->Lock( DxDynamicVB::m_sVB.nOffsetToLock, dwVertexSizeFULL, (VOID**)&pVertices, dwFlag )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L363) **cast_expression** `(VOID**)&pVertices`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L364) **call_expression** `memcpy( pVertices, m_pVertices, dwVertexSizeFULL )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L365) **call_expression** `DxDynamicVB::m_sVB.pVB->Unlock ()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L368) **assignment_expression** `DxDynamicVB::m_sVB.nVertexCount += nCount*4`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L368) **binary_expression** `nCount*4`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L369) **assignment_expression** `DxDynamicVB::m_sVB.nOffsetToLock += dwVertexSizeFULL`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L372) **call_expression** `OPTMManager::GetInstance()`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L372) **call_expression** `OPTMManager::GetInstance().m_sCharParticle.InsertData( pData )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L374) **if_statement** `if ( g_bPREVIEW_CHAR_RENDER )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L375) **call_expression** `OPTMManager::GetInstance()`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L375) **call_expression** `OPTMManager::GetInstance().Render( pd3dDevice )`


### DxEffCharBonePosEff::ComputeCreatePos — [L379–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L379-L388)

`void DxEffCharBonePosEff::ComputeCreatePos( const D3DXVECTOR3& vOffSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L381) **init_declarator** `* pCur = m_pParticleHEAD`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L382) **while_statement** `while( pCur )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L385) **call_expression** `pCur->ComputeCreatePos( &m_pBoneTran->matCombined, vOffSet )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L386) **assignment_expression** `pCur = pCur->m_pNext`


### DxEffCharBonePosEff::CreateFrameMoveParticle — [L390–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L390-L460)

`void DxEffCharBonePosEff::CreateFrameMoveParticle( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L392) **binary_expression** `m_dwFlag & USE_REMAIN`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L392) **if_statement** `if( m_dwFlag & USE_REMAIN )`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L394) **init_declarator** `* pPrev = NULL`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L395) **init_declarator** `* pDel = NULL`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L396) **init_declarator** `* pCur = m_pParticleHEAD`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L397) **while_statement** `while( pCur )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L400) **call_expression** `pCur->FrameMoveAbsolute( m_Property, m_sPlayData, m_fElapsedTime )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L400) **if_statement** `if( pCur->FrameMoveAbsolute( m_Property, m_sPlayData, m_fElapsedTime ) ) // 삭제 없음.`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L402) **assignment_expression** `pPrev = pCur`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L403) **assignment_expression** `pCur = pCur->m_pNext`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L405) **if_statement** `if( pPrev ) // 중간 녀석을 삭제 // 백업 필요 없다. pPrev이기 때문에.`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L407) **assignment_expression** `pDel = pCur`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L408) **assignment_expression** `pPrev->m_pNext = pCur->m_pNext`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L410) **assignment_expression** `pCur = pCur->m_pNext`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L411) **call_expression** `m_pParticlePool->Release( pDel )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L415) **assignment_expression** `pDel = pCur`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L416) **assignment_expression** `m_pParticleHEAD = pCur->m_pNext`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L418) **assignment_expression** `pCur = pCur->m_pNext`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L419) **call_expression** `m_pParticlePool->Release( pDel )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L425) **init_declarator** `* pPrev = NULL`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L426) **init_declarator** `* pDel = NULL`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L427) **init_declarator** `* pCur = m_pParticleHEAD`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L428) **while_statement** `while( pCur )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L431) **call_expression** `pCur->FrameMove( m_Property, m_sPlayData, m_fElapsedTime )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L431) **if_statement** `if( pCur->FrameMove( m_Property, m_sPlayData, m_fElapsedTime )) // 삭제 없음.`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L433) **assignment_expression** `pPrev = pCur`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L434) **assignment_expression** `pCur = pCur->m_pNext`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L436) **if_statement** `if( pPrev ) // 중간 녀석을 삭제 // 백업 필요 없다. pPrev이기 때문에.`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L438) **assignment_expression** `pDel = pCur`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L439) **assignment_expression** `pPrev->m_pNext = pCur->m_pNext`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L441) **assignment_expression** `pCur = pCur->m_pNext`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L442) **call_expression** `m_pParticlePool->Release( pDel )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L446) **assignment_expression** `pDel = pCur`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L447) **assignment_expression** `m_pParticleHEAD = pCur->m_pNext`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L449) **assignment_expression** `pCur = pCur->m_pNext`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L450) **call_expression** `m_pParticlePool->Release( pDel )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L455) **assignment_expression** `m_fParticleADD += m_dwParticlePec*fElapsedTime`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L455) **binary_expression** `m_dwParticlePec*fElapsedTime`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L456) **cast_expression** `(DWORD)m_fParticleADD`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L456) **init_declarator** `dwParticleCreate = (DWORD)m_fParticleADD`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L457) **assignment_expression** `m_fParticleADD -= dwParticleCreate`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L459) **call_expression** `DxCreateParticle( dwParticleCreate )`


### DxEffCharBonePosEff::DxCreateParticle — [L463–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L463-L517)

`void DxEffCharBonePosEff::DxCreateParticle( DWORD dwNUM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L465) **binary_expression** `m_dwFlag&USE_REMAIN`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L465) **if_statement** `if( m_dwFlag&USE_REMAIN )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L467) **binary_expression** `dwNUM > 0`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L467) **while_statement** `while( dwNUM > 0 )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L469) **call_expression** `m_pParticlePool->New()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L469) **init_declarator** `* pParticle = m_pParticlePool->New()`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L470) **assignment_expression** `pParticle->m_vDir = D3DXVECTOR3( RANDOM_NUM, RANDOM_NUM, RANDOM_NUM )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L470) **call_expression** `D3DXVECTOR3( RANDOM_NUM, RANDOM_NUM, RANDOM_NUM )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L471) **assignment_expression** `pParticle->m_vPos = pParticle->m_vDir * m_fCreateLength`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L471) **binary_expression** `pParticle->m_vDir * m_fCreateLength`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L472) **assignment_expression** `pParticle->m_fLife = m_vLife.x + m_fLifeDiff*RANDOM_POS`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L472) **binary_expression** `m_fLifeDiff*RANDOM_POS`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L472) **binary_expression** `m_vLife.x + m_fLifeDiff*RANDOM_POS`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L473) **assignment_expression** `pParticle->m_fSize = m_vSize.x + m_fSizeDiff*RANDOM_POS`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L473) **binary_expression** `m_fSizeDiff*RANDOM_POS`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L473) **binary_expression** `m_vSize.x + m_fSizeDiff*RANDOM_POS`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L474) **assignment_expression** `pParticle->m_fVel = m_vVelocity.x + m_fVelocityDiff*RANDOM_POS`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L474) **binary_expression** `m_fVelocityDiff*RANDOM_POS`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L474) **binary_expression** `m_vVelocity.x + m_fVelocityDiff*RANDOM_POS`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L475) **assignment_expression** `pParticle->m_fRotate = m_vRotate.y * RANDOM_POS`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L475) **binary_expression** `m_vRotate.y * RANDOM_POS`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L476) **assignment_expression** `pParticle->m_fRotateVel = m_vRotate.x + m_fRotateDiff*RANDOM_POS`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L476) **binary_expression** `m_fRotateDiff*RANDOM_POS`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L476) **binary_expression** `m_vRotate.x + m_fRotateDiff*RANDOM_POS`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L478) **assignment_expression** `pParticle->m_fSizeBase = pParticle->m_fSize`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L479) **assignment_expression** `pParticle->m_fVelBase = pParticle->m_fVel`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L480) **assignment_expression** `pParticle->m_fSizeDiff = (pParticle->m_fSize*m_vSize.z) - pParticle->m_fSize`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L480) **binary_expression** `(pParticle->m_fSize*m_vSize.z) - pParticle->m_fSize`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L480) **binary_expression** `pParticle->m_fSize*m_vSize.z`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L481) **assignment_expression** `pParticle->m_fVelDiff = (pParticle->m_fVel*m_vVelocity.z) - pParticle->m_fVel`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L481) **binary_expression** `(pParticle->m_fVel*m_vVelocity.z) - pParticle->m_fVel`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L481) **binary_expression** `pParticle->m_fVel*m_vVelocity.z`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L483) **assignment_expression** `pParticle->m_dwFlag = 0L`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L484) **assignment_expression** `pParticle->m_fFirstPosRate = RANDOM_POS`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L485) **assignment_expression** `pParticle->m_vFirstPos = D3DXVECTOR3( 0.f, 0.f, 0.f )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L485) **call_expression** `D3DXVECTOR3( 0.f, 0.f, 0.f )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L487) **assignment_expression** `dwNUM -= 1`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L489) **assignment_expression** `pParticle->m_pNext = m_pParticleHEAD`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L490) **assignment_expression** `m_pParticleHEAD = pParticle`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L495) **binary_expression** `dwNUM > 0`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L495) **while_statement** `while( dwNUM > 0 )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L497) **call_expression** `m_pParticlePool->New()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L497) **init_declarator** `* pParticle = m_pParticlePool->New()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L498) **assignment_expression** `pParticle->m_vDir = D3DXVECTOR3( RANDOM_NUM, RANDOM_NUM, RANDOM_NUM )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L498) **call_expression** `D3DXVECTOR3( RANDOM_NUM, RANDOM_NUM, RANDOM_NUM )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L499) **assignment_expression** `pParticle->m_vPos = pParticle->m_vDir * m_fCreateLength`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L499) **binary_expression** `pParticle->m_vDir * m_fCreateLength`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L500) **assignment_expression** `pParticle->m_fLife = m_vLife.x + m_fLifeDiff*RANDOM_POS`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L500) **binary_expression** `m_fLifeDiff*RANDOM_POS`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L500) **binary_expression** `m_vLife.x + m_fLifeDiff*RANDOM_POS`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L501) **assignment_expression** `pParticle->m_fSize = m_vSize.x + m_fSizeDiff*RANDOM_POS`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L501) **binary_expression** `m_fSizeDiff*RANDOM_POS`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L501) **binary_expression** `m_vSize.x + m_fSizeDiff*RANDOM_POS`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L502) **assignment_expression** `pParticle->m_fVel = m_vVelocity.x + m_fVelocityDiff*RANDOM_POS`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L502) **binary_expression** `m_fVelocityDiff*RANDOM_POS`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L502) **binary_expression** `m_vVelocity.x + m_fVelocityDiff*RANDOM_POS`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L503) **assignment_expression** `pParticle->m_fRotate = m_vRotate.y * RANDOM_POS`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L503) **binary_expression** `m_vRotate.y * RANDOM_POS`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L504) **assignment_expression** `pParticle->m_fRotateVel = m_vRotate.x + m_fRotateDiff*RANDOM_POS`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L504) **binary_expression** `m_fRotateDiff*RANDOM_POS`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L504) **binary_expression** `m_vRotate.x + m_fRotateDiff*RANDOM_POS`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L506) **assignment_expression** `pParticle->m_fSizeBase = pParticle->m_fSize`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L507) **assignment_expression** `pParticle->m_fVelBase = pParticle->m_fVel`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L508) **assignment_expression** `pParticle->m_fSizeDiff = (pParticle->m_fSize*m_vSize.z) - pParticle->m_fSize`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L508) **binary_expression** `(pParticle->m_fSize*m_vSize.z) - pParticle->m_fSize`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L508) **binary_expression** `pParticle->m_fSize*m_vSize.z`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L509) **assignment_expression** `pParticle->m_fVelDiff = (pParticle->m_fVel*m_vVelocity.z) - pParticle->m_fVel`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L509) **binary_expression** `(pParticle->m_fVel*m_vVelocity.z) - pParticle->m_fVel`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L509) **binary_expression** `pParticle->m_fVel*m_vVelocity.z`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L511) **assignment_expression** `dwNUM -= 1`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L513) **assignment_expression** `pParticle->m_pNext = m_pParticleHEAD`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L514) **assignment_expression** `m_pParticleHEAD = pParticle`


### DxEffCharBonePosEff::DXPARTICLE::FrameMove — [L520–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L520-L560)

`BOOL DxEffCharBonePosEff::DXPARTICLE::FrameMove( EFFCHAR_PROPERTY_BONEPOSEFF& sProp, DXDATA& sData, const float fElpasedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L522) **assignment_expression** `m_fTime += fElpasedTime`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L523) **binary_expression** `m_fTime >= m_fLife`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L523) **if_statement** `if( m_fTime >= m_fLife )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L523) **return_statement** `return FALSE;`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L526) **assignment_expression** `m_fRate = m_fTime / m_fLife`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L526) **binary_expression** `m_fTime / m_fLife`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L529) **assignment_expression** `m_fSize = m_fSizeBase + m_fSizeDiff*m_fRate`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L529) **binary_expression** `m_fSizeBase + m_fSizeDiff*m_fRate`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L529) **binary_expression** `m_fSizeDiff*m_fRate`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L529) **binary_expression** `sProp.m_vSize.z != 1.f`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L529) **if_statement** `if( sProp.m_vSize.z != 1.f )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L530) **assignment_expression** `m_fVel = m_fVelBase + m_fVelDiff*m_fRate`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L530) **binary_expression** `m_fVelBase + m_fVelDiff*m_fRate`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L530) **binary_expression** `m_fVelDiff*m_fRate`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L530) **binary_expression** `sProp.m_vVelocity.z != 1.f`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L530) **if_statement** `if( sProp.m_vVelocity.z != 1.f )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L533) **assignment_expression** `m_vPos += m_vDir*m_fVel*fElpasedTime`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L533) **binary_expression** `m_vDir*m_fVel`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L533) **binary_expression** `m_vDir*m_fVel*fElpasedTime`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L536) **binary_expression** `m_fRate < 0.2f`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L536) **if_statement** `if( m_fRate < 0.2f )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L538) **binary_expression** `m_fRate/0.2f`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L538) **init_declarator** `fAlpha = m_fRate/0.2f`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L540) **assignment_expression** `m_dwColor = 0xff000000`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L541) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorR*fAlpha))<<16)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L541) **binary_expression** `((DWORD)(sData.dwColorR*fAlpha))<<16`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L541) **binary_expression** `sData.dwColorR*fAlpha`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L541) **call_expression** `(DWORD)(sData.dwColorR*fAlpha)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L542) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorG*fAlpha))<<8)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L542) **binary_expression** `((DWORD)(sData.dwColorG*fAlpha))<<8`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L542) **binary_expression** `sData.dwColorG*fAlpha`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L542) **call_expression** `(DWORD)(sData.dwColorG*fAlpha)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L543) **assignment_expression** `m_dwColor += (DWORD)(sData.dwColorB*fAlpha)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L543) **binary_expression** `sData.dwColorB*fAlpha`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L543) **call_expression** `(DWORD)(sData.dwColorB*fAlpha)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L545) **binary_expression** `m_fRate > 0.8f`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L545) **if_statement** `if( m_fRate > 0.8f )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L547) **binary_expression** `(m_fRate-0.8f)/0.2f`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L547) **binary_expression** `1.f - ((m_fRate-0.8f)/0.2f)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L547) **binary_expression** `m_fRate-0.8f`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L547) **init_declarator** `fAlpha = 1.f - ((m_fRate-0.8f)/0.2f)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L549) **assignment_expression** `m_dwColor = 0xff000000`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L550) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorR*fAlpha))<<16)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L550) **binary_expression** `((DWORD)(sData.dwColorR*fAlpha))<<16`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L550) **binary_expression** `sData.dwColorR*fAlpha`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L550) **call_expression** `(DWORD)(sData.dwColorR*fAlpha)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L551) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorG*fAlpha))<<8)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L551) **binary_expression** `((DWORD)(sData.dwColorG*fAlpha))<<8`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L551) **binary_expression** `sData.dwColorG*fAlpha`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L551) **call_expression** `(DWORD)(sData.dwColorG*fAlpha)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L552) **assignment_expression** `m_dwColor += (DWORD)(sData.dwColorB*fAlpha)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L552) **binary_expression** `sData.dwColorB*fAlpha`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L552) **call_expression** `(DWORD)(sData.dwColorB*fAlpha)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L556) **assignment_expression** `m_dwColor = sData.dwColorBASE`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L559) **return_statement** `return TRUE;`


### DxEffCharBonePosEff::DXPARTICLE::FrameMoveAbsolute — [L562–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L562-L601)

`BOOL DxEffCharBonePosEff::DXPARTICLE::FrameMoveAbsolute( EFFCHAR_PROPERTY_BONEPOSEFF& sProp, DXDATA& sData, const float fElpasedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L565) **binary_expression** `m_dwFlag&USE_PLAY`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L565) **if_statement** `if( !(m_dwFlag&USE_PLAY) )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L565) **return_statement** `return TRUE;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L565) **unary_expression** `!(m_dwFlag&USE_PLAY)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L567) **assignment_expression** `m_fTime += fElpasedTime`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L568) **binary_expression** `m_fTime >= m_fLife`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L568) **if_statement** `if( m_fTime >= m_fLife )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L568) **return_statement** `return FALSE;`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L571) **assignment_expression** `m_fRate = m_fTime / m_fLife`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L571) **binary_expression** `m_fTime / m_fLife`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L574) **assignment_expression** `m_vPos += m_vDirDiff*m_fVel*fElpasedTime`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L574) **binary_expression** `m_vDirDiff*m_fVel`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L574) **binary_expression** `m_vDirDiff*m_fVel*fElpasedTime`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L577) **binary_expression** `m_fRate < 0.2f`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L577) **if_statement** `if( m_fRate < 0.2f )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L579) **binary_expression** `m_fRate/0.2f`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L579) **init_declarator** `fAlpha = m_fRate/0.2f`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L581) **assignment_expression** `m_dwColor = 0xff000000`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L582) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorR*fAlpha))<<16)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L582) **binary_expression** `((DWORD)(sData.dwColorR*fAlpha))<<16`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L582) **binary_expression** `sData.dwColorR*fAlpha`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L582) **call_expression** `(DWORD)(sData.dwColorR*fAlpha)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L583) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorG*fAlpha))<<8)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L583) **binary_expression** `((DWORD)(sData.dwColorG*fAlpha))<<8`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L583) **binary_expression** `sData.dwColorG*fAlpha`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L583) **call_expression** `(DWORD)(sData.dwColorG*fAlpha)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L584) **assignment_expression** `m_dwColor += (DWORD)(sData.dwColorB*fAlpha)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L584) **binary_expression** `sData.dwColorB*fAlpha`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L584) **call_expression** `(DWORD)(sData.dwColorB*fAlpha)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L586) **binary_expression** `m_fRate > 0.8f`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L586) **if_statement** `if( m_fRate > 0.8f )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L588) **binary_expression** `(m_fRate-0.8f)/0.2f`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L588) **binary_expression** `1.f - ((m_fRate-0.8f)/0.2f)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L588) **binary_expression** `m_fRate-0.8f`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L588) **init_declarator** `fAlpha = 1.f - ((m_fRate-0.8f)/0.2f)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L590) **assignment_expression** `m_dwColor = 0xff000000`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L591) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorR*fAlpha))<<16)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L591) **binary_expression** `((DWORD)(sData.dwColorR*fAlpha))<<16`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L591) **binary_expression** `sData.dwColorR*fAlpha`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L591) **call_expression** `(DWORD)(sData.dwColorR*fAlpha)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L592) **assignment_expression** `m_dwColor += (((DWORD)(sData.dwColorG*fAlpha))<<8)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L592) **binary_expression** `((DWORD)(sData.dwColorG*fAlpha))<<8`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L592) **binary_expression** `sData.dwColorG*fAlpha`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L592) **call_expression** `(DWORD)(sData.dwColorG*fAlpha)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L593) **assignment_expression** `m_dwColor += (DWORD)(sData.dwColorB*fAlpha)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L593) **binary_expression** `sData.dwColorB*fAlpha`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L593) **call_expression** `(DWORD)(sData.dwColorB*fAlpha)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L597) **assignment_expression** `m_dwColor = sData.dwColorBASE`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L600) **return_statement** `return TRUE;`


### DxEffCharBonePosEff::DXPARTICLE::ComputeCreatePos — [L603–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L603-L631)

`void DxEffCharBonePosEff::DXPARTICLE::ComputeCreatePos( LPD3DXMATRIX pMatrix, const D3DXVECTOR3& vOffSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L605) **binary_expression** `m_dwFlag&USE_PLAY`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L605) **if_statement** `if( m_dwFlag&USE_PLAY )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L605) **return_statement** `return;`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L607) **init_declarator** `vPos_1(0.f,0.f,0.f)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L608) **init_declarator** `vPos_2(0.f,0.f,0.f)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L610) **binary_expression** `m_dwFlag&USE_POS1`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L610) **if_statement** `if( m_dwFlag&USE_POS1 ) // 두번째 걸릴때`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L613) **binary_expression** `m_vPos + vOffSet`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L613) **init_declarator** `vPos = m_vPos + vOffSet`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L614) **call_expression** `D3DXVec3TransformCoord( &vPos, &vPos, pMatrix )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L617) **init_declarator** `fRate01 = RANDOM_POS`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L618) **binary_expression** `1.f-fRate01`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L618) **init_declarator** `fRate02 = 1.f-fRate01`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L619) **assignment_expression** `m_vDirDiff = vPos - m_vFirstPos`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L619) **binary_expression** `vPos - m_vFirstPos`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L620) **assignment_expression** `m_vPos = (m_vFirstPos*fRate01) + (vPos*fRate02)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L620) **binary_expression** `(m_vFirstPos*fRate01) + (vPos*fRate02)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L620) **binary_expression** `m_vFirstPos*fRate01`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L620) **binary_expression** `vPos*fRate02`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L622) **assignment_expression** `m_dwFlag \|= USE_PLAY`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L626) **binary_expression** `m_vPos + vOffSet`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L626) **init_declarator** `vPos = m_vPos + vOffSet`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L627) **call_expression** `D3DXVec3TransformCoord( &m_vFirstPos, &vPos, pMatrix )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L629) **assignment_expression** `m_dwFlag \|= USE_POS1`


### DxEffCharBonePosEff::GetInfluenceMatrix — [L634–657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L634-L657)

`D3DXMATRIX DxEffCharBonePosEff::GetInfluenceMatrix()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L637) **call_expression** `D3DXMatrixIdentity( &matWorld )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L639) **if_statement** `if( !m_pSkeleton )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L639) **return_statement** `return matWorld;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L639) **unary_expression** `!m_pSkeleton`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L640) **if_statement** `if( !m_pBoneTran )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L640) **unary_expression** `!m_pBoneTran`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L642) **init_declarator** `vPos( 0.f, 0.f, 0.f )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L643) **assignment_expression** `m_pBoneTran = m_pSkeleton->FindBone( m_szBoneName )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L643) **call_expression** `m_pSkeleton->FindBone( m_szBoneName )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L645) **if_statement** `if( !m_pBoneTran )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L645) **return_statement** `return matWorld;`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L645) **unary_expression** `!m_pBoneTran`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L648) **init_declarator** `vPos(0.f,0.f,0.f)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L649) **call_expression** `D3DXVec3TransformCoord( &vPos, &m_vLocalPos, &m_pBoneTran->matCombined )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L651) **assignment_expression** `matWorld = m_pBoneTran->matCombined`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L652) **assignment_expression** `matWorld._41 = vPos.x`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L653) **assignment_expression** `matWorld._42 = vPos.y`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L654) **assignment_expression** `matWorld._43 = vPos.z`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L656) **return_statement** `return matWorld;`


### DxEffCharBonePosEff::SetChangeMatrix — [L659–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L659-L676)

`D3DXVECTOR3 DxEffCharBonePosEff::SetChangeMatrix( const D3DXMATRIX& matWorld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L661) **call_expression** `D3DXVECTOR3(0.f,0.f,0.f)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L661) **if_statement** `if( !m_pBoneTran )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L661) **return_statement** `return D3DXVECTOR3(0.f,0.f,0.f);`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L661) **unary_expression** `!m_pBoneTran`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L664) **call_expression** `D3DXMatrixInverse( &matInverse, NULL, &m_pBoneTran->matCombined )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L665) **call_expression** `D3DXMatrixMultiply( &matInverse, &matWorld, &matInverse )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L667) **assignment_expression** `m_vLocalPos.x = matInverse._41`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L668) **assignment_expression** `m_vLocalPos.y = matInverse._42`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L669) **assignment_expression** `m_vLocalPos.z = matInverse._43`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L671) **assignment_expression** `m_vLocalPos.x = 0.f`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L671) **binary_expression** `(m_vLocalPos.x>-0.001f) && (m_vLocalPos.x<0.001f)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L671) **binary_expression** `m_vLocalPos.x<0.001f`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L671) **binary_expression** `m_vLocalPos.x>-0.001f`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L671) **if_statement** `if( (m_vLocalPos.x>-0.001f) && (m_vLocalPos.x<0.001f) )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L672) **assignment_expression** `m_vLocalPos.y = 0.f`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L672) **binary_expression** `(m_vLocalPos.y>-0.001f) && (m_vLocalPos.y<0.001f)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L672) **binary_expression** `m_vLocalPos.y<0.001f`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L672) **binary_expression** `m_vLocalPos.y>-0.001f`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L672) **if_statement** `if( (m_vLocalPos.y>-0.001f) && (m_vLocalPos.y<0.001f) )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L673) **assignment_expression** `m_vLocalPos.z = 0.f`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L673) **binary_expression** `(m_vLocalPos.z>-0.001f) && (m_vLocalPos.z<0.001f)`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L673) **binary_expression** `m_vLocalPos.z<0.001f`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L673) **binary_expression** `m_vLocalPos.z>-0.001f`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L673) **if_statement** `if( (m_vLocalPos.z>-0.001f) && (m_vLocalPos.z<0.001f) )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L675) **return_statement** `return m_vLocalPos;`


### DxEffCharBonePosEff::ResetLocalPos — [L679–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L679-L684)

`void DxEffCharBonePosEff::ResetLocalPos()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L681) **assignment_expression** `m_vLocalPos.x = 0.0f`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L682) **assignment_expression** `m_vLocalPos.y = 0.0f`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L683) **assignment_expression** `m_vLocalPos.z = 0.0f`


### DxEffCharBonePosEff::LoadFile — [L686–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L686-L720)

`HRESULT DxEffCharBonePosEff::LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L691) **binary_expression** `SFile >> dwVer`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L692) **binary_expression** `SFile >> dwSize`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L696) **binary_expression** `dwVer == VERSION`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L696) **if_statement** `if ( dwVer == VERSION )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L698) **init_declarator** `dwSize = 0`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L699) **init_declarator** `vPos(0.f,0.f,0.f)`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L702) **call_expression** `SFile.ReadBuffer( &m_Property, sizeof(m_Property) )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L702) **sizeof_expression** `sizeof(m_Property)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L705) **assignment_expression** `hr = Create( pd3dDevice )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L705) **call_expression** `Create( pd3dDevice )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L706) **call_expression** `FAILED(hr)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L706) **if_statement** `if ( FAILED(hr) )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L706) **return_statement** `return hr;`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L711) **call_expression** `CDebugSet::ErrorVersion( "<string>", SFile.GetFileName(), dwVer )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L711) **call_expression** `SFile.GetFileName()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L714) **binary_expression** `SFile.GetfTell()+dwSize`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L714) **call_expression** `SFile.GetfTell()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L714) **call_expression** `SFile.SetOffSet( SFile.GetfTell()+dwSize )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L716) **return_statement** `return E_FAIL;`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L719) **return_statement** `return S_OK;`


### DxEffCharBonePosEff::SaveFile — [L722–734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L722-L734)

`HRESULT DxEffCharBonePosEff::SaveFile ( basestream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L724) **binary_expression** `SFile << TYPEID`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L725) **binary_expression** `SFile << VERSION`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L728) **binary_expression** `SFile << (DWORD) ( sizeof(m_Property) )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L728) **call_expression** `(DWORD) ( sizeof(m_Property) )`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L728) **sizeof_expression** `sizeof(m_Property)`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L731) **call_expression** `SFile.WriteBuffer ( &m_Property, sizeof(m_Property) )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L731) **sizeof_expression** `sizeof(m_Property)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L733) **return_statement** `return S_OK;`


## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L26) **init_declarator** `DxEffCharBonePosEff::TYPEID = EMEFFCHAR_BONEPOSEFF`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L27) **init_declarator** `DxEffCharBonePosEff::VERSION = 0x0100`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L28) **init_declarator** `DxEffCharBonePosEff::NAME[MAX_PATH] = "<string>"`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L30) **init_declarator** `* DxEffCharBonePosEff::m_pParticlePool = NULL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L31) **binary_expression** `MAX_FACE*4`


## Call-name cross-reference candidates
- [`CheckSphere`](../../../../symbols/b7.md#sym-b72b2e4c5a0d3fbc5599ccf52f4799dd118430ac): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L169)
- [`CleanUp`](../../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L50)
- [`ComputeCreatePos`](../../../../symbols/31.md#sym-313b35f69d31bd672f569b9b79603a5c97cd6e23): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L193), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L385)
- [`Create`](../../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L69), [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L705)
- [`CreateData`](../../../../symbols/c9.md#sym-c9adedf9dcf64ae3c422657d514d22140147d0a9): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L117)
- [`CreateFrameMoveParticle`](../../../../symbols/93.md#sym-93d6240aeb8d9a6945c47a2fb3a5772a5673fb68): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L199)
- [`D3DXMatrixIdentity`](../../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L230), [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp#L637)
