# RanSource/Lib_Engine/DxFrame/dsutil.cpp — part 1

[Back to file index](dsutil.cpp.md)

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L11) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L14) `windows.h` — external/unresolved
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L15) `mmsystem.h` — external/unresolved
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L16) `dsound.h` — basename-candidate: [RanSource/Tik/DXInclude/dsound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dsound.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L17) `DSUtil.h` — relative-casefold: [RanSource/Lib_Engine/DxFrame/dsutil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L18) `DXUtil.h` — relative-casefold: [RanSource/Lib_Engine/DxFrame/dxutil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dxutil.h)


## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L10-L11) **preproc_def** `#define STRICT`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L24-L25) **declaration** `const TCHAR* CSoundFXManager::m_tszFXNames[8] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>" };`


## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L10) `#define STRICT`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L22) `#endif`


## Function list
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L31-L35) `CSoundManager::CSoundManager()` → [`CSoundManager`](../../../symbols/08.md#sym-085fb069d33079152782e3d2ba7a9adb17a08e55)
- [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L44-L48) `CSoundManager::~CSoundManager()` → [`~CSoundManager`](../../../symbols/ba.md#sym-ba02cdb7c80dd7774dd320eea114f4b72b67c7c5)
- [L58–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L58-L96) `HRESULT CSoundManager::Initialize( HWND hWnd, DWORD dwCoopLevel, DWORD dwPrimaryChannels, DWORD dwPrimaryFreq, DWORD dwPrimaryBitRate )` → [`Initialize`](../../../symbols/a4.md#sym-a459dff3012da591453989e5860a6fd825f63ce3)
- [L109–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L109-L145) `HRESULT CSoundManager::SetPrimaryBufferFormat( DWORD dwPrimaryChannels, DWORD dwPrimaryFreq, DWORD dwPrimaryBitRate )` → [`SetPrimaryBufferFormat`](../../../symbols/58.md#sym-58fa51b6bdd34667e9181fb4f5c112a44e9fa37a)
- [L154–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L154-L185) `HRESULT CSoundManager::Get3DListenerInterface( LPDIRECTSOUND3DLISTENER* ppDSListener )` → [`Get3DListenerInterface`](../../../symbols/01.md#sym-01cb8e29a7874e0e28ee56a12f683c1e193bf011)
- [L194–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L194-L289) `HRESULT CSoundManager::Create( CSound** ppSound, LPTSTR strWaveFileName, DWORD dwCreationFlags, GUID guid3DAlgorithm, DWORD dwNumBuffers )` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L303–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L303-L379) `HRESULT CSoundManager::CreateFromMemory( CSound** ppSound, BYTE* pbData, ULONG ulDataSize, LPWAVEFORMATEX pwfx, DWORD dwCreationFlags, GUID guid3DAlgorithm, DWORD dwNumBuffers )` → [`CreateFromMemory`](../../../symbols/c6.md#sym-c6888e1696a8113f7441ac51e0d48f7bd3a8d4f8)
- [L389–475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L389-L475) `HRESULT CSoundManager::CreateStreaming( CStreamingSound** ppStreamingSound, LPTSTR strWaveFileName, DWORD dwCreationFlags, GUID guid3DAlgorithm, DWORD dwNotifyCount, DWORD dwNotifySize, HANDLE hNotifyEvent )` → [`CreateStreaming`](../../../symbols/89.md#sym-89aaf3dd349799ee9c80c0acf447336e32bdf683)
- [L484–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L484-L506) `CSound::CSound( LPDIRECTSOUNDBUFFER* apDSBuffer, DWORD dwDSBufferSize, DWORD dwNumBuffers, CWaveFile* pWaveFile )` → [`CSound`](../../../symbols/a6.md#sym-a67d6134569c6fba29265b2cef9f509d03eec57f)
- [L515–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L515-L525) `CSound::~CSound()` → [`~CSound`](../../../symbols/ba.md#sym-ba809a64a6436757035b840f05e2cca26c2cf348)
- [L534–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L534-L607) `HRESULT CSound::FillBufferWithSound( LPDIRECTSOUNDBUFFER pDSB, BOOL bRepeatWavIfBufferLarger )` → [`FillBufferWithSound`](../../../symbols/e7.md#sym-e73c09264b75be64643d31f66bfb829c97a8156b)
- [L617–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L617-L652) `HRESULT CSound::RestoreBuffer( LPDIRECTSOUNDBUFFER pDSB, BOOL* pbWasRestored )` → [`RestoreBuffer`](../../../symbols/cd.md#sym-cdb3ef786d0a935e4b70d120e5fdaf9ac7dfdf9c)
- [L659–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L659-L680) `LPDIRECTSOUNDBUFFER CSound::GetFreeBuffer()` → [`GetFreeBuffer`](../../../symbols/9d.md#sym-9db019caf469f2403bc624da6a586b6e5ae76dd2)
- [L684–709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L684-L709) `LPDIRECTSOUNDBUFFER CSound::GetFreeBuffer( DWORD &BufferID )` → [`GetFreeBuffer`](../../../symbols/9d.md#sym-9db019caf469f2403bc624da6a586b6e5ae76dd2)
- [L715–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L715-L723) `LPDIRECTSOUNDBUFFER CSound::GetBuffer( DWORD dwIndex )` → [`GetBuffer`](../../../symbols/e1.md#sym-e179077f5b191d92bcc76b1b276ac334f3d44b14)
- [L732–743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L732-L743) `HRESULT CSound::Get3DBufferInterface( DWORD dwIndex, LPDIRECTSOUND3DBUFFER* ppDS3DBuffer )` → [`Get3DBufferInterface`](../../../symbols/e0.md#sym-e05c98093108b3fc03bae5a9f9810a9aaf8bacd7)
- [L751–785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L751-L785) `HRESULT CSound::PlayBuffer( DWORD &BufferID, DWORD dwPriority, DWORD dwFlags )` → [`PlayBuffer`](../../../symbols/31.md#sym-31a1e90ca79d5d769c4388debc1b98d8b640de72)
- [L793–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L793-L822) `HRESULT CSound::Play( DWORD dwPriority, DWORD dwFlags )` → [`Play`](../../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13)
- [L830–841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L830-L841) `HRESULT CSound::Stop()` → [`Stop`](../../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f)
- [L843–864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L843-L864) `HRESULT CSound::StopBuffer ( DWORD BufferID )` → [`StopBuffer`](../../../symbols/59.md#sym-590d72dd74d61059eedb0bf96a4ff5120d64f78b)
- [L874–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L874-L885) `HRESULT CSound::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L890–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L890-L898) `HRESULT CSound::ResetBuffer ( DWORD BufferID )` → [`ResetBuffer`](../../../symbols/47.md#sym-47125b7d7d0688e737a128b5fe861e141947382b)
- [L907–925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L907-L925) `BOOL CSound::IsSoundPlaying()` → [`IsSoundPlaying`](../../../symbols/c5.md#sym-c5e5a53031bd20910b544f2a02c32c12e7c79268)
- [L930–947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L930-L947) `BOOL CSound::IsSoundPlayingBuffer ( DWORD BufferID )` → [`IsSoundPlayingBuffer`](../../../symbols/f6.md#sym-f62602341643bd2e375d53429afdf75021cb9ef8)
- [L959–968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L959-L968) `CStreamingSound::CStreamingSound( LPDIRECTSOUNDBUFFER pDSBuffer, DWORD dwDSBufferSize, CWaveFile* pWaveFile, DWORD dwNotifySize ) : CSound( &pDSBuffer, dwDSBufferSize, 1, pWaveFile )` → [`CStreamingSound`](../../../symbols/1e.md#sym-1e7ba92cb4b51309dbc60aa67f629824c1a43b53)
- [L977–979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L977-L979) `CStreamingSound::~CStreamingSound()` → [`~CStreamingSound`](../../../symbols/04.md#sym-0411bc1cf5a1453567753d0ee71dcd52099fc68b)
- [L988–1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L988-L1111) `HRESULT CStreamingSound::HandleWaveStreamNotification( BOOL bLoopedPlay )` → [`HandleWaveStreamNotification`](../../../symbols/98.md#sym-9890daddf9b794a8950ac2769d50715f766e6cb0)
- [L1120–1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1120-L1147) `HRESULT CStreamingSound::Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L1158–1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1158-L1165) `CWaveFile::CWaveFile()` → [`CWaveFile`](../../../symbols/b9.md#sym-b96e8c6c09b2c94f0d3126e478933a18d4e004e6)
- [L1174–1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1174-L1180) `CWaveFile::~CWaveFile()` → [`~CWaveFile`](../../../symbols/b8.md#sym-b89c3bfc7b49bebe549c8fdd1198ab166dbb6460)
- [L1189–1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1189-L1278) `HRESULT CWaveFile::Open( LPTSTR strFileName, WAVEFORMATEX* pwfx, DWORD dwFlags )` → [`Open`](../../../symbols/cf.md#sym-cf9b77061f7b3126b49d50a6fa68f7ca8c26b7a3)
- [L1287–1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1287-L1300) `HRESULT CWaveFile::OpenFromMemory( BYTE* pbData, ULONG ulDataSize, WAVEFORMATEX* pwfx, DWORD dwFlags )` → [`OpenFromMemory`](../../../symbols/3a.md#sym-3ac520965b6d20ce0616759eb6d0190fde6d8f82)
- [L1311–1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1311-L1385) `HRESULT CWaveFile::ReadMMIO()` → [`ReadMMIO`](../../../symbols/17.md#sym-17bd7339002e1cb42bc1806579c33095786992d1)
- [L1394–1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1394-L1397) `DWORD CWaveFile::GetSize()` → [`GetSize`](../../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293)
- [L1407–1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1407-L1445) `HRESULT CWaveFile::ResetFile()` → [`ResetFile`](../../../symbols/ea.md#sym-ea9b5d8cb0b7182acb671110ae209372b1605e8c)
- [L1458–1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1458-L1526) `HRESULT CWaveFile::Read( BYTE* pBuffer, DWORD dwSizeToRead, DWORD* pdwSizeRead )` → [`Read`](../../../symbols/85.md#sym-852b438f91ad9eb2cdd84419a675a216d543c687)
- [L1535–1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1535-L1586) `HRESULT CWaveFile::Close()` → [`Close`](../../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a)
- [L1598–1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1598-L1659) `HRESULT CWaveFile::WriteMMIO( WAVEFORMATEX *pwfxDest )` → [`WriteMMIO`](../../../symbols/14.md#sym-144edcdebe19d9dc0d34d823d78c5a3971163bd8)
- [L1668–1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1668-L1697) `HRESULT CWaveFile::Write( UINT nSizeToWrite, BYTE* pbSrcData, UINT* pnSizeWrote )` → [`Write`](../../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c)
- [L1699–1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1699-L1716) `HRESULT CSoundManager::EnumDevice ( HWND hWnd, int DlgItemID )` → [`EnumDevice`](../../../symbols/9f.md#sym-9f206cca0213e51c158ae5d004ab58e7e91512de)
- [L1722–1755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1722-L1755) `INT_PTR CALLBACK CSoundManager::DSoundEnumCallback( GUID* pGUID, LPSTR strDesc, LPSTR strDrvName, VOID* pContext )` → [`DSoundEnumCallback`](../../../symbols/a1.md#sym-a17ee20ec893ae6888fb162866fab6852fbc7811)
- [L1761–1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1761-L1788) `CSoundFXManager::CSoundFXManager( )` → [`CSoundFXManager`](../../../symbols/43.md#sym-43b96c3c40525056bcc5aab810c311f0bd7e7618)
- [L1797–1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1797-L1804) `CSoundFXManager::~CSoundFXManager( )` → [`~CSoundFXManager`](../../../symbols/8f.md#sym-8f65d3dac69ac18231f2962a527c0539c9987de8)
- [L1815–1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1815-L1837) `HRESULT CSoundFXManager::Initialize( LPDIRECTSOUNDBUFFER lpDSB, BOOL bLoadDefaultParamValues )` → [`Initialize`](../../../symbols/a4.md#sym-a459dff3012da591453989e5860a6fd825f63ce3)
- [L1847–1852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1847-L1852) `HRESULT CSoundFXManager::UnInitialize( )` → [`UnInitialize`](../../../symbols/2f.md#sym-2f81eb7e34e314ad49f46cc84d557b20533cd64f)
- [L1861–1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1861-L1900) `HRESULT CSoundFXManager::LoadDefaultParamValues( )` → [`LoadDefaultParamValues`](../../../symbols/5f.md#sym-5f1bd47911ffcae8ffb44ca60e5cc5c375a2f811)
- [L1909–1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1909-L1936) `HRESULT CSoundFXManager::LoadCurrentFXParameters( )` → [`LoadCurrentFXParameters`](../../../symbols/12.md#sym-1281327b18441bb3925b79aa2153fb644d94e18e)
- [L1942–1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1942-L1994) `HRESULT CSoundFXManager::SetFXEnable( DWORD esfxType )` → [`SetFXEnable`](../../../symbols/c0.md#sym-c0a17b386e42422c40fa1955cf8644d039a56605)
- [L2004–2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2004-L2033) `HRESULT CSoundFXManager::DisableAllFX( )` → [`DisableAllFX`](../../../symbols/1c.md#sym-1c92afef54f71eb9dca9615fef5e9ffcec9daff3)
- [L2042–2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2042-L2063) `HRESULT CSoundFXManager::ActivateFX( )` → [`ActivateFX`](../../../symbols/f0.md#sym-f0a523c04924fe5a0f4e93e10b0a11ef5b736d5d)
- [L2073–2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2073-L2094) `HRESULT CSoundFXManager::EnableGenericFX( GUID guidSFXClass, REFGUID rguidInterface, LPVOID * ppObj )` → [`EnableGenericFX`](../../../symbols/c9.md#sym-c9a68244880472aa17596df02cff646d00bd8fa5)
- [L2097–2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2097-L2100) `const TCHAR* CSoundFXManager::GetFxName ( DWORD esfxType )` → [`GetFxName`](../../../symbols/65.md#sym-653b6c00c04d8bdcc455a2f5402ee58a33332e6a)


### CSoundManager::CSoundManager — [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L31-L35)

`CSoundManager::CSoundManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L33) **assignment_expression** `m_pDS = NULL`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L34) **assignment_expression** `m_DlgID = UINT_MAX`


### CSoundManager::~CSoundManager — [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L44-L48)

`CSoundManager::~CSoundManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L46) **call_expression** `SAFE_RELEASE( m_pDS )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L47) **assignment_expression** `m_DlgID = UINT_MAX`


### CSoundManager::Initialize — [L58–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L58-L96)

`HRESULT CSoundManager::Initialize( HWND hWnd, DWORD dwCoopLevel, DWORD dwPrimaryChannels, DWORD dwPrimaryFreq, DWORD dwPrimaryBitRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L66) **call_expression** `SAFE_RELEASE( m_pDS )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L68) **init_declarator** `* pSoundGUID = NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L70) **binary_expression** `m_DlgID != UINT_MAX`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L70) **if_statement** `if ( m_DlgID != UINT_MAX )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L73) **call_expression** `GetDlgItem( hWnd, m_DlgID )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L73) **init_declarator** `hSoundDeviceCombo = GetDlgItem( hWnd, m_DlgID )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L76) **call_expression** `SendMessage( hSoundDeviceCombo, CB_GETCURSEL, 0, 0 )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L76) **cast_expression** `(INT)SendMessage( hSoundDeviceCombo, CB_GETCURSEL, 0, 0 )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L76) **init_declarator** `nSoundIndex = (INT)SendMessage( hSoundDeviceCombo, CB_GETCURSEL, 0, 0 )`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L79-L80) **assignment_expression** `pSoundGUID = (GUID*) SendMessage( hSoundDeviceCombo, CB_GETITEMDATA, nSoundIndex, 0 )`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L79-L80) **call_expression** `SendMessage( hSoundDeviceCombo, CB_GETITEMDATA, nSoundIndex, 0 )`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L79-L80) **cast_expression** `(GUID*) SendMessage( hSoundDeviceCombo, CB_GETITEMDATA, nSoundIndex, 0 )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L84) **assignment_expression** `hr = DirectSoundCreate8( pSoundGUID, &m_pDS, NULL )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L84) **call_expression** `DirectSoundCreate8( pSoundGUID, &m_pDS, NULL )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L84) **call_expression** `FAILED( hr = DirectSoundCreate8( pSoundGUID, &m_pDS, NULL ) )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L84) **if_statement** `if( FAILED( hr = DirectSoundCreate8( pSoundGUID, &m_pDS, NULL ) ) )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L85) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L85) **call_expression** `TEXT("<string>")`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L85) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L88) **assignment_expression** `hr = m_pDS->SetCooperativeLevel( hWnd, dwCoopLevel )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L88) **call_expression** `FAILED( hr = m_pDS->SetCooperativeLevel( hWnd, dwCoopLevel ) )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L88) **call_expression** `m_pDS->SetCooperativeLevel( hWnd, dwCoopLevel )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L88) **if_statement** `if( FAILED( hr = m_pDS->SetCooperativeLevel( hWnd, dwCoopLevel ) ) )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L89) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L89) **call_expression** `TEXT("<string>")`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L89) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L92) **assignment_expression** `hr = SetPrimaryBufferFormat( dwPrimaryChannels, dwPrimaryFreq, dwPrimaryBitRate )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L92) **call_expression** `FAILED( hr = SetPrimaryBufferFormat( dwPrimaryChannels, dwPrimaryFreq, dwPrimaryBitRate ) )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L92) **call_expression** `SetPrimaryBufferFormat( dwPrimaryChannels, dwPrimaryFreq, dwPrimaryBitRate )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L92) **if_statement** `if( FAILED( hr = SetPrimaryBufferFormat( dwPrimaryChannels, dwPrimaryFreq, dwPrimaryBitRate ) ) )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L93) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L93) **call_expression** `TEXT("<string>")`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L93) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L95) **return_statement** `return S_OK;`


### CSoundManager::SetPrimaryBufferFormat — [L109–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L109-L145)

`HRESULT CSoundManager::SetPrimaryBufferFormat( DWORD dwPrimaryChannels, DWORD dwPrimaryFreq, DWORD dwPrimaryBitRate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L114) **init_declarator** `pDSBPrimary = NULL`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L116) **binary_expression** `m_pDS == NULL`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L116) **if_statement** `if( m_pDS == NULL )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L117) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L121) **call_expression** `SecureZeroMemory( &dsbd, sizeof(DSBUFFERDESC) )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L121) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L122) **assignment_expression** `dsbd.dwSize = sizeof(DSBUFFERDESC)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L122) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L123) **assignment_expression** `dsbd.dwFlags = DSBCAPS_PRIMARYBUFFER`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L124) **assignment_expression** `dsbd.dwBufferBytes = 0`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L125) **assignment_expression** `dsbd.lpwfxFormat = NULL`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L127) **assignment_expression** `hr = m_pDS->CreateSoundBuffer( &dsbd, &pDSBPrimary, NULL )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L127) **call_expression** `FAILED( hr = m_pDS->CreateSoundBuffer( &dsbd, &pDSBPrimary, NULL ) )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L127) **call_expression** `m_pDS->CreateSoundBuffer( &dsbd, &pDSBPrimary, NULL )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L127) **if_statement** `if( FAILED( hr = m_pDS->CreateSoundBuffer( &dsbd, &pDSBPrimary, NULL ) ) )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L128) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L128) **call_expression** `TEXT("<string>")`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L128) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L131) **call_expression** `SecureZeroMemory( &wfx, sizeof(WAVEFORMATEX) )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L131) **sizeof_expression** `sizeof(WAVEFORMATEX)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L132) **assignment_expression** `wfx.wFormatTag = WAVE_FORMAT_PCM`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L133) **assignment_expression** `wfx.nChannels = (WORD) dwPrimaryChannels`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L133) **cast_expression** `(WORD) dwPrimaryChannels`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L134) **assignment_expression** `wfx.nSamplesPerSec = dwPrimaryFreq`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L135) **assignment_expression** `wfx.wBitsPerSample = (WORD) dwPrimaryBitRate`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L135) **cast_expression** `(WORD) dwPrimaryBitRate`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L136) **assignment_expression** `wfx.nBlockAlign = (WORD) (wfx.wBitsPerSample / 8 * wfx.nChannels)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L136) **binary_expression** `wfx.wBitsPerSample / 8`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L136) **binary_expression** `wfx.wBitsPerSample / 8 * wfx.nChannels`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L136) **call_expression** `(WORD) (wfx.wBitsPerSample / 8 * wfx.nChannels)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L137) **assignment_expression** `wfx.nAvgBytesPerSec = wfx.nSamplesPerSec * wfx.nBlockAlign`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L137) **binary_expression** `wfx.nSamplesPerSec * wfx.nBlockAlign`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L139) **assignment_expression** `hr = pDSBPrimary->SetFormat(&wfx)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L139) **call_expression** `FAILED( hr = pDSBPrimary->SetFormat(&wfx) )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L139) **call_expression** `pDSBPrimary->SetFormat(&wfx)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L139) **if_statement** `if( FAILED( hr = pDSBPrimary->SetFormat(&wfx) ) )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L140) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L140) **call_expression** `TEXT("<string>")`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L140) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L142) **call_expression** `SAFE_RELEASE( pDSBPrimary )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L144) **return_statement** `return S_OK;`


### CSoundManager::Get3DListenerInterface — [L154–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L154-L185)

`HRESULT CSoundManager::Get3DListenerInterface( LPDIRECTSOUND3DLISTENER* ppDSListener )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L158) **init_declarator** `pDSBPrimary = NULL`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L160) **binary_expression** `ppDSListener == NULL`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L160) **if_statement** `if( ppDSListener == NULL )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L161) **return_statement** `return E_INVALIDARG;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L162) **binary_expression** `m_pDS == NULL`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L162) **if_statement** `if( m_pDS == NULL )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L163) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L165) **assignment_expression** `*ppDSListener = NULL`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L168) **call_expression** `SecureZeroMemory( &dsbdesc, sizeof(DSBUFFERDESC) )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L168) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L169) **assignment_expression** `dsbdesc.dwSize = sizeof(DSBUFFERDESC)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L169) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L170) **assignment_expression** `dsbdesc.dwFlags = DSBCAPS_CTRL3D \| DSBCAPS_PRIMARYBUFFER`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L170) **binary_expression** `DSBCAPS_CTRL3D \| DSBCAPS_PRIMARYBUFFER`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L171) **assignment_expression** `hr = m_pDS->CreateSoundBuffer( &dsbdesc, &pDSBPrimary, NULL )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L171) **call_expression** `FAILED( hr = m_pDS->CreateSoundBuffer( &dsbdesc, &pDSBPrimary, NULL ) )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L171) **call_expression** `m_pDS->CreateSoundBuffer( &dsbdesc, &pDSBPrimary, NULL )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L171) **if_statement** `if( FAILED( hr = m_pDS->CreateSoundBuffer( &dsbdesc, &pDSBPrimary, NULL ) ) )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L172) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L172) **call_expression** `TEXT("<string>")`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L172) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L174) **if_statement** `if( FAILED( hr = pDSBPrimary->QueryInterface( IID_IDirectSound3DListener, (VOID**)ppDSListener ) ) )`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L174-L175) **assignment_expression** `hr = pDSBPrimary->QueryInterface( IID_IDirectSound3DListener, (VOID**)ppDSListener )`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L174-L175) **call_expression** `FAILED( hr = pDSBPrimary->QueryInterface( IID_IDirectSound3DListener, (VOID**)ppDSListener ) )`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L174-L175) **call_expression** `pDSBPrimary->QueryInterface( IID_IDirectSound3DListener, (VOID**)ppDSListener )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L175) **cast_expression** `(VOID**)ppDSListener`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L177) **call_expression** `SAFE_RELEASE( pDSBPrimary )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L178) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L178) **call_expression** `TEXT("<string>")`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L178) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L182) **call_expression** `SAFE_RELEASE( pDSBPrimary )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L184) **return_statement** `return S_OK;`


