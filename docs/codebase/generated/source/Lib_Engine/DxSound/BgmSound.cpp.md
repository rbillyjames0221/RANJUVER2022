# RanSource/Lib_Engine/DxSound/BgmSound.cpp

Source: [RanSource/Lib_Engine/DxSound/BgmSound.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp)

- Encoding: `cp949`; lines: 653
- Parsed function definitions: 30; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L2) `process.h` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L3) `BgmSound.h` — relative-exact: [RanSource/Lib_Engine/DxSound/BgmSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L7) `#endif`

## Function list
- [L9–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L9-L13) `DxBgmSound& DxBgmSound::GetInstance()` → [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L15–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L15-L30) `DxBgmSound::DxBgmSound () : OUTPUTBLOCKSIZE ( 0x100000 ), // 512k block MAXFILLAMOUNT ( OUTPUTBLOCKSIZE>>4 ), // 1/16th of total block size INVALIDCURSORPOS( 0xFFFFFFFF ), m_evtBlockFree ( NULL ), m_hWnd ( NULL ), m_bPlaying ( FALSE), m_Volume ( 0 ), m_bForceRefill ( FALSE ), m_bMoreData ( FALSE ), m_bMute ( FALSE ), m_bActivated ( FALSE ), m_wCount ( 0 )` → [`DxBgmSound`](../../../symbols/b5.md#sym-b5e5f5db94522eb0ce1cba9f2e93bfec106d2ce3)
- [L32–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L32-L41) `DxBgmSound::~DxBgmSound()` → [`~DxBgmSound`](../../../symbols/e2.md#sym-e21275b5f937593d0c499b4cf8c98ee887cd109c)
- [L43–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L43-L53) `void DxBgmSound::SetMute ( BOOL bMute )` → [`SetMute`](../../../symbols/f6.md#sym-f60b09aacd82a36ec12b625a796764163bdde819)
- [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L55-L58) `BOOL DxBgmSound::IsMute ()` → [`IsMute`](../../../symbols/2e.md#sym-2ec880d00420f553c3176d0665ab6dfc537e51a1)
- [L60–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L60-L67) `void DxBgmSound::SetPlayFlag ( BOOL bPlay )` → [`SetPlayFlag`](../../../symbols/d8.md#sym-d81bdab4bc24d855070ee877fc1879681cca8a04)
- [L69–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L69-L82) `BOOL DxBgmSound::Run ( HWND hWnd )` → [`Run`](../../../symbols/b1.md#sym-b1b392607deaf29a7e81453e069b7c07a32a6b18)
- [L84–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L84-L93) `BOOL DxBgmSound::SetHWND ( HWND hWnd )` → [`SetHWND`](../../../symbols/ee.md#sym-ee9f363278872405fe4aa8873cbc0fd4e5cec98f)
- [L95–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L95-L100) `BOOL DxBgmSound::SetPath ( CString strPath )` → [`SetPath`](../../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L102-L105) `const char * DxBgmSound::GetPath ( void )` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L107–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L107-L114) `BOOL DxBgmSound::SetFile ( CString strFileName )` → [`SetFile`](../../../symbols/93.md#sym-939bd30a6d18937d6335da62b4068c69cf450445)
- [L116–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L116-L123) `BOOL DxBgmSound::SetFile( const TCHAR* pszFileName )` → [`SetFile`](../../../symbols/93.md#sym-939bd30a6d18937d6335da62b4068c69cf450445)
- [L125–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L125-L128) `void DxBgmSound::ClearFile ( void )` → [`ClearFile`](../../../symbols/5a.md#sym-5a4a4385dd63b133f5d794f1ca1d263224f57789)
- [L130–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L130-L133) `const char* DxBgmSound::GetFile ( void )` → [`GetFile`](../../../symbols/50.md#sym-508b776a5f8040635d99f72531652964fc2cc0be)
- [L135–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L135-L169) `BOOL DxBgmSound::PlayInternal ()` → [`PlayInternal`](../../../symbols/8a.md#sym-8a886ad2f0de46e5a03aaf271c1d65f5068408f6)
- [L171–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L171-L192) `BOOL DxBgmSound::StopInternal ()` → [`StopInternal`](../../../symbols/e1.md#sym-e11b6b35c46adf0ebd347a2d3a26c4ec328f560c)
- [L195–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L195-L241) `BOOL DxBgmSound::Play ()` → [`Play`](../../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13)
- [L243–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L243-L269) `BOOL DxBgmSound::Stop ()` → [`Stop`](../../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f)
- [L271–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L271-L289) `BOOL DxBgmSound::StartThread()` → [`StartThread`](../../../symbols/ba.md#sym-bad2e6a8d175894988e9771a09574ad21d9cfdb1)
- [L291–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L291-L309) `BOOL DxBgmSound::StopThread ()` → [`StopThread`](../../../symbols/ed.md#sym-ed675acd84c43c8738d14ed63ee26a95c7d38239)
- [L311–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L311-L357) `BOOL DxBgmSound::Playing ()` → [`Playing`](../../../symbols/29.md#sym-298c39056151b34c044cd50fa98cb1484f6859c3)
- [L359–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L359-L388) `BOOL DxBgmSound::GetPCMBlock ( void* pBlock, DWORD* pdwBlockSize )` → [`GetPCMBlock`](../../../symbols/5a.md#sym-5a80a9ebd8e5dc059578bd19a28e7905c7ca889c)
- [L390–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L390-L415) `void DxBgmSound::EnablePlay ( const BOOL bEnable )` → [`EnablePlay`](../../../symbols/da.md#sym-dab117a04ff64a1c0c8957754d7c874f4140982a)
- [L417–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L417-L500) `BOOL DxBgmSound::IsOutputComplete()` → [`IsOutputComplete`](../../../symbols/f4.md#sym-f462134cd9e7430717f5fb4a610b49cb5552cdd2)
- [L502–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L502-L520) `void DxBgmSound::GetPlayPosAndInvalidLength(DWORD* pdwPlayPos, DWORD* pdwLength)` → [`GetPlayPosAndInvalidLength`](../../../symbols/c8.md#sym-c825b76b1ae0b6e0f259e552c981c1d5b7674872)
- [L522–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L522-L611) `void DxBgmSound::RefillBuffers()` → [`RefillBuffers`](../../../symbols/3f.md#sym-3f956a18eb30722b9e386c97d6070050b503f618)
- [L613–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L613-L634) `HRESULT DxBgmSound::CtrlVolume ()` → [`CtrlVolume`](../../../symbols/1a.md#sym-1ae7d23a1969a48241cb9019f1520b8540512f2a)
- [L636–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L636-L639) `BOOL DxBgmSound::IsPlaying ()` → [`IsPlaying`](../../../symbols/a0.md#sym-a084fc2d90f8198fd5ad8f74709b9cb184118c82)
- [L641–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L641-L647) `BOOL DxBgmSound::ForceStop ()` → [`ForceStop`](../../../symbols/04.md#sym-04e086766dcc783bb2bb95e549f2f07b7de12128)
- [L649–653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L649-L653) `void DxBgmSound::SetActivate ( BOOL bActivity )` → [`SetActivate`](../../../symbols/58.md#sym-5802cb65fef6f665da0245ef5a54e002bcad5c6c)

### DxBgmSound::GetInstance — [L9–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L9-L13)

`DxBgmSound& DxBgmSound::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L12) **return_statement** `return Instance;`

### DxBgmSound::DxBgmSound — [L15–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L15-L30)

`DxBgmSound::DxBgmSound () : OUTPUTBLOCKSIZE ( 0x100000 ), // 512k block MAXFILLAMOUNT ( OUTPUTBLOCKSIZE>>4 ), // 1/16th of total block size INVALIDCURSORPOS( 0xFFFFFFFF ), m_evtBlockFree ( NULL ), m_hWnd ( NULL ), m_bPlaying ( FALSE), m_Volume ( 0 ), m_bForceRefill ( FALSE ), m_bMoreData ( FALSE ), m_bMute ( FALSE ), m_bActivated ( FALSE ), m_wCount ( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L17) **binary_expression** `OUTPUTBLOCKSIZE>>4`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L29) **call_expression** `InitializeCriticalSection(&m_csLock)`

### DxBgmSound::~DxBgmSound — [L32–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L32-L41)

`DxBgmSound::~DxBgmSound()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L34) **call_expression** `DeleteCriticalSection(&m_csLock)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L37) **call_expression** `EnablePlay ( FALSE )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L38) **call_expression** `UnLoadSoundBuffer ()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L39) **call_expression** `UnLoadOggFile ()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L40) **call_expression** `ReleaseDirectSound ()`

### DxBgmSound::SetMute — [L43–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L43-L53)

`void DxBgmSound::SetMute ( BOOL bMute )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L45) **call_expression** `EnterCriticalSection(&m_csLock)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L47) **assignment_expression** `m_bMute = bMute`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L49) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L51) **call_expression** `Stop ()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L51) **if_statement** `if ( m_bMute )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L52) **call_expression** `Play ()`

### DxBgmSound::IsMute — [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L55-L58)

`BOOL DxBgmSound::IsMute ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L57) **return_statement** `return m_bMute;`

### DxBgmSound::SetPlayFlag — [L60–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L60-L67)

`void DxBgmSound::SetPlayFlag ( BOOL bPlay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L62) **call_expression** `EnterCriticalSection(&m_csLock)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L64) **assignment_expression** `m_bPlaying = bPlay`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L66) **call_expression** `LeaveCriticalSection(&m_csLock)`

### DxBgmSound::Run — [L69–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L69-L82)

`BOOL DxBgmSound::Run ( HWND hWnd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L71) **call_expression** `SetHWND ( hWnd )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L71) **if_statement** `if ( !SetHWND ( hWnd ) )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L71) **unary_expression** `!SetHWND ( hWnd )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L73) **return_statement** `return FALSE;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L76) **call_expression** `CreateDirectSound ()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L76) **call_expression** `FAILED ( CreateDirectSound () )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L76) **if_statement** `if ( FAILED ( CreateDirectSound () ) )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L78) **return_statement** `return FALSE;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L81) **return_statement** `return TRUE;`

### DxBgmSound::SetHWND — [L84–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L84-L93)

`BOOL DxBgmSound::SetHWND ( HWND hWnd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L86) **if_statement** `if ( !hWnd )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L86) **unary_expression** `!hWnd`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L88) **return_statement** `return FALSE;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L91) **assignment_expression** `m_hWnd = hWnd`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L92) **return_statement** `return TRUE;`

### DxBgmSound::SetPath — [L95–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L95-L100)

`BOOL DxBgmSound::SetPath ( CString strPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L97) **assignment_expression** `m_strPath = strPath`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L99) **return_statement** `return TRUE;`

### DxBgmSound::GetPath — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L102-L105)

`const char * DxBgmSound::GetPath ( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L104) **call_expression** `m_strPath.GetString()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L104) **return_statement** `return m_strPath.GetString();`

### DxBgmSound::SetFile — [L107–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L107-L114)

`BOOL DxBgmSound::SetFile ( CString strFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L109) **call_expression** `ClearFile ()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L111) **assignment_expression** `m_strFileName = strFileName`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L113) **return_statement** `return TRUE;`

### DxBgmSound::SetFile — [L116–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L116-L123)

`BOOL DxBgmSound::SetFile( const TCHAR* pszFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L118) **call_expression** `ClearFile ()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L120) **assignment_expression** `m_strFileName = pszFileName`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L122) **return_statement** `return TRUE;`

### DxBgmSound::ClearFile — [L125–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L125-L128)

`void DxBgmSound::ClearFile ( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L127) **call_expression** `m_strFileName.Empty ()`

### DxBgmSound::GetFile — [L130–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L130-L133)

`const char* DxBgmSound::GetFile ( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L132) **call_expression** `m_strFileName.GetString ()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L132) **return_statement** `return m_strFileName.GetString ();`

### DxBgmSound::PlayInternal — [L135–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L135-L169)

`BOOL DxBgmSound::PlayInternal ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L137) **call_expression** `EnterCriticalSection(&m_csLock)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L139) **if_statement** `if ( m_bPlaying )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L141) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L142) **return_statement** `return FALSE;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L145) **call_expression** `LoadOggFile ()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L145) **if_statement** `if ( !LoadOggFile () )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L145) **unary_expression** `!LoadOggFile ()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L147) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L149) **call_expression** `UnLoadOggFile ()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L150) **return_statement** `return FALSE;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L152) **call_expression** `LoadSoundBuffer ()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L152) **if_statement** `if ( !LoadSoundBuffer () )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L152) **unary_expression** `!LoadSoundBuffer ()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L154) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L156) **call_expression** `UnLoadSoundBuffer ()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L157) **return_statement** `return FALSE;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L159) **call_expression** `EnablePlay ( TRUE )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L161) **assignment_expression** `m_bForceRefill = TRUE`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L162) **assignment_expression** `m_bMoreData = TRUE`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L164) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L166) **call_expression** `SetPlayFlag ( TRUE )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L168) **return_statement** `return TRUE;`

### DxBgmSound::StopInternal — [L171–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L171-L192)

`BOOL DxBgmSound::StopInternal ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L173) **call_expression** `EnterCriticalSection(&m_csLock)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L175) **if_statement** `if ( !m_bPlaying )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L175) **unary_expression** `!m_bPlaying`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L177) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L178) **return_statement** `return FALSE;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L181) **assignment_expression** `m_bForceRefill = FALSE`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L182) **assignment_expression** `m_bMoreData = FALSE`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L184) **call_expression** `UnLoadSoundBuffer ()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L185) **call_expression** `UnLoadOggFile ()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L187) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L189) **call_expression** `SetPlayFlag ( FALSE )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L191) **return_statement** `return TRUE;`

### DxBgmSound::Play — [L195–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L195-L241)

`BOOL DxBgmSound::Play ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L197) **call_expression** `EnterCriticalSection(&m_csLock)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L199) **if_statement** `if ( m_bMute )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L201) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L202) **return_statement** `return FALSE;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L205) **if_statement** `if ( m_bPlaying )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L207) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L208) **return_statement** `return FALSE;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L211) **call_expression** `LoadOggFile ()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L211) **if_statement** `if ( !LoadOggFile () )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L211) **unary_expression** `!LoadOggFile ()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L213) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L215) **call_expression** `UnLoadOggFile ()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L216) **return_statement** `return FALSE;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L218) **call_expression** `LoadSoundBuffer ()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L218) **if_statement** `if ( !LoadSoundBuffer () )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L218) **unary_expression** `!LoadSoundBuffer ()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L220) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L222) **call_expression** `UnLoadSoundBuffer ()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L223) **return_statement** `return FALSE;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L226) **call_expression** `EnablePlay ( TRUE )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L228) **assignment_expression** `m_bForceRefill = TRUE`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L229) **assignment_expression** `m_bMoreData = TRUE`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L232) **call_expression** `CtrlVolume ()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L234) **call_expression** `StartThread ()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L236) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L238) **call_expression** `SetPlayFlag ( TRUE )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L240) **return_statement** `return TRUE;`

### DxBgmSound::Stop — [L243–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L243-L269)

`BOOL DxBgmSound::Stop ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L245) **call_expression** `EnterCriticalSection(&m_csLock)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L247) **if_statement** `if ( !m_bPlaying )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L247) **unary_expression** `!m_bPlaying`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L249) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L250) **return_statement** `return FALSE;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L253) **call_expression** `StopThread ()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L256) **call_expression** `CtrlVolume ()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L258) **assignment_expression** `m_bForceRefill = FALSE`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L259) **assignment_expression** `m_bMoreData = FALSE`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L261) **call_expression** `UnLoadSoundBuffer ()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L262) **call_expression** `UnLoadOggFile ()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L264) **call_expression** `LeaveCriticalSection(&m_csLock)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L266) **call_expression** `SetPlayFlag ( FALSE )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L268) **return_statement** `return TRUE;`

### DxBgmSound::StartThread — [L271–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L271-L289)

`BOOL DxBgmSound::StartThread()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L273) **if_statement** `if ( !m_ThreadCtrl.m_hThread )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L273) **unary_expression** `!m_ThreadCtrl.m_hThread`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L275) **assignment_expression** `m_ThreadCtrl.m_hEventTerminate = CreateEvent ( NULL, TRUE, FALSE, NULL )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L275) **call_expression** `CreateEvent ( NULL, TRUE, FALSE, NULL )`
- [L277–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L277-L284) **assignment_expression** `m_ThreadCtrl.m_hThread = (HANDLE) ::_beginthreadex( NULL, 0, PlaySound, &m_ThreadCtrl, 0, (unsigned int*) &m_ThreadCtrl.m_ThreadID )`
- [L278–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L278-L284) **call_expression** `::_beginthreadex( NULL, 0, PlaySound, &m_ThreadCtrl, 0, (unsigned int*) &m_ThreadCtrl.m_ThreadID )`
- [L278–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L278-L284) **cast_expression** `(HANDLE) ::_beginthreadex( NULL, 0, PlaySound, &m_ThreadCtrl, 0, (unsigned int*) &m_ThreadCtrl.m_ThreadID )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L284) **cast_expression** `(unsigned int*) &m_ThreadCtrl.m_ThreadID`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L286) **return_statement** `return TRUE;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L288) **return_statement** `return FALSE;`