### CSoundManager::Create — [L194–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L194-L289)

`HRESULT CSoundManager::Create( CSound** ppSound, LPTSTR strWaveFileName, DWORD dwCreationFlags, GUID guid3DAlgorithm, DWORD dwNumBuffers )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L201) **init_declarator** `hrRet = S_OK`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L203) **init_declarator** `* apDSBuffer = NULL`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L204) **init_declarator** `dwDSBufferSize = NULL`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L205) **init_declarator** `* pWaveFile = NULL`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L207) **binary_expression** `m_pDS == NULL`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L207) **if_statement** `if( m_pDS == NULL )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L208) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L209) **binary_expression** `dwNumBuffers < 1`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L209) **binary_expression** `ppSound == NULL`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L209) **binary_expression** `strWaveFileName == NULL`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L209) **binary_expression** `strWaveFileName == NULL \|\| ppSound == NULL`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L209) **binary_expression** `strWaveFileName == NULL \|\| ppSound == NULL \|\| dwNumBuffers < 1`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L209) **if_statement** `if( strWaveFileName == NULL \|\| ppSound == NULL \|\| dwNumBuffers < 1 )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L210) **return_statement** `return E_INVALIDARG;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L212) **assignment_expression** `apDSBuffer = new LPDIRECTSOUNDBUFFER[dwNumBuffers]`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L212) **new_expression** `new LPDIRECTSOUNDBUFFER[dwNumBuffers]`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L213) **binary_expression** `apDSBuffer == NULL`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L213) **if_statement** `if( apDSBuffer == NULL )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L215) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L216) **goto_statement** `goto LFail;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L219) **assignment_expression** `pWaveFile = new CWaveFile()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L219) **new_expression** `new CWaveFile()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L220) **binary_expression** `pWaveFile == NULL`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L220) **if_statement** `if( pWaveFile == NULL )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L222) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L223) **goto_statement** `goto LFail;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L226) **call_expression** `pWaveFile->Open( strWaveFileName, NULL, WAVEFILE_READ )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L228) **binary_expression** `pWaveFile->GetSize() == 0`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L228) **call_expression** `pWaveFile->GetSize()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L228) **if_statement** `if( pWaveFile->GetSize() == 0 )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L231) **assignment_expression** `hr = E_FAIL`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L232) **goto_statement** `goto LFail;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L236) **assignment_expression** `dwDSBufferSize = pWaveFile->GetSize()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L236) **call_expression** `pWaveFile->GetSize()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L242) **call_expression** `SecureZeroMemory( &dsbd, sizeof(DSBUFFERDESC) )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L242) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L243) **assignment_expression** `dsbd.dwSize = sizeof(DSBUFFERDESC)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L243) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L244) **assignment_expression** `dsbd.dwFlags = dwCreationFlags`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L245) **assignment_expression** `dsbd.dwBufferBytes = dwDSBufferSize`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L246) **assignment_expression** `dsbd.guid3DAlgorithm = guid3DAlgorithm`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L247) **assignment_expression** `dsbd.lpwfxFormat = pWaveFile->m_pwfx`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L251) **assignment_expression** `hr = m_pDS->CreateSoundBuffer( &dsbd, &apDSBuffer[0], NULL )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L251) **call_expression** `m_pDS->CreateSoundBuffer( &dsbd, &apDSBuffer[0], NULL )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L255) **binary_expression** `hr == DS_NO_VIRTUALIZATION`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L255) **if_statement** `if( hr == DS_NO_VIRTUALIZATION )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L256) **assignment_expression** `hrRet = DS_NO_VIRTUALIZATION`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L258) **call_expression** `FAILED(hr)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L258) **if_statement** `if( FAILED(hr) )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L263) **binary_expression** `hr != DSERR_BUFFERTOOSMALL`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L263) **if_statement** `if( hr != DSERR_BUFFERTOOSMALL )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L264) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L264) **call_expression** `TEXT("<string>")`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L266) **goto_statement** `goto LFail;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L269) **assignment_expression** `i=1`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L269) **binary_expression** `i<dwNumBuffers`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L269) **for_statement** `for( i=1; i<dwNumBuffers; i++ )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L269) **update_expression** `i++`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L271) **assignment_expression** `hr = m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L271) **call_expression** `FAILED( hr = m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] ) )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L271) **call_expression** `m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L271) **if_statement** `if( FAILED( hr = m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] ) ) )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L273) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L273) **call_expression** `TEXT("<string>")`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L274) **goto_statement** `goto LFail;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L279) **assignment_expression** `*ppSound = new CSound( apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L279) **new_expression** `new CSound( apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L281) **call_expression** `SAFE_DELETE_ARRAY( apDSBuffer )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L282) **return_statement** `return hrRet;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L286) **call_expression** `SAFE_DELETE( pWaveFile )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L287) **call_expression** `SAFE_DELETE_ARRAY( apDSBuffer )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L288) **return_statement** `return hr;`


### CSoundManager::CreateFromMemory — [L303–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L303-L379)

`HRESULT CSoundManager::CreateFromMemory( CSound** ppSound, BYTE* pbData, ULONG ulDataSize, LPWAVEFORMATEX pwfx, DWORD dwCreationFlags, GUID guid3DAlgorithm, DWORD dwNumBuffers )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L313) **init_declarator** `* apDSBuffer = NULL`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L314) **init_declarator** `dwDSBufferSize = NULL`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L315) **init_declarator** `* pWaveFile = NULL`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L317) **binary_expression** `m_pDS == NULL`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L317) **if_statement** `if( m_pDS == NULL )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L318) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L319) **binary_expression** `dwNumBuffers < 1`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L319) **binary_expression** `pbData == NULL`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L319) **binary_expression** `pbData == NULL \|\| ppSound == NULL`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L319) **binary_expression** `pbData == NULL \|\| ppSound == NULL \|\| dwNumBuffers < 1`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L319) **binary_expression** `ppSound == NULL`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L319) **if_statement** `if( pbData == NULL \|\| ppSound == NULL \|\| dwNumBuffers < 1 )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L320) **return_statement** `return E_INVALIDARG;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L322) **assignment_expression** `apDSBuffer = new LPDIRECTSOUNDBUFFER[dwNumBuffers]`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L322) **new_expression** `new LPDIRECTSOUNDBUFFER[dwNumBuffers]`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L323) **binary_expression** `apDSBuffer == NULL`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L323) **if_statement** `if( apDSBuffer == NULL )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L325) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L326) **goto_statement** `goto LFail;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L329) **assignment_expression** `pWaveFile = new CWaveFile()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L329) **new_expression** `new CWaveFile()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L330) **binary_expression** `pWaveFile == NULL`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L330) **if_statement** `if( pWaveFile == NULL )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L332) **assignment_expression** `hr = E_OUTOFMEMORY`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L333) **goto_statement** `goto LFail;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L336) **call_expression** `pWaveFile->OpenFromMemory( pbData,ulDataSize, pwfx, WAVEFILE_READ )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L340) **assignment_expression** `dwDSBufferSize = ulDataSize`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L346) **call_expression** `SecureZeroMemory( &dsbd, sizeof(DSBUFFERDESC) )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L346) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L347) **assignment_expression** `dsbd.dwSize = sizeof(DSBUFFERDESC)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L347) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L348) **assignment_expression** `dsbd.dwFlags = dwCreationFlags`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L349) **assignment_expression** `dsbd.dwBufferBytes = dwDSBufferSize`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L350) **assignment_expression** `dsbd.guid3DAlgorithm = guid3DAlgorithm`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L351) **assignment_expression** `dsbd.lpwfxFormat = pwfx`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L353) **assignment_expression** `hr = m_pDS->CreateSoundBuffer( &dsbd, &apDSBuffer[0], NULL )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L353) **call_expression** `FAILED( hr = m_pDS->CreateSoundBuffer( &dsbd, &apDSBuffer[0], NULL ) )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L353) **call_expression** `m_pDS->CreateSoundBuffer( &dsbd, &apDSBuffer[0], NULL )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L353) **if_statement** `if( FAILED( hr = m_pDS->CreateSoundBuffer( &dsbd, &apDSBuffer[0], NULL ) ) )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L355) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L355) **call_expression** `TEXT("<string>")`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L356) **goto_statement** `goto LFail;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L359) **assignment_expression** `i=1`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L359) **binary_expression** `i<dwNumBuffers`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L359) **for_statement** `for( i=1; i<dwNumBuffers; i++ )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L359) **update_expression** `i++`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L361) **assignment_expression** `hr = m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L361) **call_expression** `FAILED( hr = m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] ) )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L361) **call_expression** `m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L361) **if_statement** `if( FAILED( hr = m_pDS->DuplicateSoundBuffer( apDSBuffer[0], &apDSBuffer[i] ) ) )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L363) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L363) **call_expression** `TEXT("<string>")`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L364) **goto_statement** `goto LFail;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L369) **assignment_expression** `*ppSound = new CSound( apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L369) **new_expression** `new CSound( apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L371) **call_expression** `SAFE_DELETE_ARRAY( apDSBuffer )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L372) **return_statement** `return S_OK;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L377) **call_expression** `SAFE_DELETE_ARRAY( apDSBuffer )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L378) **return_statement** `return hr;`


### CSoundManager::CreateStreaming — [L389–475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L389-L475)

`HRESULT CSoundManager::CreateStreaming( CStreamingSound** ppStreamingSound, LPTSTR strWaveFileName, DWORD dwCreationFlags, GUID guid3DAlgorithm, DWORD dwNotifyCount, DWORD dwNotifySize, HANDLE hNotifyEvent )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L399) **binary_expression** `m_pDS == NULL`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L399) **if_statement** `if( m_pDS == NULL )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L400) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L401) **binary_expression** `hNotifyEvent == NULL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L401) **binary_expression** `ppStreamingSound == NULL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L401) **binary_expression** `strWaveFileName == NULL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L401) **binary_expression** `strWaveFileName == NULL \|\| ppStreamingSound == NULL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L401) **binary_expression** `strWaveFileName == NULL \|\| ppStreamingSound == NULL \|\| hNotifyEvent == NULL`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L401) **if_statement** `if( strWaveFileName == NULL \|\| ppStreamingSound == NULL \|\| hNotifyEvent == NULL )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L402) **return_statement** `return E_INVALIDARG;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L404) **init_declarator** `pDSBuffer = NULL`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L405) **init_declarator** `dwDSBufferSize = NULL`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L406) **init_declarator** `* pWaveFile = NULL`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L407) **init_declarator** `* aPosNotify = NULL`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L408) **init_declarator** `pDSNotify = NULL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L410) **assignment_expression** `pWaveFile = new CWaveFile()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L410) **new_expression** `new CWaveFile()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L411) **call_expression** `pWaveFile->Open( strWaveFileName, NULL, WAVEFILE_READ )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L414) **assignment_expression** `dwDSBufferSize = dwNotifySize * dwNotifyCount`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L414) **binary_expression** `dwNotifySize * dwNotifyCount`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L420) **call_expression** `SecureZeroMemory( &dsbd, sizeof(DSBUFFERDESC) )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L420) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L421) **assignment_expression** `dsbd.dwSize = sizeof(DSBUFFERDESC)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L421) **sizeof_expression** `sizeof(DSBUFFERDESC)`
- [L422–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L422-L423) **binary_expression** `dwCreationFlags \| DSBCAPS_CTRLPOSITIONNOTIFY`
- [L422–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L422-L424) **assignment_expression** `dsbd.dwFlags = dwCreationFlags \| DSBCAPS_CTRLPOSITIONNOTIFY \| DSBCAPS_GETCURRENTPOSITION2`
- [L422–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L422-L424) **binary_expression** `dwCreationFlags \| DSBCAPS_CTRLPOSITIONNOTIFY \| DSBCAPS_GETCURRENTPOSITION2`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L425) **assignment_expression** `dsbd.dwBufferBytes = dwDSBufferSize`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L426) **assignment_expression** `dsbd.guid3DAlgorithm = guid3DAlgorithm`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L427) **assignment_expression** `dsbd.lpwfxFormat = pWaveFile->m_pwfx`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L429) **assignment_expression** `hr = m_pDS->CreateSoundBuffer( &dsbd, &pDSBuffer, NULL )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L429) **call_expression** `FAILED( hr = m_pDS->CreateSoundBuffer( &dsbd, &pDSBuffer, NULL ) )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L429) **call_expression** `m_pDS->CreateSoundBuffer( &dsbd, &pDSBuffer, NULL )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L429) **if_statement** `if( FAILED( hr = m_pDS->CreateSoundBuffer( &dsbd, &pDSBuffer, NULL ) ) )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L433) **binary_expression** `hr == DSERR_BADFORMAT`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L433) **binary_expression** `hr == DSERR_BADFORMAT \|\| hr == E_INVALIDARG`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L433) **binary_expression** `hr == E_INVALIDARG`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L433) **if_statement** `if( hr == DSERR_BADFORMAT \|\| hr == E_INVALIDARG )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L434) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L434) **call_expression** `TEXT("<string>")`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L434) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L436) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L436) **call_expression** `TEXT("<string>")`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L436) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L441) **if_statement** `if( FAILED( hr = pDSBuffer->QueryInterface( IID_IDirectSoundNotify, (VOID**)&pDSNotify ) ) )`
- [L441–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L441-L442) **assignment_expression** `hr = pDSBuffer->QueryInterface( IID_IDirectSoundNotify, (VOID**)&pDSNotify )`
- [L441–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L441-L442) **call_expression** `FAILED( hr = pDSBuffer->QueryInterface( IID_IDirectSoundNotify, (VOID**)&pDSNotify ) )`
- [L441–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L441-L442) **call_expression** `pDSBuffer->QueryInterface( IID_IDirectSoundNotify, (VOID**)&pDSNotify )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L442) **cast_expression** `(VOID**)&pDSNotify`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L444) **call_expression** `SAFE_DELETE( aPosNotify )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L445) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L445) **call_expression** `TEXT("<string>")`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L445) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L448) **assignment_expression** `aPosNotify = new DSBPOSITIONNOTIFY[ dwNotifyCount ]`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L448) **new_expression** `new DSBPOSITIONNOTIFY[ dwNotifyCount ]`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L449) **binary_expression** `aPosNotify == NULL`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L449) **if_statement** `if( aPosNotify == NULL )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L450) **return_statement** `return E_OUTOFMEMORY;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L452) **binary_expression** `i < dwNotifyCount`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L452) **for_statement** `for( DWORD i = 0; i < dwNotifyCount; i++ )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L452) **init_declarator** `i = 0`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L452) **update_expression** `i++`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L454) **assignment_expression** `aPosNotify[i].dwOffset = (dwNotifySize * i) + dwNotifySize - 1`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L454) **binary_expression** `(dwNotifySize * i) + dwNotifySize`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L454) **binary_expression** `(dwNotifySize * i) + dwNotifySize - 1`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L454) **binary_expression** `dwNotifySize * i`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L455) **assignment_expression** `aPosNotify[i].hEventNotify = hNotifyEvent`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L460) **if_statement** `if( FAILED( hr = pDSNotify->SetNotificationPositions( dwNotifyCount, aPosNotify ) ) )`
- [L460–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L460-L461) **assignment_expression** `hr = pDSNotify->SetNotificationPositions( dwNotifyCount, aPosNotify )`
- [L460–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L460-L461) **call_expression** `FAILED( hr = pDSNotify->SetNotificationPositions( dwNotifyCount, aPosNotify ) )`
- [L460–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L460-L461) **call_expression** `pDSNotify->SetNotificationPositions( dwNotifyCount, aPosNotify )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L463) **call_expression** `SAFE_RELEASE( pDSNotify )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L464) **call_expression** `SAFE_DELETE( aPosNotify )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L465) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L465) **call_expression** `TEXT("<string>")`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L465) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L468) **call_expression** `SAFE_RELEASE( pDSNotify )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L469) **call_expression** `SAFE_DELETE( aPosNotify )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L472) **assignment_expression** `*ppStreamingSound = new CStreamingSound( pDSBuffer, dwDSBufferSize, pWaveFile, dwNotifySize )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L472) **new_expression** `new CStreamingSound( pDSBuffer, dwDSBufferSize, pWaveFile, dwNotifySize )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L474) **return_statement** `return S_OK;`


### CSound::CSound — [L484–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L484-L506)

`CSound::CSound( LPDIRECTSOUNDBUFFER* apDSBuffer, DWORD dwDSBufferSize, DWORD dwNumBuffers, CWaveFile* pWaveFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L489) **assignment_expression** `m_apDSBuffer = new LPDIRECTSOUNDBUFFER[dwNumBuffers]`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L489) **new_expression** `new LPDIRECTSOUNDBUFFER[dwNumBuffers]`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L490) **assignment_expression** `m_pbUseSound = new BOOL[dwNumBuffers]`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L490) **new_expression** `new BOOL[dwNumBuffers]`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L491) **assignment_expression** `i=0`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L491) **binary_expression** `i<dwNumBuffers`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L491) **for_statement** `for( i=0; i<dwNumBuffers; i++ )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L491) **update_expression** `i++`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L493) **assignment_expression** `m_apDSBuffer[i] = apDSBuffer[i]`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L494) **assignment_expression** `m_pbUseSound[i] = FALSE`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L497) **assignment_expression** `m_dwDSBufferSize = dwDSBufferSize`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L498) **assignment_expression** `m_dwNumBuffers = dwNumBuffers`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L499) **assignment_expression** `m_pWaveFile = pWaveFile`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L501) **call_expression** `FillBufferWithSound( m_apDSBuffer[0], FALSE )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L504) **assignment_expression** `i=0`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L504) **binary_expression** `i<dwNumBuffers`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L504) **for_statement** `for( i=0; i<dwNumBuffers; i++ )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L504) **update_expression** `i++`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L505) **call_expression** `m_apDSBuffer[i]->SetCurrentPosition(0)`


### CSound::~CSound — [L515–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L515-L525)

`CSound::~CSound()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L517) **binary_expression** `i<m_dwNumBuffers`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L517) **for_statement** `for( DWORD i=0; i<m_dwNumBuffers; i++ )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L517) **init_declarator** `i=0`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L517) **update_expression** `i++`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L519) **call_expression** `SAFE_RELEASE( m_apDSBuffer[i] )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L522) **call_expression** `SAFE_DELETE_ARRAY( m_apDSBuffer )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L523) **call_expression** `SAFE_DELETE_ARRAY( m_pbUseSound )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L524) **call_expression** `SAFE_DELETE( m_pWaveFile )`