### DxBgmSound::StopThread — [L291–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L291-L309)

`BOOL DxBgmSound::StopThread ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L293) **if_statement** `if ( m_ThreadCtrl.m_hThread )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L296) **call_expression** `SetEvent ( m_ThreadCtrl.m_hEventTerminate )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L299) **call_expression** `WaitForSingleObject ( m_ThreadCtrl.m_hThread, 10000 )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L301) **call_expression** `CloseHandle ( m_ThreadCtrl.m_hEventTerminate )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L301) **if_statement** `if ( m_ThreadCtrl.m_hEventTerminate )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L302) **call_expression** `CloseHandle ( m_ThreadCtrl.m_hThread )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L302) **if_statement** `if ( m_ThreadCtrl.m_hThread )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L304) **assignment_expression** `m_ThreadCtrl.m_hEventTerminate = NULL`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L305) **assignment_expression** `m_ThreadCtrl.m_hThread = NULL`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L308) **return_statement** `return TRUE;`

### DxBgmSound::Playing — [L311–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L311-L357)

`BOOL DxBgmSound::Playing ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L313) **if_statement** `if ( !m_bPlaying )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L313) **return_statement** `return TRUE;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L313) **unary_expression** `!m_bPlaying`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L316) **binary_expression** `m_bForceRefill == FALSE`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L316) **if_statement** `if ( m_bForceRefill == FALSE )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L318) **if_statement** `if(m_evtBlockFree)`
- [L320–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L320-L321) **assignment_expression** `dwWaitResult = MsgWaitForMultipleObjects ( 1, &m_evtBlockFree, FALSE, 1000, QS_POSTMESSAGE )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L321) **call_expression** `MsgWaitForMultipleObjects ( 1, &m_evtBlockFree, FALSE, 1000, QS_POSTMESSAGE )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L325) **assignment_expression** `dwWaitResult = WAIT_OBJECT_0`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L330) **binary_expression** `dwWaitResult == WAIT_OBJECT_0`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L330) **binary_expression** `m_bForceRefill == TRUE`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L330) **binary_expression** `m_bForceRefill == TRUE \|\| dwWaitResult == WAIT_OBJECT_0`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L330) **if_statement** `if ( m_bForceRefill == TRUE \|\| dwWaitResult == WAIT_OBJECT_0 )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L332) **binary_expression** `m_bMoreData != FALSE`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L332) **if_statement** `if ( m_bMoreData != FALSE )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L334) **call_expression** `RefillBuffers()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L335) **assignment_expression** `m_bForceRefill = FALSE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L344) **binary_expression** `IsOutputComplete() == TRUE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L344) **call_expression** `IsOutputComplete()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L344) **if_statement** `if(IsOutputComplete() == TRUE)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L346) **call_expression** `DxBgmSound::GetInstance()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L346) **call_expression** `DxBgmSound::GetInstance().StopInternal ()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L347) **call_expression** `DxBgmSound::GetInstance()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L347) **call_expression** `DxBgmSound::GetInstance().PlayInternal ()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L351) **call_expression** `CtrlVolume ()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L351) **call_expression** `FAILED ( CtrlVolume () )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L351) **if_statement** `if ( FAILED ( CtrlVolume () ) )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L353) **return_statement** `return FALSE;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L356) **return_statement** `return TRUE;`

### DxBgmSound::GetPCMBlock — [L359–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L359-L388)

`BOOL DxBgmSound::GetPCMBlock ( void* pBlock, DWORD* pdwBlockSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L362) **init_declarator** `CONTINUE = TRUE`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L363) **init_declarator** `bytes_to_read = *pdwBlockSize`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L366) **binary_expression** `bytes_to_read > 0`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L366) **while_statement** `while ( bytes_to_read > 0 )`
- [L368–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L368-L370) **assignment_expression** `ret = ov_read ( &m_OggFile.m_vf, (char*)((unsigned char *)pBlock + (*pdwBlockSize - bytes_to_read)), bytes_to_read, 0, 2, 1, &m_OggFile.m_CurrentSection )`
- [L368–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L368-L370) **call_expression** `ov_read ( &m_OggFile.m_vf, (char*)((unsigned char *)pBlock + (*pdwBlockSize - bytes_to_read)), bytes_to_read, 0, 2, 1, &m_OggFile.m_CurrentSection )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L369) **binary_expression** `(unsigned char *)pBlock + (*pdwBlockSize - bytes_to_read)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L369) **binary_expression** `*pdwBlockSize - bytes_to_read`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L369) **cast_expression** `(char*)((unsigned char *)pBlock + (*pdwBlockSize - bytes_to_read))`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L369) **cast_expression** `(unsigned char *)pBlock`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L371) **binary_expression** `ret == 0`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L371) **if_statement** `if (ret == 0)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L373) **assignment_expression** `*pdwBlockSize = 0`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L374) **assignment_expression** `CONTINUE = FALSE`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L375) **break_statement** `break;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L377) **binary_expression** `ret < 0`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L377) **if_statement** `if ( ret < 0 )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L383) **assignment_expression** `bytes_to_read -= ret`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L387) **return_statement** `return CONTINUE;`

### DxBgmSound::EnablePlay — [L390–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L390-L415)

`void DxBgmSound::EnablePlay ( const BOOL bEnable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L392) **binary_expression** `m_BgmDC.m_lpDirectSound && m_BgmDC.m_lpDSB`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L392) **if_statement** `if( !( m_BgmDC.m_lpDirectSound && m_BgmDC.m_lpDSB ) )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L392) **unary_expression** `!( m_BgmDC.m_lpDirectSound && m_BgmDC.m_lpDSB )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L393) **return_statement** `return;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L395) **assignment_expression** `m_BgmDC.m_bStreamRunning = bEnable`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L398) **if_statement** `if(bEnable)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L400) **call_expression** `m_BgmDC.m_lpDSB->Play ( 0, 0, DSBPLAY_LOOPING )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L403) **binary_expression** `m_BgmDC.m_TimerId == 0`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L403) **if_statement** `if ( m_BgmDC.m_TimerId == 0 )`
- [L405–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L405-L406) **assignment_expression** `m_BgmDC.m_TimerId = timeSetEvent(20, 10, // 10ms Resolution (LPTIMECALLBACK)m_evtBlockFree, 0, TIME_PERIODIC \| TIME_CALLBACK_EVENT_SET)`
- [L405–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L405-L406) **call_expression** `timeSetEvent(20, 10, // 10ms Resolution (LPTIMECALLBACK)m_evtBlockFree, 0, TIME_PERIODIC \| TIME_CALLBACK_EVENT_SET)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L406) **binary_expression** `TIME_PERIODIC \| TIME_CALLBACK_EVENT_SET`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L406) **cast_expression** `(LPTIMECALLBACK)m_evtBlockFree`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L411) **call_expression** `m_BgmDC.m_lpDSB->Stop ()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L411) **init_declarator** `hr = m_BgmDC.m_lpDSB->Stop ()`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L412) **call_expression** `timeKillEvent ( m_BgmDC.m_TimerId )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L413) **assignment_expression** `m_BgmDC.m_TimerId = 0`

### DxBgmSound::IsOutputComplete — [L417–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L417-L500)

`BOOL DxBgmSound::IsOutputComplete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L421) **if_statement** `if( !m_BgmDC.m_lpDirectSound )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L421) **unary_expression** `!m_BgmDC.m_lpDirectSound`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L423) **return_statement** `return TRUE;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L427) **binary_expression** `m_BgmDC.m_WriteCursor == INVALIDCURSORPOS`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L427) **if_statement** `if(m_BgmDC.m_WriteCursor == INVALIDCURSORPOS)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L429) **return_statement** `return TRUE;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L433) **binary_expression** `m_BgmDC.m_TermState_WriteCursor == INVALIDCURSORPOS`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L433) **if_statement** `if(m_BgmDC.m_TermState_WriteCursor == INVALIDCURSORPOS)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L435) **assignment_expression** `m_BgmDC.m_TermState_WriteCursor = m_BgmDC.m_WriteCursor`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L438) **call_expression** `GetPlayPosAndInvalidLength(&dwCurrentPlayCursor, &dwInvalidLength)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L442) **binary_expression** `dwInvalidLength > 0`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L442) **if_statement** `if(dwInvalidLength > 0)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L444) **init_declarator** `*pbData = NULL`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L445) **init_declarator** `*pbData2 = NULL`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L446) **init_declarator** `dwLength=0`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L447) **init_declarator** `dwLength2=0`
- [L450–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L450-L456) **call_expression** `m_BgmDC.m_lpDSB->Lock ( m_BgmDC.m_WriteCursor, dwInvalidLength, (LPVOID*)&pbData, &dwLength, (LPVOID*)&pbData2, &dwLength2, 0)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L452) **cast_expression** `(LPVOID*)&pbData`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L454) **cast_expression** `(LPVOID*)&pbData2`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L458) **if_statement** `if(pbData)`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L459) **call_expression** `memset(pbData, 0, dwLength)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L460) **if_statement** `if(pbData2)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L461) **call_expression** `memset(pbData2, 0, dwLength2)`
- [L464–467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L464-L467) **call_expression** `m_BgmDC.m_lpDSB->Unlock ( pbData, dwLength, pbData2, dwLength2)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L470) **assignment_expression** `m_BgmDC.m_WriteCursor += dwInvalidLength`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L471) **binary_expression** `m_BgmDC.m_WriteCursor >= OUTPUTBLOCKSIZE`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L471) **if_statement** `if(m_BgmDC.m_WriteCursor >= OUTPUTBLOCKSIZE)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L472) **assignment_expression** `m_BgmDC.m_WriteCursor -= OUTPUTBLOCKSIZE`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L479) **binary_expression** `m_BgmDC.m_TermState_HighestPlayPos == INVALIDCURSORPOS`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L479) **if_statement** `if(m_BgmDC.m_TermState_HighestPlayPos == INVALIDCURSORPOS \|\| m_BgmDC.m_TermState_HighestPlayPos < dwCurrentPlayCursor)`
- [L479–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L479-L480) **binary_expression** `m_BgmDC.m_TermState_HighestPlayPos == INVALIDCURSORPOS \|\| m_BgmDC.m_TermState_HighestPlayPos < dwCurrentPlayCursor`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L480) **binary_expression** `m_BgmDC.m_TermState_HighestPlayPos < dwCurrentPlayCursor`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L482) **assignment_expression** `m_BgmDC.m_TermState_HighestPlayPos = dwCurrentPlayCursor`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L486) **assignment_expression** `m_BgmDC.m_TermState_Wrapped = TRUE`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L489) **binary_expression** `m_BgmDC.m_TermState_Wrapped == FALSE`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L489) **if_statement** `if(m_BgmDC.m_TermState_Wrapped == FALSE)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L491) **return_statement** `return FALSE;`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L494) **binary_expression** `dwCurrentPlayCursor > m_BgmDC.m_TermState_WriteCursor`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L494) **if_statement** `if(dwCurrentPlayCursor > m_BgmDC.m_TermState_WriteCursor)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L496) **return_statement** `return TRUE;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L499) **return_statement** `return FALSE;`

### DxBgmSound::GetPlayPosAndInvalidLength — [L502–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L502-L520)

`void DxBgmSound::GetPlayPosAndInvalidLength(DWORD* pdwPlayPos, DWORD* pdwLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L504) **call_expression** `m_BgmDC.m_lpDSB->GetCurrentPosition ( pdwPlayPos, NULL)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L507) **binary_expression** `m_BgmDC.m_WriteCursor != INVALIDCURSORPOS`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L507) **if_statement** `if(m_BgmDC.m_WriteCursor != INVALIDCURSORPOS)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L509) **binary_expression** `m_BgmDC.m_WriteCursor >= *pdwPlayPos`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L509) **if_statement** `if(m_BgmDC.m_WriteCursor >= *pdwPlayPos)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L510) **assignment_expression** `*pdwLength = (OUTPUTBLOCKSIZE - m_BgmDC.m_WriteCursor) + *pdwPlayPos`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L510) **binary_expression** `(OUTPUTBLOCKSIZE - m_BgmDC.m_WriteCursor) + *pdwPlayPos`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L510) **binary_expression** `OUTPUTBLOCKSIZE - m_BgmDC.m_WriteCursor`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L512) **assignment_expression** `*pdwLength = *pdwPlayPos - m_BgmDC.m_WriteCursor`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L512) **binary_expression** `*pdwPlayPos - m_BgmDC.m_WriteCursor`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L517) **assignment_expression** `m_BgmDC.m_WriteCursor = 0`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L518) **assignment_expression** `*pdwLength = OUTPUTBLOCKSIZE`

### DxBgmSound::RefillBuffers — [L522–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L522-L611)

`void DxBgmSound::RefillBuffers()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L527) **init_declarator** `dwLength=0`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L528) **init_declarator** `dwLength2=0`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L529) **init_declarator** `bMoreData=TRUE`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L534) **if_statement** `if(!m_BgmDC.m_lpDirectSound)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L534) **unary_expression** `!m_BgmDC.m_lpDirectSound`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L535) **return_statement** `return;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L537) **call_expression** `GetPlayPosAndInvalidLength(&dwCurrentPlayCursor, &dwAmountToFill)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L541) **binary_expression** `dwAmountToFill > MAXFILLAMOUNT`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L541) **binary_expression** `dwAmountToFill > MAXFILLAMOUNT && m_BgmDC.m_bStreamRunning == FALSE`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L541) **binary_expression** `m_BgmDC.m_bStreamRunning == FALSE`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L541) **if_statement** `if(dwAmountToFill > MAXFILLAMOUNT && m_BgmDC.m_bStreamRunning == FALSE)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L543) **assignment_expression** `dwAmountToFill = MAXFILLAMOUNT`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L548) **binary_expression** `dwAmountToFill > 0`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L548) **if_statement** `if(dwAmountToFill > 0)`
- [L551–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L551-L557) **assignment_expression** `hr = m_BgmDC.m_lpDSB->Lock (m_BgmDC.m_WriteCursor, dwAmountToFill, (LPVOID*)&pbData, &dwLength, (LPVOID*)&pbData2, &dwLength2, 0)`
- [L551–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L551-L557) **call_expression** `m_BgmDC.m_lpDSB->Lock (m_BgmDC.m_WriteCursor, dwAmountToFill, (LPVOID*)&pbData, &dwLength, (LPVOID*)&pbData2, &dwLength2, 0)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L553) **cast_expression** `(LPVOID*)&pbData`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L555) **cast_expression** `(LPVOID*)&pbData2`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L558) **call_expression** `FAILED(hr)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L558) **if_statement** `if(FAILED(hr))`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L560) **return_statement** `return;`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L563) **assignment_expression** `RealLength = dwLength`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L564) **assignment_expression** `RealLength2 = dwLength2`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L565) **if_statement** `if(RealLength)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L567) **assignment_expression** `bMoreData = GetPCMBlock(pbData, &RealLength)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L567) **call_expression** `GetPCMBlock(pbData, &RealLength)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L570) **assignment_expression** `m_BgmDC.m_WriteCursor += RealLength`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L571) **binary_expression** `m_BgmDC.m_WriteCursor >= OUTPUTBLOCKSIZE`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L571) **if_statement** `if(m_BgmDC.m_WriteCursor >= OUTPUTBLOCKSIZE)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L572) **assignment_expression** `m_BgmDC.m_WriteCursor -= OUTPUTBLOCKSIZE`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L575) **if_statement** `if(!bMoreData)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L575) **unary_expression** `!bMoreData`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L576) **assignment_expression** `RealLength2 = 0`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L579) **if_statement** `if(RealLength2)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L581) **assignment_expression** `bMoreData = GetPCMBlock(pbData2, &RealLength2)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L581) **call_expression** `GetPCMBlock(pbData2, &RealLength2)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L584) **assignment_expression** `m_BgmDC.m_WriteCursor += RealLength2`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L585) **binary_expression** `m_BgmDC.m_WriteCursor >= OUTPUTBLOCKSIZE`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L585) **if_statement** `if(m_BgmDC.m_WriteCursor >= OUTPUTBLOCKSIZE)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L586) **assignment_expression** `m_BgmDC.m_WriteCursor -= OUTPUTBLOCKSIZE`
- [L590–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L590-L593) **assignment_expression** `hr = m_BgmDC.m_lpDSB->Unlock ( pbData, dwLength, pbData2, dwLength2)`
- [L590–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L590-L593) **call_expression** `m_BgmDC.m_lpDSB->Unlock ( pbData, dwLength, pbData2, dwLength2)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L594) **call_expression** `FAILED(hr)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L594) **if_statement** `if(FAILED(hr))`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L596) **return_statement** `return;`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L600) **binary_expression** `bMoreData == FALSE`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L600) **if_statement** `if(bMoreData == FALSE)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L602) **assignment_expression** `m_bMoreData = FALSE`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L605) **assignment_expression** `m_BgmDC.m_TermState_Wrapped = FALSE`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L606) **assignment_expression** `m_BgmDC.m_TermState_WriteCursor = INVALIDCURSORPOS`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L607) **assignment_expression** `m_BgmDC.m_TermState_HighestPlayPos = INVALIDCURSORPOS`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L609) **if_statement** `if(!m_BgmDC.m_bStreamRunning)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L609) **unary_expression** `!m_BgmDC.m_bStreamRunning`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L610) **call_expression** `EnablePlay ( FALSE )`

### DxBgmSound::CtrlVolume — [L613–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L613-L634)

`HRESULT DxBgmSound::CtrlVolume ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L615) **if_statement** `if ( !m_BgmDC.m_lpDSB )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L615) **return_statement** `return S_FALSE;`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L615) **unary_expression** `!m_BgmDC.m_lpDSB`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L617) **init_declarator** `lBufferVolume = 0`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L619) **if_statement** `if ( m_bActivated )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L621) **call_expression** `m_BgmDC.m_lpDSB->GetVolume ( &lBufferVolume )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L622) **binary_expression** `lBufferVolume-1`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L622) **call_expression** `m_BgmDC.m_lpDSB->SetVolume ( lBufferVolume-1 )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L623) **binary_expression** `lBufferVolume+1`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L623) **call_expression** `m_BgmDC.m_lpDSB->SetVolume ( lBufferVolume+1 )`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L624) **call_expression** `m_BgmDC.m_lpDSB->SetVolume ( m_Volume )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L626) **assignment_expression** `m_bActivated = FALSE`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L626) **binary_expression** `++m_wCount > 100`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L626) **if_statement** `if ( ++m_wCount > 100 )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L626) **update_expression** `++m_wCount`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L628) **return_statement** `return S_OK;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L631) **call_expression** `m_BgmDC.m_lpDSB->GetVolume ( &lBufferVolume )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L632) **binary_expression** `lBufferVolume == m_Volume`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L632) **if_statement** `if ( lBufferVolume == m_Volume )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L632) **return_statement** `return S_OK;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L633) **call_expression** `m_BgmDC.m_lpDSB->SetVolume ( m_Volume )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L633) **return_statement** `return m_BgmDC.m_lpDSB->SetVolume ( m_Volume );`

### DxBgmSound::IsPlaying — [L636–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L636-L639)

`BOOL DxBgmSound::IsPlaying ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L638) **return_statement** `return m_bPlaying;`