### CSound::FillBufferWithSound — [L534–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L534-L607)

`HRESULT CSound::FillBufferWithSound( LPDIRECTSOUNDBUFFER pDSB, BOOL bRepeatWavIfBufferLarger )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L537) **init_declarator** `* pDSLockedBuffer = NULL`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L538) **init_declarator** `dwDSLockedBufferSize = 0`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L539) **init_declarator** `dwWavDataRead = 0`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L541) **binary_expression** `pDSB == NULL`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L541) **if_statement** `if( pDSB == NULL )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L542) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L546) **assignment_expression** `hr = RestoreBuffer( pDSB, NULL )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L546) **call_expression** `FAILED( hr = RestoreBuffer( pDSB, NULL ) )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L546) **call_expression** `RestoreBuffer( pDSB, NULL )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L546) **if_statement** `if( FAILED( hr = RestoreBuffer( pDSB, NULL ) ) )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L547) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L547) **call_expression** `TEXT("<string>")`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L547) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L550) **if_statement** `if( FAILED( hr = pDSB->Lock( 0, m_dwDSBufferSize, &pDSLockedBuffer, &dwDSLockedBufferSize, NULL, NULL, 0L ) ) )`
- [L550–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L550-L552) **assignment_expression** `hr = pDSB->Lock( 0, m_dwDSBufferSize, &pDSLockedBuffer, &dwDSLockedBufferSize, NULL, NULL, 0L )`
- [L550–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L550-L552) **call_expression** `FAILED( hr = pDSB->Lock( 0, m_dwDSBufferSize, &pDSLockedBuffer, &dwDSLockedBufferSize, NULL, NULL, 0L ) )`
- [L550–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L550-L552) **call_expression** `pDSB->Lock( 0, m_dwDSBufferSize, &pDSLockedBuffer, &dwDSLockedBufferSize, NULL, NULL, 0L )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L553) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L553) **call_expression** `TEXT("<string>")`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L553) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L556) **call_expression** `m_pWaveFile->ResetFile()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L558) **cast_expression** `(BYTE*) pDSLockedBuffer`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L558) **if_statement** `if( FAILED( hr = m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwWavDataRead ) ) )`
- [L558–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L558-L560) **assignment_expression** `hr = m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwWavDataRead )`
- [L558–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L558-L560) **call_expression** `FAILED( hr = m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwWavDataRead ) )`
- [L558–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L558-L560) **call_expression** `m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwWavDataRead )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L561) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L561) **call_expression** `TEXT("<string>")`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L561) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L563) **binary_expression** `dwWavDataRead == 0`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L563) **if_statement** `if( dwWavDataRead == 0 )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L566) **cast_expression** `(BYTE*) pDSLockedBuffer`
- [L566–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L566-L568) **call_expression** `FillMemory( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, (BYTE)(m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 ) )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L568) **binary_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L568) **call_expression** `(BYTE)(m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L568) **conditional_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L570) **binary_expression** `dwWavDataRead < dwDSLockedBufferSize`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L570) **if_statement** `if( dwWavDataRead < dwDSLockedBufferSize )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L574) **if_statement** `if( bRepeatWavIfBufferLarger )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L577) **init_declarator** `dwReadSoFar = dwWavDataRead`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L578) **binary_expression** `dwReadSoFar < dwDSLockedBufferSize`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L578) **while_statement** `while( dwReadSoFar < dwDSLockedBufferSize )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L582) **assignment_expression** `hr = m_pWaveFile->ResetFile()`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L582) **call_expression** `FAILED( hr = m_pWaveFile->ResetFile() )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L582) **call_expression** `m_pWaveFile->ResetFile()`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L582) **if_statement** `if( FAILED( hr = m_pWaveFile->ResetFile() ) )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L583) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L583) **call_expression** `TEXT("<string>")`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L583) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L585) **binary_expression** `(BYTE*)pDSLockedBuffer + dwReadSoFar`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L585) **cast_expression** `(BYTE*)pDSLockedBuffer`
- [L585–587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L585-L587) **assignment_expression** `hr = m_pWaveFile->Read( (BYTE*)pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, &dwWavDataRead )`
- [L585–587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L585-L587) **call_expression** `m_pWaveFile->Read( (BYTE*)pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, &dwWavDataRead )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L586) **binary_expression** `dwDSLockedBufferSize - dwReadSoFar`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L588) **call_expression** `FAILED(hr)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L588) **if_statement** `if( FAILED(hr) )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L589) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L589) **call_expression** `TEXT("<string>")`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L589) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L591) **assignment_expression** `dwReadSoFar += dwWavDataRead`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L597) **binary_expression** `(BYTE*) pDSLockedBuffer + dwWavDataRead`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L597) **cast_expression** `(BYTE*) pDSLockedBuffer`
- [L597–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L597-L599) **call_expression** `FillMemory( (BYTE*) pDSLockedBuffer + dwWavDataRead, dwDSLockedBufferSize - dwWavDataRead, (BYTE)(m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 ) )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L598) **binary_expression** `dwDSLockedBufferSize - dwWavDataRead`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L599) **binary_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L599) **call_expression** `(BYTE)(m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L599) **conditional_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L604) **call_expression** `pDSB->Unlock( pDSLockedBuffer, dwDSLockedBufferSize, NULL, 0 )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L606) **return_statement** `return S_OK;`


### CSound::RestoreBuffer — [L617–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L617-L652)

`HRESULT CSound::RestoreBuffer( LPDIRECTSOUNDBUFFER pDSB, BOOL* pbWasRestored )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L621) **binary_expression** `pDSB == NULL`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L621) **if_statement** `if( pDSB == NULL )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L622) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L623) **if_statement** `if( pbWasRestored )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L624) **assignment_expression** `*pbWasRestored = FALSE`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L627) **assignment_expression** `hr = pDSB->GetStatus( &dwStatus )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L627) **call_expression** `FAILED( hr = pDSB->GetStatus( &dwStatus ) )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L627) **call_expression** `pDSB->GetStatus( &dwStatus )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L627) **if_statement** `if( FAILED( hr = pDSB->GetStatus( &dwStatus ) ) )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L628) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L628) **call_expression** `TEXT("<string>")`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L628) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L630) **binary_expression** `dwStatus & DSBSTATUS_BUFFERLOST`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L630) **if_statement** `if( dwStatus & DSBSTATUS_BUFFERLOST )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L635) **do_statement** `do`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L637) **assignment_expression** `hr = pDSB->Restore()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L637) **call_expression** `pDSB->Restore()`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L638) **binary_expression** `hr == DSERR_BUFFERLOST`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L638) **if_statement** `if( hr == DSERR_BUFFERLOST )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L639) **call_expression** `Sleep( 10 )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L641) **binary_expression** `hr != DS_OK`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L643) **binary_expression** `pbWasRestored != NULL`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L643) **if_statement** `if( pbWasRestored != NULL )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L644) **assignment_expression** `*pbWasRestored = TRUE`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L646) **return_statement** `return S_OK;`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L650) **return_statement** `return S_FALSE;`


### CSound::GetFreeBuffer — [L659–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L659-L680)

`LPDIRECTSOUNDBUFFER CSound::GetFreeBuffer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L662) **binary_expression** `m_apDSBuffer == NULL`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L662) **if_statement** `if( m_apDSBuffer == NULL )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L663) **return_statement** `return FALSE;`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L665) **assignment_expression** `i=0`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L665) **binary_expression** `i<m_dwNumBuffers`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L665) **for_statement** `for( i=0; i<m_dwNumBuffers; i++ )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L665) **update_expression** `i++`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L667) **if_statement** `if( m_apDSBuffer[i] )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L669) **init_declarator** `dwStatus = 0`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L670) **call_expression** `m_apDSBuffer[i]->GetStatus( &dwStatus )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L671) **binary_expression** `( dwStatus & DSBSTATUS_PLAYING ) == 0`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L671) **binary_expression** `dwStatus & DSBSTATUS_PLAYING`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L671) **if_statement** `if ( ( dwStatus & DSBSTATUS_PLAYING ) == 0 )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L672) **break_statement** `break;`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L676) **binary_expression** `i != m_dwNumBuffers`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L676) **if_statement** `if( i != m_dwNumBuffers )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L677) **return_statement** `return m_apDSBuffer[ i ];`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L679) **return_statement** `return NULL;`


### CSound::GetFreeBuffer — [L684–709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L684-L709)

`LPDIRECTSOUNDBUFFER CSound::GetFreeBuffer( DWORD &BufferID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L687) **binary_expression** `m_apDSBuffer == NULL`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L687) **if_statement** `if( m_apDSBuffer == NULL )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L688) **return_statement** `return FALSE;`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L690) **assignment_expression** `i=0`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L690) **binary_expression** `i<m_dwNumBuffers`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L690) **for_statement** `for( i=0; i<m_dwNumBuffers; i++ )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L690) **update_expression** `i++`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L692) **if_statement** `if( m_apDSBuffer[i] )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L694) **if_statement** `if ( !m_pbUseSound[i] )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L694) **unary_expression** `!m_pbUseSound[i]`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L696) **break_statement** `break;`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L701) **binary_expression** `i != m_dwNumBuffers`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L701) **if_statement** `if( i != m_dwNumBuffers )`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L703) **assignment_expression** `BufferID = i`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L703) **return_statement** `return m_apDSBuffer[ BufferID = i ];`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L707) **return_statement** `return NULL;`


### CSound::GetBuffer — [L715–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L715-L723)

`LPDIRECTSOUNDBUFFER CSound::GetBuffer( DWORD dwIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L717) **binary_expression** `m_apDSBuffer == NULL`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L717) **if_statement** `if( m_apDSBuffer == NULL )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L718) **return_statement** `return NULL;`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L719) **binary_expression** `dwIndex >= m_dwNumBuffers`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L719) **if_statement** `if( dwIndex >= m_dwNumBuffers )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L720) **return_statement** `return NULL;`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L722) **return_statement** `return m_apDSBuffer[dwIndex];`