### DxBgmSound::ForceStop — [L641–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L641-L647)

`BOOL DxBgmSound::ForceStop ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L643) **call_expression** `Stop ()`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L643) **init_declarator** `bResult = Stop ()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L644) **call_expression** `ClearFile ()`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L646) **return_statement** `return bResult;`

### DxBgmSound::SetActivate — [L649–653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L649-L653)

`void DxBgmSound::SetActivate ( BOOL bActivity )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L651) **assignment_expression** `m_bActivated = bActivity`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L652) **assignment_expression** `m_wCount = 0`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L652) **if_statement** `if ( m_bActivated )`

## Call-name cross-reference candidates
- [`ClearFile`](../../../symbols/5a.md#sym-5a4a4385dd63b133f5d794f1ca1d263224f57789): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L109), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L118), [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L644)
- [`CloseHandle`](../../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L301), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L302)
- [`CreateDirectSound`](../../../symbols/36.md#sym-36e81509bd3326038155f34c74d82a9df9d1172e): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L76)
- [`CreateEvent`](../../../symbols/24.md#sym-241f4eaedb8267ac1588949ee24a0ac2fcccc15a): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L275)
- [`CtrlVolume`](../../../symbols/1a.md#sym-1ae7d23a1969a48241cb9019f1520b8540512f2a): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L232), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L256), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L351)
- [`DeleteCriticalSection`](../../../symbols/c3.md#sym-c3deb9ae3a4fb2f2a3808ba083cc20819f585670): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L34)
- [`Empty`](../../../symbols/31.md#sym-3159fe421b3221381b3c778dc1c3c26e4540be37): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L127)
- [`EnablePlay`](../../../symbols/da.md#sym-dab117a04ff64a1c0c8957754d7c874f4140982a): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L37), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L159), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L226), [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L610)
- [`EnterCriticalSection`](../../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L45), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L62), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L137), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L173), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L197), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L245)
- [`FAILED`](../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L76), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L351), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L558), [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L594)
- [`GetCurrentPosition`](../../../symbols/bd.md#sym-bd1bb6ee4674d35fd58acdfb55f9bb3495b87675): [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L504)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L346), [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L347)
- [`GetPCMBlock`](../../../symbols/5a.md#sym-5a80a9ebd8e5dc059578bd19a28e7905c7ca889c): [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L567), [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L581)
- [`GetPlayPosAndInvalidLength`](../../../symbols/c8.md#sym-c825b76b1ae0b6e0f259e552c981c1d5b7674872): [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L438), [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L537)
- [`GetString`](../../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L104), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L132)
- [`GetVolume`](../../../symbols/2a.md#sym-2a50fc086e4fa1e9d454ba9498de6a62e7fc8b82): [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L621), [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L631)
- [`InitializeCriticalSection`](../../../symbols/a6.md#sym-a6e6dca0c3cf7cefd1bc2d438c51763c7bb09902): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L29)
- [`IsOutputComplete`](../../../symbols/f4.md#sym-f462134cd9e7430717f5fb4a610b49cb5552cdd2): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L344)
- [`LeaveCriticalSection`](../../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L49), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L66), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L141), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L147), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L154), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L164), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L177), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L187), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L201), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L207), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L213), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L220), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L236), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L249), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L264)
- [`LoadOggFile`](../../../symbols/9b.md#sym-9b1d2b3e70f32d158a15959460e5fc1bcfb03158): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L145), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L211)
- [`LoadSoundBuffer`](../../../symbols/f9.md#sym-f9667fe61f5c835f1b68a435eb4deb2dc8bd0ccc): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L152), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L218)
- [`Lock`](../../../symbols/89.md#sym-891ebccd5baa32daed16fb5a0825ca7a4464931f): [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L450), [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L551)
- [`MsgWaitForMultipleObjects`](../../../symbols/3e.md#sym-3e4f9e53cd84f7558cc5dba4fa5301dbcd1da954): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L321)
- [`Play`](../../../symbols/5d.md#sym-5d12bd53552cafc41ca6146c04870df2e1574e13): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L52), [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L400)
- [`PlayInternal`](../../../symbols/8a.md#sym-8a886ad2f0de46e5a03aaf271c1d65f5068408f6): [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L347)
- [`RefillBuffers`](../../../symbols/3f.md#sym-3f956a18eb30722b9e386c97d6070050b503f618): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L334)
- [`ReleaseDirectSound`](../../../symbols/e8.md#sym-e8c5696dfdd68d812188023d9ad1cb80f2f158cb): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L40)
- [`SetEvent`](../../../symbols/b2.md#sym-b2d00097ba8d8ed696a6a55e721f21ae363f08fc): [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L296)
- [`SetHWND`](../../../symbols/ee.md#sym-ee9f363278872405fe4aa8873cbc0fd4e5cec98f): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L71)
- [`SetPlayFlag`](../../../symbols/d8.md#sym-d81bdab4bc24d855070ee877fc1879681cca8a04): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L166), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L189), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L238), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L266)
- [`SetVolume`](../../../symbols/90.md#sym-90c5a96cc56b9d2dd874df06ef92ee4a470817aa): [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L622), [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L623), [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L624), [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L633)
- [`StartThread`](../../../symbols/ba.md#sym-bad2e6a8d175894988e9771a09574ad21d9cfdb1): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L234)
- [`Stop`](../../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L51), [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L411), [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L643)
- [`StopInternal`](../../../symbols/e1.md#sym-e11b6b35c46adf0ebd347a2d3a26c4ec328f560c): [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L346)
- [`StopThread`](../../../symbols/ed.md#sym-ed675acd84c43c8738d14ed63ee26a95c7d38239): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L253)
- [`UnLoadOggFile`](../../../symbols/b6.md#sym-b6bfd3ee4fb78f49e272f28835010547d699beaf): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L39), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L149), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L185), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L215), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L262)
- [`UnLoadSoundBuffer`](../../../symbols/c5.md#sym-c5c703624f55bf25c940b79fa8334f39a0d4d4a4): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L38), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L156), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L184), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L222), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L261)
- [`Unlock`](../../../symbols/15.md#sym-1526a17ee7570e6235eb76a6fef8ce4b6d9a3486): [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L464), [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L590)
- [`WaitForSingleObject`](../../../symbols/68.md#sym-681e778499375c2fb42da094ca5119ae773c189b): [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L299)
- [`_beginthreadex`](../../../symbols/03.md#sym-03aaa2c8b77847f666fb410f3091bb87063a8347): [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L278)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L459), [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L461)
- [`ov_read`](../../../symbols/67.md#sym-67e4707208f10d834cc7ccac5381552e8074c3b0): [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L368)
- [`timeKillEvent`](../../../symbols/6e.md#sym-6e7e092f3879531562d5b9d7653a64ffd64af32b): [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L412)
- [`timeSetEvent`](../../../symbols/a8.md#sym-a8bf113d88d2b41c2eb8ee89cb58400a35d523d1): [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L405)

## Lexical fallback (review macro or parser coverage)
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L102) `const char * DxBgmSound::GetPath ( void )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L116) `BOOL DxBgmSound::SetFile( const TCHAR* pszFileName )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L130) `const char* DxBgmSound::GetFile ( void )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L323) `else`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L359) `BOOL DxBgmSound::GetPCMBlock ( void* pBlock, DWORD* pdwBlockSize )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L381) `else`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L409) `else`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L484) `else`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L502) `void DxBgmSound::GetPlayPosAndInvalidLength(DWORD* pdwPlayPos, DWORD* pdwLength)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L511) `else`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L514) `else`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L525) `BYTE *pbData;`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp#L526) `BYTE *pbData2;`