### CSound::Get3DBufferInterface — [L732–743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L732-L743)

`HRESULT CSound::Get3DBufferInterface( DWORD dwIndex, LPDIRECTSOUND3DBUFFER* ppDS3DBuffer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L734) **binary_expression** `m_apDSBuffer == NULL`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L734) **if_statement** `if( m_apDSBuffer == NULL )`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L735) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L736) **binary_expression** `dwIndex >= m_dwNumBuffers`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L736) **if_statement** `if( dwIndex >= m_dwNumBuffers )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L737) **return_statement** `return E_INVALIDARG;`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L739) **assignment_expression** `*ppDS3DBuffer = NULL`
- [L741–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L741-L742) **call_expression** `m_apDSBuffer[dwIndex]->QueryInterface( IID_IDirectSound3DBuffer, (VOID**)ppDS3DBuffer )`
- [L741–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L741-L742) **return_statement** `return m_apDSBuffer[dwIndex]->QueryInterface( IID_IDirectSound3DBuffer, (VOID**)ppDS3DBuffer );`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L742) **cast_expression** `(VOID**)ppDS3DBuffer`


### CSound::PlayBuffer — [L751–785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L751-L785)

`HRESULT CSound::PlayBuffer( DWORD &BufferID, DWORD dwPriority, DWORD dwFlags )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L756) **binary_expression** `m_apDSBuffer == NULL`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L756) **if_statement** `if( m_apDSBuffer == NULL )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L757) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L759) **call_expression** `GetFreeBuffer ( BufferID )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L759) **init_declarator** `pDSB = GetFreeBuffer ( BufferID )`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L761) **binary_expression** `pDSB == NULL`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L761) **if_statement** `if( pDSB == NULL )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L762) **return_statement** `return E_FAIL;`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L766) **assignment_expression** `hr = RestoreBuffer( pDSB, &bRestored )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L766) **call_expression** `FAILED( hr = RestoreBuffer( pDSB, &bRestored ) )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L766) **call_expression** `RestoreBuffer( pDSB, &bRestored )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L766) **if_statement** `if( FAILED( hr = RestoreBuffer( pDSB, &bRestored ) ) )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L767) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L767) **call_expression** `TEXT("<string>")`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L767) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L769) **if_statement** `if( bRestored )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L772) **assignment_expression** `hr = FillBufferWithSound( pDSB, FALSE )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L772) **call_expression** `FAILED( hr = FillBufferWithSound( pDSB, FALSE ) )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L772) **call_expression** `FillBufferWithSound( pDSB, FALSE )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L772) **if_statement** `if( FAILED( hr = FillBufferWithSound( pDSB, FALSE ) ) )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L773) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L773) **call_expression** `TEXT("<string>")`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L773) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L776) **call_expression** `Reset()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L779) **assignment_expression** `hr = pDSB->Play( 0, dwPriority, dwFlags )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L779) **call_expression** `pDSB->Play( 0, dwPriority, dwFlags )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L780) **call_expression** `FAILED ( hr )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L780) **if_statement** `if ( FAILED ( hr ) )`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L780) **return_statement** `return hr;`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L782) **assignment_expression** `m_pbUseSound[BufferID] = TRUE`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L784) **return_statement** `return hr ;`


### CSound::Play — [L793–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L793-L822)

`HRESULT CSound::Play( DWORD dwPriority, DWORD dwFlags )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L798) **binary_expression** `m_apDSBuffer == NULL`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L798) **if_statement** `if( m_apDSBuffer == NULL )`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L799) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L801) **call_expression** `GetFreeBuffer()`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L801) **init_declarator** `pDSB = GetFreeBuffer()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L803) **binary_expression** `pDSB == NULL`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L803) **if_statement** `if( pDSB == NULL )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L804) **return_statement** `return E_FAIL;`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L808) **assignment_expression** `hr = RestoreBuffer( pDSB, &bRestored )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L808) **call_expression** `FAILED( hr = RestoreBuffer( pDSB, &bRestored ) )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L808) **call_expression** `RestoreBuffer( pDSB, &bRestored )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L808) **if_statement** `if( FAILED( hr = RestoreBuffer( pDSB, &bRestored ) ) )`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L809) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L809) **call_expression** `TEXT("<string>")`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L809) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L811) **if_statement** `if( bRestored )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L814) **assignment_expression** `hr = FillBufferWithSound( pDSB, FALSE )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L814) **call_expression** `FAILED( hr = FillBufferWithSound( pDSB, FALSE ) )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L814) **call_expression** `FillBufferWithSound( pDSB, FALSE )`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L814) **if_statement** `if( FAILED( hr = FillBufferWithSound( pDSB, FALSE ) ) )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L815) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L815) **call_expression** `TEXT("<string>")`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L815) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L818) **call_expression** `Reset()`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L821) **call_expression** `pDSB->Play( 0, dwPriority, dwFlags )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L821) **return_statement** `return pDSB->Play( 0, dwPriority, dwFlags );`


### CSound::Stop — [L830–841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L830-L841)

`HRESULT CSound::Stop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L832) **binary_expression** `m_apDSBuffer == NULL`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L832) **if_statement** `if( m_apDSBuffer == NULL )`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L833) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L835) **init_declarator** `hr = 0`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L837) **binary_expression** `i<m_dwNumBuffers`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L837) **for_statement** `for( DWORD i=0; i<m_dwNumBuffers; i++ )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L837) **init_declarator** `i=0`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L837) **update_expression** `i++`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L838) **assignment_expression** `hr \|= m_apDSBuffer[i]->Stop()`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L838) **call_expression** `m_apDSBuffer[i]->Stop()`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L840) **return_statement** `return hr;`


### CSound::StopBuffer — [L843–864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L843-L864)

`HRESULT CSound::StopBuffer ( DWORD BufferID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L845) **init_declarator** `hr = S_OK`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L847) **binary_expression** `m_apDSBuffer == NULL`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L847) **if_statement** `if( m_apDSBuffer == NULL )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L848) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L849) **binary_expression** `BufferID >= m_dwNumBuffers`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L849) **if_statement** `if( BufferID >= m_dwNumBuffers )`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L850) **return_statement** `return E_FAIL;`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L852) **if_statement** `if ( m_apDSBuffer )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L854) **assignment_expression** `hr = m_apDSBuffer[BufferID]->Stop()`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L854) **call_expression** `m_apDSBuffer[BufferID]->Stop()`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L855) **call_expression** `FAILED ( hr )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L855) **if_statement** `if ( FAILED ( hr ) )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L855) **return_statement** `return hr;`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L858) **if_statement** `if ( m_pbUseSound )`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L860) **assignment_expression** `m_pbUseSound[BufferID] = FALSE`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L863) **return_statement** `return hr;`


### CSound::Reset — [L874–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L874-L885)

`HRESULT CSound::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L876) **binary_expression** `m_apDSBuffer == NULL`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L876) **if_statement** `if( m_apDSBuffer == NULL )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L877) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L879) **init_declarator** `hr = 0`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L881) **binary_expression** `i<m_dwNumBuffers`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L881) **for_statement** `for( DWORD i=0; i<m_dwNumBuffers; i++ )`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L881) **init_declarator** `i=0`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L881) **update_expression** `i++`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L882) **assignment_expression** `hr \|= m_apDSBuffer[i]->SetCurrentPosition( 0 )`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L882) **call_expression** `m_apDSBuffer[i]->SetCurrentPosition( 0 )`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L884) **return_statement** `return hr;`


### CSound::ResetBuffer — [L890–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L890-L898)

`HRESULT CSound::ResetBuffer ( DWORD BufferID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L892) **binary_expression** `m_apDSBuffer == NULL`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L892) **if_statement** `if( m_apDSBuffer == NULL )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L893) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L894) **binary_expression** `BufferID >= m_dwNumBuffers`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L894) **if_statement** `if( BufferID >= m_dwNumBuffers )`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L895) **return_statement** `return E_FAIL;`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L897) **call_expression** `m_apDSBuffer[BufferID]->SetCurrentPosition(0)`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L897) **return_statement** `return m_apDSBuffer[BufferID]->SetCurrentPosition(0);`


### CSound::IsSoundPlaying — [L907–925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L907-L925)

`BOOL CSound::IsSoundPlaying()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L909) **init_declarator** `bIsPlaying = FALSE`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L911) **binary_expression** `m_apDSBuffer == NULL`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L911) **if_statement** `if( m_apDSBuffer == NULL )`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L912) **return_statement** `return FALSE;`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L914) **binary_expression** `i<m_dwNumBuffers`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L914) **for_statement** `for( DWORD i=0; i<m_dwNumBuffers; i++ )`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L914) **init_declarator** `i=0`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L914) **update_expression** `i++`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L916) **if_statement** `if( m_apDSBuffer[i] )`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L918) **init_declarator** `dwStatus = 0`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L919) **call_expression** `m_apDSBuffer[i]->GetStatus( &dwStatus )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L920) **assignment_expression** `bIsPlaying \|= ( ( dwStatus & DSBSTATUS_PLAYING ) != 0 )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L920) **binary_expression** `( dwStatus & DSBSTATUS_PLAYING ) != 0`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L920) **binary_expression** `dwStatus & DSBSTATUS_PLAYING`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L924) **return_statement** `return bIsPlaying;`


### CSound::IsSoundPlayingBuffer — [L930–947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L930-L947)

`BOOL CSound::IsSoundPlayingBuffer ( DWORD BufferID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L932) **init_declarator** `bIsPlaying = FALSE`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L934) **binary_expression** `m_apDSBuffer == NULL`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L934) **if_statement** `if( m_apDSBuffer == NULL )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L935) **return_statement** `return FALSE;`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L936) **binary_expression** `BufferID >= m_dwNumBuffers`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L936) **if_statement** `if( BufferID >= m_dwNumBuffers )`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L937) **return_statement** `return FALSE;`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L939) **if_statement** `if( m_apDSBuffer[BufferID] )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L941) **init_declarator** `dwStatus = 0`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L942) **call_expression** `m_apDSBuffer[BufferID]->GetStatus( &dwStatus )`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L943) **assignment_expression** `bIsPlaying = ( ( dwStatus & DSBSTATUS_PLAYING ) != 0 )`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L943) **binary_expression** `( dwStatus & DSBSTATUS_PLAYING ) != 0`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L943) **binary_expression** `dwStatus & DSBSTATUS_PLAYING`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L946) **return_statement** `return bIsPlaying;`


### CStreamingSound::CStreamingSound — [L959–968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L959-L968)

`CStreamingSound::CStreamingSound( LPDIRECTSOUNDBUFFER pDSBuffer, DWORD dwDSBufferSize, CWaveFile* pWaveFile, DWORD dwNotifySize ) : CSound( &pDSBuffer, dwDSBufferSize, 1, pWaveFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L963) **assignment_expression** `m_dwLastPlayPos = 0`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L964) **assignment_expression** `m_dwPlayProgress = 0`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L965) **assignment_expression** `m_dwNotifySize = dwNotifySize`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L966) **assignment_expression** `m_dwNextWriteOffset = 0`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L967) **assignment_expression** `m_bFillNextNotificationWithSilence = FALSE`


### CStreamingSound::~CStreamingSound — [L977–979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L977-L979)

`CStreamingSound::~CStreamingSound()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CStreamingSound::HandleWaveStreamNotification — [L988–1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L988-L1111)

`HRESULT CStreamingSound::HandleWaveStreamNotification( BOOL bLoopedPlay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L994) **init_declarator** `* pDSLockedBuffer = NULL`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L995) **init_declarator** `* pDSLockedBuffer2 = NULL`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L999) **binary_expression** `m_apDSBuffer == NULL`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L999) **binary_expression** `m_apDSBuffer == NULL \|\| m_pWaveFile == NULL`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L999) **binary_expression** `m_pWaveFile == NULL`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L999) **if_statement** `if( m_apDSBuffer == NULL \|\| m_pWaveFile == NULL )`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1000) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1004) **assignment_expression** `hr = RestoreBuffer( m_apDSBuffer[0], &bRestored )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1004) **call_expression** `FAILED( hr = RestoreBuffer( m_apDSBuffer[0], &bRestored ) )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1004) **call_expression** `RestoreBuffer( m_apDSBuffer[0], &bRestored )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1004) **if_statement** `if( FAILED( hr = RestoreBuffer( m_apDSBuffer[0], &bRestored ) ) )`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1005) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1005) **call_expression** `TEXT("<string>")`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1005) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1007) **if_statement** `if( bRestored )`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1010) **assignment_expression** `hr = FillBufferWithSound( m_apDSBuffer[0], FALSE )`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1010) **call_expression** `FAILED( hr = FillBufferWithSound( m_apDSBuffer[0], FALSE ) )`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1010) **call_expression** `FillBufferWithSound( m_apDSBuffer[0], FALSE )`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1010) **if_statement** `if( FAILED( hr = FillBufferWithSound( m_apDSBuffer[0], FALSE ) ) )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1011) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1011) **call_expression** `TEXT("<string>")`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1011) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1012) **return_statement** `return S_OK;`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1016) **if_statement** `if( FAILED( hr = m_apDSBuffer[0]->Lock( m_dwNextWriteOffset, m_dwNotifySize, &pDSLockedBuffer, &dwDSLockedBufferSize, &pDSLockedBuffer2, &dwDSLockedBufferSize2, 0L ) ) )`
- [L1016–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1016-L1018) **assignment_expression** `hr = m_apDSBuffer[0]->Lock( m_dwNextWriteOffset, m_dwNotifySize, &pDSLockedBuffer, &dwDSLockedBufferSize, &pDSLockedBuffer2, &dwDSLockedBufferSize2, 0L )`
- [L1016–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1016-L1018) **call_expression** `FAILED( hr = m_apDSBuffer[0]->Lock( m_dwNextWriteOffset, m_dwNotifySize, &pDSLockedBuffer, &dwDSLockedBufferSize, &pDSLockedBuffer2, &dwDSLockedBufferSize2, 0L ) )`
- [L1016–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1016-L1018) **call_expression** `m_apDSBuffer[0]->Lock( m_dwNextWriteOffset, m_dwNotifySize, &pDSLockedBuffer, &dwDSLockedBufferSize, &pDSLockedBuffer2, &dwDSLockedBufferSize2, 0L )`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1019) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1019) **call_expression** `TEXT("<string>")`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1019) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1023) **binary_expression** `pDSLockedBuffer2 != NULL`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1023) **if_statement** `if( pDSLockedBuffer2 != NULL )`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1024) **return_statement** `return E_UNEXPECTED;`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1026) **if_statement** `if( !m_bFillNextNotificationWithSilence )`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1026) **unary_expression** `!m_bFillNextNotificationWithSilence`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1029) **cast_expression** `(BYTE*) pDSLockedBuffer`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1029) **if_statement** `if( FAILED( hr = m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwBytesWrittenToBuffer ) ) )`
- [L1029–1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1029-L1031) **assignment_expression** `hr = m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwBytesWrittenToBuffer )`
- [L1029–1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1029-L1031) **call_expression** `FAILED( hr = m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwBytesWrittenToBuffer ) )`
- [L1029–1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1029-L1031) **call_expression** `m_pWaveFile->Read( (BYTE*) pDSLockedBuffer, dwDSLockedBufferSize, &dwBytesWrittenToBuffer )`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1032) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1032) **call_expression** `TEXT("<string>")`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1032) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1037–1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1037-L1038) **call_expression** `FillMemory( pDSLockedBuffer, dwDSLockedBufferSize, (BYTE)( m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 ) )`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1038) **binary_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1038) **call_expression** `(BYTE)( m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 )`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1038) **conditional_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1039) **assignment_expression** `dwBytesWrittenToBuffer = dwDSLockedBufferSize`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1044) **binary_expression** `dwBytesWrittenToBuffer < dwDSLockedBufferSize`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1044) **if_statement** `if( dwBytesWrittenToBuffer < dwDSLockedBufferSize )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1046) **if_statement** `if( !bLoopedPlay )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1046) **unary_expression** `!bLoopedPlay`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1049) **binary_expression** `(BYTE*) pDSLockedBuffer + dwBytesWrittenToBuffer`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1049) **cast_expression** `(BYTE*) pDSLockedBuffer`
- [L1049–1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1049-L1051) **call_expression** `FillMemory( (BYTE*) pDSLockedBuffer + dwBytesWrittenToBuffer, dwDSLockedBufferSize - dwBytesWrittenToBuffer, (BYTE)(m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 ) )`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1050) **binary_expression** `dwDSLockedBufferSize - dwBytesWrittenToBuffer`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1051) **binary_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1051) **call_expression** `(BYTE)(m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0 )`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1051) **conditional_expression** `m_pWaveFile->m_pwfx->wBitsPerSample == 8 ? 128 : 0`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1054) **assignment_expression** `m_bFillNextNotificationWithSilence = TRUE`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1059) **init_declarator** `dwReadSoFar = dwBytesWrittenToBuffer`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1060) **binary_expression** `dwReadSoFar < dwDSLockedBufferSize`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1060) **while_statement** `while( dwReadSoFar < dwDSLockedBufferSize )`
