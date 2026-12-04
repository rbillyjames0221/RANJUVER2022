# RanSource/Lib_Engine/Common/SFileSystem.cpp — part 1

[Back to file index](SFileSystem.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L2) `./SFileSystem.h` — relative-exact: [RanSource/Lib_Engine/Common/SFileSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L3) `../Lib_ZLib/zlib.h` — basename-candidate: [RanSource/Lib_ZLib/zlib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/zlib.h)


## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L7) `#endif`


## Function list
- [L14–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L14-L22) `SFileHandle::SFileHandle()` → [`SFileHandle`](../../../symbols/c0.md#sym-c0749ce64ce226b6926824d359626e81cb8e603f)
- [L24–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L24-L27) `SFileHandle::~SFileHandle()` → [`~SFileHandle`](../../../symbols/05.md#sym-054a2c6724ca6e7d41172791f566b23626951f69)
- [L29–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L29-L40) `int SFileHandle::Read(void* pBuff,long lSize)` → [`Read`](../../../symbols/85.md#sym-852b438f91ad9eb2cdd84419a675a216d543c687)
- [L42–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L42-L59) `int SFileHandle::Seek(long lOffset,int iOrigin)` → [`Seek`](../../../symbols/1a.md#sym-1ad08a39c58306085b282bedc81d14f73f8f8804)
- [L64–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L64-L69) `SFileSystem::SFileSystem()` → [`SFileSystem`](../../../symbols/a1.md#sym-a12929979d318f817721e5290306011c18f8ed5f)
- [L71–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L71-L74) `SFileSystem::~SFileSystem()` → [`~SFileSystem`](../../../symbols/0f.md#sym-0f276f7ba4afc5289907f56dde34a70e1632087b)
- [L76–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L76-L104) `void SFileSystem::SetCurDir(const char* pTok)` → [`SetCurDir`](../../../symbols/84.md#sym-842f7e7a45b51814d691862394bfd1ffc5d33098)
- [L106–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L106-L114) `void SFileSystem::GetSafeName(char* strDst,const char* strName)` → [`GetSafeName`](../../../symbols/80.md#sym-802606c9408f6e6a07d08e60021a20df543ba132)
- [L116–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L116-L130) `BOOL SFileSystem::SearchDir(const char* strName,SFileHandle* pFH)` → [`SearchDir`](../../../symbols/0b.md#sym-0b285acc023ec9ae9b7830119da425e2d6f87a6f)
- [L132–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L132-L180) `BOOL SFileSystem::OptimizeDir(SFileSystem* pFS,const char* strName)` → [`OptimizeDir`](../../../symbols/e6.md#sym-e648a975d01a710654be0fbb1bd6b6e2642d7c7c)
- [L182–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L182-L201) `void SFileSystem::CloseFileSystem()` → [`CloseFileSystem`](../../../symbols/dd.md#sym-ddbe260e5579f5e91915c1d759616edaf21aaa94)
- [L203–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L203-L222) `BOOL SFileSystem::OpenFileSystem(const char* strPath)` → [`OpenFileSystem`](../../../symbols/86.md#sym-867c1414ef0cbf77a211d21592ee31e5f8a366ec)
- [L224–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L224-L244) `BOOL SFileSystem::NewFileSystem(const char* strPath)` → [`NewFileSystem`](../../../symbols/b4.md#sym-b43d4577d2617ffe60e6098afa13d89a7572f2ce)
- [L246–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L246-L302) `BOOL SFileSystem::OptimizeFileSystem(const char* strPath)` → [`OptimizeFileSystem`](../../../symbols/b5.md#sym-b5a40bd8776dd6a24560d5f4b8b98b1251235494)
- [L304–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L304-L320) `void SFileSystem::CloseFile(SFileHandle* pFH)` → [`CloseFile`](../../../symbols/95.md#sym-95ac27b68ed260c6f8a8cc8807abb6ed4be1b95e)
- [L322–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L322-L398) `SFileHandle* SFileSystem::OpenFile(const char* strPath)` → [`OpenFile`](../../../symbols/f8.md#sym-f89511e6449f4d72c17e5b2730171b3d593b5ed7)
- [L400–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L400-L465) `SFileHandle* SFileSystem::OpenFileForOptimize(const char* strPath)` → [`OpenFileForOptimize`](../../../symbols/d9.md#sym-d9f80bc54ef4a96e7b89fb71897fe463b4199dd2)
- [L467–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L467-L504) `BOOL SFileSystem::AddDir(const char* strName)` → [`AddDir`](../../../symbols/b9.md#sym-b9e747acda7b872a418dcd3bf15f159b30a82c0c)
- [L506–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L506-L538) `BOOL SFileSystem::AddFile(const char* strPath)` → [`AddFile`](../../../symbols/d5.md#sym-d581e2e4d3c1474afb00aab73116e6b055346d74)
- [L540–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L540-L589) `BOOL SFileSystem::AddFile(const char* strName,BYTE* pData,long lSize)` → [`AddFile`](../../../symbols/d5.md#sym-d581e2e4d3c1474afb00aab73116e6b055346d74)
- [L591–626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L591-L626) `BOOL SFileSystem::AddFileForOptimize(const char* strName,BYTE* pData,long lCompressSize,long lUncompressSize)` → [`AddFileForOptimize`](../../../symbols/bf.md#sym-bf6f9a0bae52dfdb0b6146ee152fde178ae06d86)
- [L628–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L628-L654) `BOOL SFileSystem::Remove(const char* strName)` → [`Remove`](../../../symbols/e9.md#sym-e963907dac5cd5c017869b4c96c18021c9bd058b)
- [L656–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L656-L680) `BOOL SFileSystem::Rename(const char* strName,const char* strRename)` → [`Rename`](../../../symbols/d3.md#sym-d3f4cb898fbe0c7a7ac4f721438c4c26ad1a2513)
- [L682–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L682-L738) `BOOL SFileSystem::ChangeDir(const char* strPath)` → [`ChangeDir`](../../../symbols/46.md#sym-46dee5363bab92c5b24dce7c968673c89053b926)
- [L740–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L740-L748) `BOOL SFileSystem::CheckNameExist(const char* strName)` → [`CheckNameExist`](../../../symbols/18.md#sym-18785b1b1de156b6e4f1bb3fe40a7e9b78a3fa5c)
- [L750–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L750-L760) `void SFileSystem::GetNameOnly(char* strDst,const char* strPath)` → [`GetNameOnly`](../../../symbols/9a.md#sym-9a364e54baa5286fc21d137f10128642bd229692)
- [L762–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L762-L778) `void SFileSystem::GetPathOnly(char* strDst,const char* strPath)` → [`GetPathOnly`](../../../symbols/8b.md#sym-8bf2a5f8e21561f519e7780e8590787b762fe12d)


### SFileHandle::SFileHandle — [L14–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L14-L22)

`SFileHandle::SFileHandle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L16) **call_expression** `SecureZeroMemory(&m_FileContext,sizeof(FILECONTEXT))`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L16) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L17) **assignment_expression** `m_lSrtPos = 0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L19) **assignment_expression** `m_pData = NULL`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L20) **assignment_expression** `m_lSize = 0`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L21) **assignment_expression** `m_lCurPos = 0`


### SFileHandle::~SFileHandle — [L24–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L24-L27)

`SFileHandle::~SFileHandle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L26) **delete_expression** `delete[] m_pData`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L26) **if_statement** `if(m_pData)`


### SFileHandle::Read — [L29–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L29-L40)

`int SFileHandle::Read(void* pBuff,long lSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L31) **if_statement** `if(!m_pData)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L31) **return_statement** `return 0;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L31) **unary_expression** `!m_pData`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L33) **binary_expression** `m_lSize < m_lCurPos`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L33) **if_statement** `if(m_lSize < m_lCurPos)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L33) **return_statement** `return 0;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L34) **assignment_expression** `lSize = m_lSize-m_lCurPos`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L34) **binary_expression** `m_lCurPos+lSize`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L34) **binary_expression** `m_lSize < m_lCurPos+lSize`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L34) **binary_expression** `m_lSize-m_lCurPos`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L34) **if_statement** `if(m_lSize < m_lCurPos+lSize)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L36) **binary_expression** `m_pData+m_lCurPos`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L36) **call_expression** `memcpy(pBuff,m_pData+m_lCurPos,lSize)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L37) **assignment_expression** `m_lCurPos += lSize`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L39) **return_statement** `return lSize;`


### SFileHandle::Seek — [L42–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L42-L59)

`int SFileHandle::Seek(long lOffset,int iOrigin)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L44) **if_statement** `if(!m_pData)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L44) **return_statement** `return -1;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L44) **unary_expression** `!m_pData`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L47) **switch_statement** `switch(iOrigin)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L49) **assignment_expression** `lPos = lOffset`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L49) **break_statement** `break;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L49) **case_statement** `case SEEK_SET`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L50) **assignment_expression** `lPos = lOffset+m_lCurPos`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L50) **binary_expression** `lOffset+m_lCurPos`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L50) **break_statement** `break;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L50) **case_statement** `case SEEK_CUR`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L51) **assignment_expression** `lPos = m_lSize+lOffset`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L51) **binary_expression** `m_lSize+lOffset`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L51) **break_statement** `break;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L51) **case_statement** `case SEEK_END`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L52) **case_statement** `default`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L52) **return_statement** `return -1;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L54) **binary_expression** `lPos < 0`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L54) **binary_expression** `lPos < 0 \|\| lPos > m_lSize`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L54) **binary_expression** `lPos > m_lSize`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L54) **if_statement** `if(lPos < 0 \|\| lPos > m_lSize)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L54) **return_statement** `return -1;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L56) **assignment_expression** `m_lCurPos = lPos`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L58) **return_statement** `return 0;`


### SFileSystem::SFileSystem — [L64–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L64-L69)

`SFileSystem::SFileSystem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L66) **assignment_expression** `m_pFile = NULL`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L68) **call_expression** `CloseFileSystem()`


### SFileSystem::~SFileSystem — [L71–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L71-L74)

`SFileSystem::~SFileSystem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L73) **call_expression** `CloseFileSystem()`


### SFileSystem::SetCurDir — [L76–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L76-L104)

`void SFileSystem::SetCurDir(const char* pTok)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L78) **call_expression** `strcmp(pTok,"<string>")`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L78) **if_statement** `if(!strcmp(pTok,"<string>"))`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L78) **return_statement** `return;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L78) **unary_expression** `!strcmp(pTok,"<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L80) **call_expression** `strcmp(pTok,"<string>")`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L80) **if_statement** `if(!strcmp(pTok,"<string>"))`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L80) **unary_expression** `!strcmp(pTok,"<string>")`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L82) **binary_expression** `m_strCurDir[0] == "<string>"`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L82) **binary_expression** `strlen(m_strCurDir) == 1`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L82) **binary_expression** `strlen(m_strCurDir) == 1 && m_strCurDir[0] == "<string>"`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L82) **call_expression** `strlen(m_strCurDir)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L82) **if_statement** `if(strlen(m_strCurDir) == 1 && m_strCurDir[0] == "<string>")`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L82) **return_statement** `return;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L85) **call_expression** `StringCchCopy(strCurDir,_MAX_PATH,m_strCurDir)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L87) **call_expression** `strlen(strCurDir)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L87) **cast_expression** `(int)strlen(strCurDir)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L87) **init_declarator** `iLen = (int)strlen(strCurDir)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L89) **assignment_expression** `strCurDir[iLen-1] = "<string>"`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L89) **binary_expression** `iLen-1`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L89) **binary_expression** `strCurDir[iLen-1] == "<string>"`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L89) **if_statement** `if(strCurDir[iLen-1] == "<string>")`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L91) **binary_expression** `i<_MAX_PATH`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L91) **for_statement** `for(int i=0;i<_MAX_PATH;i++)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L91) **init_declarator** `i=0`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L91) **update_expression** `i++`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L93) **binary_expression** `_MAX_PATH-1`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L93) **binary_expression** `_MAX_PATH-1-i`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L93) **binary_expression** `strCurDir+(_MAX_PATH-1-i)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L93) **init_declarator** `* cp = strCurDir+(_MAX_PATH-1-i)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L94) **binary_expression** `*cp == "<string>"`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L94) **break_statement** `break;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L94) **if_statement** `if(*cp == "<string>")`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L95) **assignment_expression** `*cp = "<string>"`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L98) **call_expression** `StringCchCopy(m_strCurDir,_MAX_PATH,strCurDir)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L99) **return_statement** `return;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L102) **call_expression** `StringCchCat(m_strCurDir,_MAX_PATH,pTok)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L103) **call_expression** `StringCchCat(m_strCurDir,_MAX_PATH,"<string>")`


### SFileSystem::GetSafeName — [L106–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L106-L114)

`void SFileSystem::GetSafeName(char* strDst,const char* strName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L108) **call_expression** `SecureZeroMemory(strDst,_MAX_FNAME)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L110) **call_expression** `strlen(strName)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L110) **cast_expression** `(int)strlen(strName)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L110) **init_declarator** `iLen = (int)strlen(strName)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L111) **assignment_expression** `iLen = _MAX_FNAME-1`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L111) **binary_expression** `_MAX_FNAME-1`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L111) **binary_expression** `iLen >= _MAX_FNAME`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L111) **if_statement** `if(iLen >= _MAX_FNAME)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L113) **call_expression** `strncpy(strDst,strName,iLen)`


### SFileSystem::SearchDir — [L116–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L116-L130)

`BOOL SFileSystem::SearchDir(const char* strName,SFileHandle* pFH)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L118) **for_statement** `for( ; ; )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L120) **call_expression** `fread(&pFH->m_FileContext,sizeof(FILECONTEXT),1,m_pFile)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L120) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L122) **call_expression** `stricmp(strName,pFH->m_FileContext.strName)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L122) **if_statement** `if(!stricmp(strName,pFH->m_FileContext.strName))`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L122) **return_statement** `return TRUE;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L122) **unary_expression** `!stricmp(strName,pFH->m_FileContext.strName)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L124) **assignment_expression** `pFH->m_FileContext.strName[0] = "<string>"`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L126) **if_statement** `if(!pFH->m_FileContext.lNext)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L126) **return_statement** `return FALSE;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L126) **unary_expression** `!pFH->m_FileContext.lNext`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L128) **call_expression** `fseek(m_pFile,pFH->m_FileContext.lNext,SEEK_SET)`


### SFileSystem::OptimizeDir — [L132–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L132-L180)

`BOOL SFileSystem::OptimizeDir(SFileSystem* pFS,const char* strName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **binary_expression** `!ChangeDir(strName) \|\| !pFS->AddDir(strName)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **binary_expression** `!ChangeDir(strName) \|\| !pFS->AddDir(strName) \|\| !pFS->ChangeDir(strName)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **call_expression** `ChangeDir(strName)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **call_expression** `pFS->AddDir(strName)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **call_expression** `pFS->ChangeDir(strName)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **if_statement** `if(!ChangeDir(strName) \|\| !pFS->AddDir(strName) \|\| !pFS->ChangeDir(strName))`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **return_statement** `return FALSE;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **unary_expression** `!ChangeDir(strName)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **unary_expression** `!pFS->AddDir(strName)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134) **unary_expression** `!pFS->ChangeDir(strName)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L137) **binary_expression** `i<m_FileHandleList.size()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L137) **call_expression** `m_FileHandleList.size()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L137) **for_statement** `for(unsigned int i=0;i<m_FileHandleList.size();i++)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L137) **init_declarator** `i=0`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L137) **update_expression** `i++`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L139) **assignment_expression** `it = m_FileHandleList.begin()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L139) **call_expression** `m_FileHandleList.begin()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L140) **binary_expression** `j<i`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L140) **for_statement** `for(unsigned int j=0;j<i;j++)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L140) **init_declarator** `j=0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L140) **update_expression** `++it`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L140) **update_expression** `j++`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L142) **binary_expression** `(*it)->m_FileContext.iType == FT_FILE`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L142) **if_statement** `if((*it)->m_FileContext.iType == FT_FILE)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L144) **call_expression** `OpenFileForOptimize((*it)->m_FileContext.strName)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L144) **init_declarator** `* pFH = OpenFileForOptimize((*it)->m_FileContext.strName)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L145) **continue_statement** `continue;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L145) **if_statement** `if(!pFH->m_lSize)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L145) **unary_expression** `!pFH->m_lSize`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L147) **init_declarator** `* pData = new BYTE[pFH->m_lSize]`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L147) **new_expression** `new BYTE[pFH->m_lSize]`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L148) **call_expression** `pFH->Read(pData,pFH->m_lSize)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L148) **if_statement** `if(!pFH->Read(pData,pFH->m_lSize))`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L148) **unary_expression** `!pFH->Read(pData,pFH->m_lSize)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L150) **delete_expression** `delete[] pData`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L151) **call_expression** `CloseFile(pFH)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L152) **return_statement** `return FALSE;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L155) **call_expression** `CloseFile(pFH)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L157) **call_expression** `pFS->AddFileForOptimize((*it)->m_FileContext.strName,pData,(*it)->m_FileContext.lCompressSize,(*it)->m_FileContext.lUncompressSize)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L157) **if_statement** `if(!pFS->AddFileForOptimize((*it)->m_FileContext.strName,pData,(*it)->m_FileContext.lCompressSize,(*it)->m_FileContext.lUncompressSize))`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L157) **unary_expression** `!pFS->AddFileForOptimize((*it)->m_FileContext.strName,pData,(*it)->m_FileContext.lCompressSize,(*it)->m_FileContext.lUncompressSize)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L159) **delete_expression** `delete[] pData`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L160) **return_statement** `return FALSE;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L163) **delete_expression** `delete[] pData`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L165) **binary_expression** `(*it)->m_FileContext.iType == FT_DIR`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L165) **if_statement** `if((*it)->m_FileContext.iType == FT_DIR)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L167) **binary_expression** `strcmp((*it)->m_FileContext.strName,"<string>") && strcmp((*it)->m_FileContext.strName,"<string>")`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L167) **call_expression** `strcmp((*it)->m_FileContext.strName,"<string>")`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L167) **if_statement** `if(strcmp((*it)->m_FileContext.strName,"<string>") && strcmp((*it)->m_FileContext.strName,"<string>"))`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L170) **call_expression** `StringCchCopy(strTemp,_MAX_FNAME,(*it)->m_FileContext.strName)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L171) **call_expression** `OptimizeDir(pFS,strTemp)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L171) **if_statement** `if(!OptimizeDir(pFS,strTemp))`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L171) **return_statement** `return FALSE;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L171) **unary_expression** `!OptimizeDir(pFS,strTemp)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L176) **call_expression** `ChangeDir("<string>")`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L177) **call_expression** `pFS->ChangeDir("<string>")`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L179) **return_statement** `return TRUE;`


### SFileSystem::CloseFileSystem — [L182–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L182-L201)

`void SFileSystem::CloseFileSystem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L184) **if_statement** `if(m_pFile)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L186) **call_expression** `fclose(m_pFile)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L187) **assignment_expression** `m_pFile = NULL`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L190) **binary_expression** `it!=m_FileHandleList.end()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L190) **call_expression** `m_FileHandleList.begin()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L190) **call_expression** `m_FileHandleList.end()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L190) **delete_expression** `delete *it`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L190) **for_statement** `for(SFileHandleList_i it=m_FileHandleList.begin();it!=m_FileHandleList.end();++it)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L190) **init_declarator** `it=m_FileHandleList.begin()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L190) **update_expression** `++it`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L191) **call_expression** `m_FileHandleList.clear()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L198) **call_expression** `CloseFile(&m_HandleList)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L200) **assignment_expression** `m_strCurDir[0] = "<string>"`


### SFileSystem::OpenFileSystem — [L203–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L203-L222)

`BOOL SFileSystem::OpenFileSystem(const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L205) **call_expression** `CloseFileSystem()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L207) **assignment_expression** `m_pFile = fopen(strPath,"<string>")`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L207) **call_expression** `fopen(strPath,"<string>")`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L208) **if_statement** `if(!m_pFile)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L208) **return_statement** `return FALSE;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L208) **unary_expression** `!m_pFile`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L211) **binary_expression** `strlen(FS_HEADER_STR)+1`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L211) **call_expression** `fread(strHeader,strlen(FS_HEADER_STR)+1,1,m_pFile)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L211) **call_expression** `strlen(FS_HEADER_STR)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L212) **call_expression** `strcmp(strHeader,FS_HEADER_STR)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L212) **if_statement** `if(strcmp(strHeader,FS_HEADER_STR))`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L214) **call_expression** `fclose(m_pFile)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L215) **assignment_expression** `m_pFile = NULL`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L216) **return_statement** `return FALSE;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L219) **call_expression** `ChangeDir("<string>")`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L221) **return_statement** `return TRUE;`


### SFileSystem::NewFileSystem — [L224–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L224-L244)

`BOOL SFileSystem::NewFileSystem(const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L226) **call_expression** `fopen(strPath,"<string>")`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L226) **init_declarator** `* fp = fopen(strPath,"<string>")`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L227) **if_statement** `if(!fp)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L227) **return_statement** `return FALSE;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L227) **unary_expression** `!fp`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L230) **call_expression** `SecureZeroMemory(&FileContext,sizeof(FILECONTEXT))`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L230) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L231) **assignment_expression** `FileContext.iType = FT_DIR`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L232) **call_expression** `StringCchCopy(FileContext.strName,_MAX_FNAME,"<string>")`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L233) **assignment_expression** `FileContext.lCompressSize = 0`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L234) **assignment_expression** `FileContext.lUncompressSize = 0`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L235) **assignment_expression** `FileContext.lSub = (long)strlen(FS_HEADER_STR)+1`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L235) **binary_expression** `(long)strlen(FS_HEADER_STR)+1`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L235) **call_expression** `strlen(FS_HEADER_STR)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L235) **cast_expression** `(long)strlen(FS_HEADER_STR)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L236) **assignment_expression** `FileContext.lNext = 0`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L238) **binary_expression** `strlen(FS_HEADER_STR)+1`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L238) **call_expression** `fwrite(FS_HEADER_STR,strlen(FS_HEADER_STR)+1,1,fp)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L238) **call_expression** `strlen(FS_HEADER_STR)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L239) **call_expression** `fwrite(&FileContext,sizeof(FILECONTEXT),1,fp)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L239) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L241) **call_expression** `fclose(fp)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L243) **return_statement** `return TRUE;`


### SFileSystem::OptimizeFileSystem — [L246–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L246-L302)

`BOOL SFileSystem::OptimizeFileSystem(const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L248) **if_statement** `if(!m_pFile)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L248) **return_statement** `return FALSE;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L248) **unary_expression** `!m_pFile`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251) **binary_expression** `!FileSystem.NewFileSystem(strPath) \|\| !FileSystem.OpenFileSystem(strPath)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251) **call_expression** `FileSystem.NewFileSystem(strPath)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251) **call_expression** `FileSystem.OpenFileSystem(strPath)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251) **if_statement** `if(!FileSystem.NewFileSystem(strPath) \|\| !FileSystem.OpenFileSystem(strPath))`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251) **return_statement** `return FALSE;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251) **unary_expression** `!FileSystem.NewFileSystem(strPath)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251) **unary_expression** `!FileSystem.OpenFileSystem(strPath)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L254) **call_expression** `StringCchCopy(strOldPath,_MAX_PATH,m_strCurDir)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L256) **call_expression** `ChangeDir("<string>")`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L259) **binary_expression** `i<m_FileHandleList.size()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L259) **call_expression** `m_FileHandleList.size()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L259) **for_statement** `for(unsigned int i=0;i<m_FileHandleList.size();i++)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L259) **init_declarator** `i=0`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L259) **update_expression** `i++`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L261) **assignment_expression** `it = m_FileHandleList.begin()`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L261) **call_expression** `m_FileHandleList.begin()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L262) **binary_expression** `j<i`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L262) **for_statement** `for(unsigned int j=0;j<i;j++)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L262) **init_declarator** `j=0`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L262) **update_expression** `++it`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L262) **update_expression** `j++`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L264) **binary_expression** `(*it)->m_FileContext.iType == FT_DIR`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L264) **if_statement** `if((*it)->m_FileContext.iType == FT_DIR)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L266) **binary_expression** `strcmp((*it)->m_FileContext.strName,"<string>") && strcmp((*it)->m_FileContext.strName,"<string>")`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L266) **call_expression** `strcmp((*it)->m_FileContext.strName,"<string>")`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L266) **if_statement** `if(strcmp((*it)->m_FileContext.strName,"<string>") && strcmp((*it)->m_FileContext.strName,"<string>"))`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L269) **call_expression** `StringCchCopy(strTemp,_MAX_FNAME,(*it)->m_FileContext.strName)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L270) **call_expression** `OptimizeDir(&FileSystem,strTemp)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L270) **if_statement** `if(!OptimizeDir(&FileSystem,strTemp))`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L270) **return_statement** `return FALSE;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L270) **unary_expression** `!OptimizeDir(&FileSystem,strTemp)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L273) **binary_expression** `(*it)->m_FileContext.iType == FT_FILE`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L273) **if_statement** `if((*it)->m_FileContext.iType == FT_FILE)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L275) **call_expression** `OpenFileForOptimize((*it)->m_FileContext.strName)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L275) **init_declarator** `* pFH = OpenFileForOptimize((*it)->m_FileContext.strName)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L276) **continue_statement** `continue;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L276) **if_statement** `if(!pFH->m_lSize)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L276) **unary_expression** `!pFH->m_lSize`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L278) **init_declarator** `* pData = new BYTE[pFH->m_lSize]`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L278) **new_expression** `new BYTE[pFH->m_lSize]`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L279) **call_expression** `pFH->Read(pData,pFH->m_lSize)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L279) **if_statement** `if(!pFH->Read(pData,pFH->m_lSize))`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L279) **unary_expression** `!pFH->Read(pData,pFH->m_lSize)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L281) **delete_expression** `delete[] pData`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L282) **call_expression** `CloseFile(pFH)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L283) **return_statement** `return FALSE;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L286) **call_expression** `CloseFile(pFH)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L288) **call_expression** `FileSystem.AddFileForOptimize((*it)->m_FileContext.strName,pData,(*it)->m_FileContext.lCompressSize,(*it)->m_FileContext.lUncompressSize)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L288) **if_statement** `if(!FileSystem.AddFileForOptimize((*it)->m_FileContext.strName,pData,(*it)->m_FileContext.lCompressSize,(*it)->m_FileContext.lUncompressSize))`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L288) **unary_expression** `!FileSystem.AddFileForOptimize((*it)->m_FileContext.strName,pData,(*it)->m_FileContext.lCompressSize,(*it)->m_FileContext.lUncompressSize)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L290) **delete_expression** `delete[] pData`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L291) **return_statement** `return FALSE;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L294) **delete_expression** `delete[] pData`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L298) **call_expression** `FileSystem.CloseFileSystem()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L299) **call_expression** `ChangeDir(strOldPath)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L301) **return_statement** `return TRUE;`


### SFileSystem::CloseFile — [L304–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L304-L320)

`void SFileSystem::CloseFile(SFileHandle* pFH)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L306) **if_statement** `if(!m_pFile)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L306) **return_statement** `return;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L306) **unary_expression** `!m_pFile`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L308) **call_expression** `SecureZeroMemory(&pFH->m_FileContext,sizeof(FILECONTEXT))`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L308) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L310) **if_statement** `if(pFH->m_pData)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L312) **delete_expression** `delete[] pFH->m_pData`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L313) **assignment_expression** `pFH->m_pData = NULL`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L315) **assignment_expression** `pFH->m_lSrtPos = 0`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L317) **assignment_expression** `pFH->m_pData = NULL`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L318) **assignment_expression** `pFH->m_lSize = 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L319) **assignment_expression** `pFH->m_lCurPos = 0`


### SFileSystem::OpenFile — [L322–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L322-L398)

`SFileHandle* SFileSystem::OpenFile(const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L324) **if_statement** `if(!m_pFile)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L324) **return_statement** `return NULL;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L324) **unary_expression** `!m_pFile`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L327) **call_expression** `StringCchCopy(strOldPath,_MAX_PATH,m_strCurDir)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L330) **call_expression** `GetPathOnly(strCurPath,strPath)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L332) **call_expression** `ChangeDir(strCurPath)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L332) **if_statement** `if(strCurPath[0])`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L335) **call_expression** `GetNameOnly(strName,strPath)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L338) **assignment_expression** `it=m_FileHandleList.begin()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L338) **binary_expression** `it!=m_FileHandleList.end()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L338) **call_expression** `m_FileHandleList.begin()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L338) **call_expression** `m_FileHandleList.end()`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L338) **for_statement** `for(it=m_FileHandleList.begin();it!=m_FileHandleList.end();++it)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L338) **update_expression** `++it`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L340) **binary_expression** `(*it)->m_FileContext.iType == FT_FILE`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L340) **if_statement** `if((*it)->m_FileContext.iType == FT_FILE)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L342) **break_statement** `break;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L342) **call_expression** `stricmp(strName,(*it)->m_FileContext.strName)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L342) **if_statement** `if(!stricmp(strName,(*it)->m_FileContext.strName))`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L342) **unary_expression** `!stricmp(strName,(*it)->m_FileContext.strName)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L345) **binary_expression** `it == m_FileHandleList.end()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L345) **call_expression** `m_FileHandleList.end()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L345) **if_statement** `if(it == m_FileHandleList.end())`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L345) **return_statement** `return NULL;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L358) **binary_expression** `(*it)->m_lSrtPos+sizeof(FILECONTEXT)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L358) **call_expression** `fseek(m_pFile,(*it)->m_lSrtPos+sizeof(FILECONTEXT),SEEK_SET)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L358) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L360) **init_declarator** `lSrcSize = (*it)->m_FileContext.lCompressSize`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L361) **init_declarator** `* pSrcData = new BYTE[lSrcSize]`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L361) **new_expression** `new BYTE[lSrcSize]`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L362) **call_expression** `fread(pSrcData,lSrcSize,1,m_pFile)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L364) **init_declarator** `lDstSize = (*it)->m_FileContext.lUncompressSize`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L365) **init_declarator** `* pDstData = new BYTE[lDstSize]`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L365) **new_expression** `new BYTE[lDstSize]`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L366) **binary_expression** `uncompress(pDstData,(uLongf*)&lDstSize,pSrcData,lSrcSize) != Z_OK`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L366) **call_expression** `uncompress(pDstData,(uLongf*)&lDstSize,pSrcData,lSrcSize)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L366) **cast_expression** `(uLongf*)&lDstSize`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L366) **if_statement** `if(uncompress(pDstData,(uLongf*)&lDstSize,pSrcData,lSrcSize) != Z_OK)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L368) **delete_expression** `delete[] pSrcData`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L369) **delete_expression** `delete[] pDstData`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L370) **return_statement** `return NULL;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L373) **delete_expression** `delete[] pSrcData`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L385) **assignment_expression** `m_HandleList.m_FileContext.iType = (*it)->m_FileContext.iType`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L386) **call_expression** `StringCchCopy(m_HandleList.m_FileContext.strName,_MAX_FNAME,(*it)->m_FileContext.strName)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L387) **assignment_expression** `m_HandleList.m_FileContext.lCompressSize = lSrcSize`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L388) **assignment_expression** `m_HandleList.m_FileContext.lUncompressSize = lDstSize`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L389) **assignment_expression** `m_HandleList.m_FileContext.lSub = 0`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L390) **assignment_expression** `m_HandleList.m_FileContext.lNext = 0`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L391) **assignment_expression** `m_HandleList.m_pData = pDstData`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L392) **assignment_expression** `m_HandleList.m_lSize = lDstSize`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L393) **assignment_expression** `m_HandleList.m_lCurPos = 0`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L395) **call_expression** `ChangeDir(strOldPath)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L395) **if_statement** `if(strCurPath[0])`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L397) **return_statement** `return &m_HandleList;`


### SFileSystem::OpenFileForOptimize — [L400–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L400-L465)

`SFileHandle* SFileSystem::OpenFileForOptimize(const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L402) **if_statement** `if(!m_pFile)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L402) **return_statement** `return NULL;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L402) **unary_expression** `!m_pFile`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L405) **call_expression** `StringCchCopy(strOldPath,_MAX_PATH,m_strCurDir)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L408) **call_expression** `GetPathOnly(strCurPath,strPath)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L410) **call_expression** `ChangeDir(strCurPath)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L410) **if_statement** `if(strCurPath[0])`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L413) **call_expression** `GetNameOnly(strName,strPath)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L416) **assignment_expression** `it=m_FileHandleList.begin()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L416) **binary_expression** `it!=m_FileHandleList.end()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L416) **call_expression** `m_FileHandleList.begin()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L416) **call_expression** `m_FileHandleList.end()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L416) **for_statement** `for(it=m_FileHandleList.begin();it!=m_FileHandleList.end();++it)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L416) **update_expression** `++it`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L418) **binary_expression** `(*it)->m_FileContext.iType == FT_FILE`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L418) **if_statement** `if((*it)->m_FileContext.iType == FT_FILE)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L420) **break_statement** `break;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L420) **call_expression** `stricmp(strName,(*it)->m_FileContext.strName)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L420) **if_statement** `if(!stricmp(strName,(*it)->m_FileContext.strName))`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L420) **unary_expression** `!stricmp(strName,(*it)->m_FileContext.strName)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L423) **binary_expression** `it == m_FileHandleList.end()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L423) **call_expression** `m_FileHandleList.end()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L423) **if_statement** `if(it == m_FileHandleList.end())`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L423) **return_statement** `return NULL;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L436) **binary_expression** `(*it)->m_lSrtPos+sizeof(FILECONTEXT)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L436) **call_expression** `fseek(m_pFile,(*it)->m_lSrtPos+sizeof(FILECONTEXT),SEEK_SET)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L436) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L438) **init_declarator** `lSize = (*it)->m_FileContext.lCompressSize`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L439) **init_declarator** `* pData = new BYTE[lSize]`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L439) **new_expression** `new BYTE[lSize]`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L440) **call_expression** `fread(pData,lSize,1,m_pFile)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L452) **assignment_expression** `m_HandleList.m_FileContext.iType = (*it)->m_FileContext.iType`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L453) **call_expression** `StringCchCopy(m_HandleList.m_FileContext.strName,_MAX_FNAME,(*it)->m_FileContext.strName)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L454) **assignment_expression** `m_HandleList.m_FileContext.lCompressSize = lSize`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L455) **assignment_expression** `m_HandleList.m_FileContext.lUncompressSize = (*it)->m_FileContext.lUncompressSize`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L456) **assignment_expression** `m_HandleList.m_FileContext.lSub = 0`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L457) **assignment_expression** `m_HandleList.m_FileContext.lNext = 0`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L458) **assignment_expression** `m_HandleList.m_pData = pData`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L459) **assignment_expression** `m_HandleList.m_lSize = lSize`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L460) **assignment_expression** `m_HandleList.m_lCurPos = 0`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L462) **call_expression** `ChangeDir(strOldPath)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L462) **if_statement** `if(strCurPath[0])`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L464) **return_statement** `return &m_HandleList;`


### SFileSystem::AddDir — [L467–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L467-L504)

`BOOL SFileSystem::AddDir(const char* strName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L469) **if_statement** `if(!m_pFile)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L469) **return_statement** `return FALSE;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L469) **unary_expression** `!m_pFile`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L472) **call_expression** `SecureZeroMemory(&FileContext,sizeof(FILECONTEXT))`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L472) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L474) **assignment_expression** `FileContext.iType = FT_DIR`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L475) **call_expression** `GetSafeName(FileContext.strName,strName)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L476) **call_expression** `CheckNameExist(FileContext.strName)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L476) **if_statement** `if(CheckNameExist(FileContext.strName))`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L476) **return_statement** `return FALSE;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L478) **call_expression** `fseek(m_pFile,0,SEEK_END)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L479) **call_expression** `ftell(m_pFile)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L479) **init_declarator** `lNext = ftell(m_pFile)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L481) **assignment_expression** `FileContext.lSub = ftell(m_pFile)+sizeof(FILECONTEXT)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L481) **binary_expression** `ftell(m_pFile)+sizeof(FILECONTEXT)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L481) **call_expression** `ftell(m_pFile)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L481) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L482) **call_expression** `fwrite(&FileContext,sizeof(FILECONTEXT),1,m_pFile)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L482) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L484) **call_expression** `SecureZeroMemory(FileContext.strName,_MAX_FNAME)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L485) **call_expression** `StringCchCopy(FileContext.strName,_MAX_FNAME,"<string>")`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L486) **assignment_expression** `FileContext.lNext = ftell(m_pFile)+sizeof(FILECONTEXT)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L486) **binary_expression** `ftell(m_pFile)+sizeof(FILECONTEXT)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L486) **call_expression** `ftell(m_pFile)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L486) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L487) **call_expression** `fwrite(&FileContext,sizeof(FILECONTEXT),1,m_pFile)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L487) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L489) **call_expression** `SecureZeroMemory(FileContext.strName,_MAX_FNAME)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L490) **call_expression** `StringCchCopy(FileContext.strName,_MAX_FNAME,"<string>")`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L491) **call_expression** `m_FileHandleList.front()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L491) **init_declarator** `* pFFH = m_FileHandleList.front()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L492) **assignment_expression** `FileContext.lSub = pFFH->m_lSrtPos`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L493) **assignment_expression** `FileContext.lNext = 0`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L494) **call_expression** `fwrite(&FileContext,sizeof(FILECONTEXT),1,m_pFile)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L494) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L496) **call_expression** `m_FileHandleList.back()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L496) **init_declarator** `* pBFH = m_FileHandleList.back()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L497) **call_expression** `fseek(m_pFile,pBFH->m_lSrtPos,SEEK_SET)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L498) **call_expression** `fseek(m_pFile,FC_OFFSET_NEXT,SEEK_CUR)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L499) **call_expression** `fwrite(&lNext,sizeof(long),1,m_pFile)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L499) **sizeof_expression** `sizeof(long)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L501) **call_expression** `ChangeDir("<string>")`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L501) **if_statement** `if(!ChangeDir("<string>"))`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L501) **return_statement** `return FALSE;`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L501) **unary_expression** `!ChangeDir("<string>")`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L503) **return_statement** `return TRUE;`


### SFileSystem::AddFile — [L506–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L506-L538)

`BOOL SFileSystem::AddFile(const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L508) **if_statement** `if(!m_pFile)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L508) **return_statement** `return FALSE;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L508) **unary_expression** `!m_pFile`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L510) **call_expression** `fopen(strPath,"<string>")`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L510) **init_declarator** `* fp = fopen(strPath,"<string>")`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L511) **if_statement** `if(!fp)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L511) **return_statement** `return FALSE;`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L511) **unary_expression** `!fp`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L513) **call_expression** `fseek(fp,0,SEEK_END)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L514) **call_expression** `ftell(fp)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L514) **init_declarator** `lSize = ftell(fp)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L515) **if_statement** `if(!lSize)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L515) **unary_expression** `!lSize`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L517) **call_expression** `fclose(fp)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L518) **return_statement** `return TRUE;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L521) **call_expression** `fseek(fp,0,SEEK_SET)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L522) **init_declarator** `* pData = new BYTE[lSize]`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L522) **new_expression** `new BYTE[lSize]`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L523) **call_expression** `fread(pData,lSize,1,fp)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L525) **call_expression** `fclose(fp)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L528) **call_expression** `GetNameOnly(strName,strPath)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L529) **call_expression** `AddFile(strName,pData,lSize)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L529) **if_statement** `if(!AddFile(strName,pData,lSize))`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L529) **unary_expression** `!AddFile(strName,pData,lSize)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L531) **delete_expression** `delete[] pData`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L532) **return_statement** `return FALSE;`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L535) **delete_expression** `delete[] pData`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L537) **return_statement** `return TRUE;`


### SFileSystem::AddFile — [L540–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L540-L589)

`BOOL SFileSystem::AddFile(const char* strName,BYTE* pData,long lSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L542) **if_statement** `if(!m_pFile)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L542) **return_statement** `return FALSE;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L542) **unary_expression** `!m_pFile`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L544) **binary_expression** `lSize <= 0`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L544) **if_statement** `if(lSize <= 0)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L544) **return_statement** `return TRUE;`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L546) **binary_expression** `(lSize+12)/1000`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L546) **binary_expression** `lSize+12`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L546) **binary_expression** `lSize+12+max(1,(lSize+12)/1000)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L546) **call_expression** `max(1,(lSize+12)/1000)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L546) **init_declarator** `lDstSize = lSize+12+max(1,(lSize+12)/1000)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L547) **init_declarator** `* pDstData = new BYTE[lDstSize]`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L547) **new_expression** `new BYTE[lDstSize]`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L548) **binary_expression** `compress(pDstData,(uLongf*)&lDstSize,pData,lSize) != Z_OK`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L548) **call_expression** `compress(pDstData,(uLongf*)&lDstSize,pData,lSize)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L548) **cast_expression** `(uLongf*)&lDstSize`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L548) **if_statement** `if(compress(pDstData,(uLongf*)&lDstSize,pData,lSize) != Z_OK)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L550) **delete_expression** `delete[] pDstData`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L551) **return_statement** `return FALSE;`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L555) **call_expression** `SecureZeroMemory(&FileContext,sizeof(FILECONTEXT))`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L555) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L557) **assignment_expression** `FileContext.iType = FT_FILE`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L558) **call_expression** `GetNameOnly(FileContext.strName,strName)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L559) **call_expression** `CheckNameExist(FileContext.strName)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L559) **if_statement** `if(CheckNameExist(FileContext.strName))`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L561) **delete_expression** `delete[] pDstData`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L562) **return_statement** `return FALSE;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L565) **assignment_expression** `FileContext.lCompressSize = lDstSize`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L566) **assignment_expression** `FileContext.lUncompressSize = lSize`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L568) **call_expression** `fseek(m_pFile,0,SEEK_END)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L569) **call_expression** `ftell(m_pFile)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L569) **init_declarator** `lNext = ftell(m_pFile)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L571) **call_expression** `fwrite(&FileContext,sizeof(FILECONTEXT),1,m_pFile)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L571) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L572) **call_expression** `fwrite(pDstData,lDstSize,1,m_pFile)`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L574) **delete_expression** `delete[] pDstData`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L576) **call_expression** `m_FileHandleList.back()`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L576) **init_declarator** `* pBFH = m_FileHandleList.back()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L577) **assignment_expression** `pBFH->m_FileContext.lNext = lNext`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L578) **call_expression** `fseek(m_pFile,pBFH->m_lSrtPos,SEEK_SET)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L579) **call_expression** `fseek(m_pFile,FC_OFFSET_NEXT,SEEK_CUR)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L580) **call_expression** `fwrite(&lNext,sizeof(lNext),1,m_pFile)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L580) **sizeof_expression** `sizeof(lNext)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L582) **init_declarator** `* pFH = new SFileHandle`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L582) **new_expression** `new SFileHandle`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L583) **assignment_expression** `*pFH->GetFileContext() = FileContext`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L583) **call_expression** `pFH->GetFileContext()`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L584) **assignment_expression** `pFH->m_lSrtPos = lNext`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L585) **assignment_expression** `pFH->m_lCurPos = 0`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L586) **call_expression** `m_FileHandleList.push_back(pFH)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L588) **return_statement** `return TRUE;`


### SFileSystem::AddFileForOptimize — [L591–626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L591-L626)

`BOOL SFileSystem::AddFileForOptimize(const char* strName,BYTE* pData,long lCompressSize,long lUncompressSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L593) **if_statement** `if(!m_pFile)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L593) **return_statement** `return FALSE;`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L593) **unary_expression** `!m_pFile`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L595) **binary_expression** `lCompressSize <= 0`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L595) **if_statement** `if(lCompressSize <= 0)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L595) **return_statement** `return TRUE;`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L598) **call_expression** `SecureZeroMemory(&FileContext,sizeof(FILECONTEXT))`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L598) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L600) **assignment_expression** `FileContext.iType = FT_FILE`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L601) **call_expression** `GetNameOnly(FileContext.strName,strName)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L602) **call_expression** `CheckNameExist(FileContext.strName)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L602) **if_statement** `if(CheckNameExist(FileContext.strName))`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L602) **return_statement** `return FALSE;`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L604) **assignment_expression** `FileContext.lCompressSize = lCompressSize`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L605) **assignment_expression** `FileContext.lUncompressSize = lUncompressSize`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L607) **call_expression** `fseek(m_pFile,0,SEEK_END)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L608) **call_expression** `ftell(m_pFile)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L608) **init_declarator** `lNext = ftell(m_pFile)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L610) **call_expression** `fwrite(&FileContext,sizeof(FILECONTEXT),1,m_pFile)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L610) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L611) **call_expression** `fwrite(pData,lCompressSize,1,m_pFile)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L613) **call_expression** `m_FileHandleList.back()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L613) **init_declarator** `* pBFH = m_FileHandleList.back()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L614) **assignment_expression** `pBFH->m_FileContext.lNext = lNext`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L615) **call_expression** `fseek(m_pFile,pBFH->m_lSrtPos,SEEK_SET)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L616) **call_expression** `fseek(m_pFile,FC_OFFSET_NEXT,SEEK_CUR)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L617) **call_expression** `fwrite(&lNext,sizeof(lNext),1,m_pFile)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L617) **sizeof_expression** `sizeof(lNext)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L619) **init_declarator** `* pFH = new SFileHandle`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L619) **new_expression** `new SFileHandle`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L620) **assignment_expression** `*pFH->GetFileContext() = FileContext`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L620) **call_expression** `pFH->GetFileContext()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L621) **assignment_expression** `pFH->m_lSrtPos = lNext`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L622) **assignment_expression** `pFH->m_lCurPos = 0`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L623) **call_expression** `m_FileHandleList.push_back(pFH)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L625) **return_statement** `return TRUE;`


### SFileSystem::Remove — [L628–654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L628-L654)

`BOOL SFileSystem::Remove(const char* strName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L630) **if_statement** `if(!m_pFile)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L630) **return_statement** `return FALSE;`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L630) **unary_expression** `!m_pFile`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L632) **binary_expression** `!strcmp(strName,"<string>") \|\| !strcmp(strName,"<string>")`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L632) **call_expression** `strcmp(strName,"<string>")`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L632) **if_statement** `if(!strcmp(strName,"<string>") \|\| !strcmp(strName,"<string>"))`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L632) **return_statement** `return FALSE;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L632) **unary_expression** `!strcmp(strName,"<string>")`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L634) **binary_expression** `it!=m_FileHandleList.end()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L634) **call_expression** `m_FileHandleList.begin()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L634) **call_expression** `m_FileHandleList.end()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L634) **for_statement** `for(SFileHandleList_i it=m_FileHandleList.begin();it!=m_FileHandleList.end();++it)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L634) **init_declarator** `it=m_FileHandleList.begin()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L634) **update_expression** `++it`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L636) **call_expression** `stricmp(strName,(*it)->m_FileContext.strName)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L636) **if_statement** `if(!stricmp(strName,(*it)->m_FileContext.strName))`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L636) **unary_expression** `!stricmp(strName,(*it)->m_FileContext.strName)`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L638) **init_declarator** `lNext = (*it)->m_FileContext.lNext`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L640) **update_expression** `--it`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L641) **assignment_expression** `(*it)->m_FileContext.lNext = lNext`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L642) **call_expression** `fseek(m_pFile,(*it)->m_lSrtPos,SEEK_SET)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L643) **call_expression** `fseek(m_pFile,FC_OFFSET_NEXT,SEEK_CUR)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L644) **call_expression** `fwrite(&lNext,sizeof(long),1,m_pFile)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L644) **sizeof_expression** `sizeof(long)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L646) **update_expression** `++it`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L647) **delete_expression** `delete (*it)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L648) **call_expression** `m_FileHandleList.erase(it)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L649) **break_statement** `break;`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L653) **return_statement** `return TRUE;`


### SFileSystem::Rename — [L656–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L656-L680)

`BOOL SFileSystem::Rename(const char* strName,const char* strRename)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L658) **if_statement** `if(!m_pFile)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L658) **return_statement** `return FALSE;`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L658) **unary_expression** `!m_pFile`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L660) **call_expression** `CheckNameExist(strRename)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L660) **if_statement** `if(CheckNameExist(strRename))`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L660) **return_statement** `return FALSE;`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L661) **call_expression** `stricmp(strName,strRename)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L661) **if_statement** `if(!stricmp(strName,strRename))`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L661) **return_statement** `return TRUE;`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L661) **unary_expression** `!stricmp(strName,strRename)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L662) **binary_expression** `!strcmp(strName,"<string>") \|\| !strcmp(strName,"<string>")`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L662) **call_expression** `strcmp(strName,"<string>")`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L662) **if_statement** `if(!strcmp(strName,"<string>") \|\| !strcmp(strName,"<string>"))`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L662) **return_statement** `return FALSE;`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L662) **unary_expression** `!strcmp(strName,"<string>")`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L664) **binary_expression** `it!=m_FileHandleList.end()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L664) **call_expression** `m_FileHandleList.begin()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L664) **call_expression** `m_FileHandleList.end()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L664) **for_statement** `for(SFileHandleList_i it=m_FileHandleList.begin();it!=m_FileHandleList.end();++it)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L664) **init_declarator** `it=m_FileHandleList.begin()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L664) **update_expression** `++it`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L666) **call_expression** `stricmp(strName,(*it)->m_FileContext.strName)`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L666) **if_statement** `if(!stricmp(strName,(*it)->m_FileContext.strName))`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L666) **unary_expression** `!stricmp(strName,(*it)->m_FileContext.strName)`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L668) **call_expression** `GetSafeName((*it)->m_FileContext.strName,strRename)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L670) **call_expression** `ftell(m_pFile)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L670) **init_declarator** `lPos = ftell(m_pFile)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L671) **binary_expression** `(*it)->m_lSrtPos+FC_OFFSET_NAME`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L671) **call_expression** `fseek(m_pFile,(*it)->m_lSrtPos+FC_OFFSET_NAME,SEEK_SET)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L672) **call_expression** `fwrite((*it)->m_FileContext.strName,_MAX_FNAME,1,m_pFile)`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L673) **call_expression** `fseek(m_pFile,lPos,SEEK_SET)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L675) **return_statement** `return TRUE;`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L679) **return_statement** `return FALSE;`


### SFileSystem::ChangeDir — [L682–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L682-L738)

`BOOL SFileSystem::ChangeDir(const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L684) **if_statement** `if(!m_pFile)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L684) **return_statement** `return FALSE;`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L684) **unary_expression** `!m_pFile`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L686) **binary_expression** `!strPath \|\| !strlen(strPath)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L686) **call_expression** `strlen(strPath)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L686) **if_statement** `if(!strPath \|\| !strlen(strPath))`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L686) **return_statement** `return TRUE;`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L686) **unary_expression** `!strPath`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L686) **unary_expression** `!strlen(strPath)`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L688) **call_expression** `ftell(m_pFile)`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L688) **init_declarator** `lPos = ftell(m_pFile)`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L690) **call_expression** `m_FileHandleList.size()`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L690) **if_statement** `if(m_FileHandleList.size())`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L692) **call_expression** `m_FileHandleList.front()`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L692) **init_declarator** `* pFFH = m_FileHandleList.front()`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L693) **call_expression** `fseek(m_pFile,pFFH->m_lSrtPos,SEEK_SET)`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L697) **call_expression** `StringCchCopy(strTemp,_MAX_PATH,strPath)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L699) **binary_expression** `strTemp[0] == "<string>"`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L699) **if_statement** `if(strTemp[0] == "<string>")`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L701) **binary_expression** `(long)strlen(FS_HEADER_STR)+1`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L701) **call_expression** `fseek(m_pFile,(long)strlen(FS_HEADER_STR)+1,SEEK_SET)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L701) **call_expression** `strlen(FS_HEADER_STR)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L701) **cast_expression** `(long)strlen(FS_HEADER_STR)`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L702) **call_expression** `StringCchCopy(m_strCurDir,_MAX_PATH,"<string>")`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L707) **assignment_expression** `pTok=strtok(NULL,"<string>")`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L707) **assignment_expression** `pTok=strtok(strTemp,"<string>")`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L707) **call_expression** `strtok(NULL,"<string>")`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L707) **call_expression** `strtok(strTemp,"<string>")`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L707) **for_statement** `for(pTok=strtok(strTemp,"<string>");pTok;pTok=strtok(NULL,"<string>"))`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L709) **call_expression** `SearchDir(pTok,&FH)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L709) **if_statement** `if(!SearchDir(pTok,&FH))`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L709) **unary_expression** `!SearchDir(pTok,&FH)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L711) **call_expression** `fseek(m_pFile,lPos,SEEK_SET)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L712) **return_statement** `return FALSE;`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L715) **call_expression** `fseek(m_pFile,FH.m_FileContext.lSub,SEEK_SET)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L716) **call_expression** `SetCurDir(pTok)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L719) **binary_expression** `it!=m_FileHandleList.end()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L719) **call_expression** `m_FileHandleList.begin()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L719) **call_expression** `m_FileHandleList.end()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L719) **delete_expression** `delete *it`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L719) **for_statement** `for(SFileHandleList_i it=m_FileHandleList.begin();it!=m_FileHandleList.end();++it)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L719) **init_declarator** `it=m_FileHandleList.begin()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L719) **update_expression** `++it`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L720) **call_expression** `m_FileHandleList.clear()`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L722) **assignment_expression** `lPos = ftell(m_pFile)`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L722) **call_expression** `ftell(m_pFile)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L725) **assignment_expression** `lSrtPos=pFH->m_FileContext.lNext`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L725) **for_statement** `for(long lSrtPos=lPos;lSrtPos;lSrtPos=pFH->m_FileContext.lNext)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L725) **init_declarator** `lSrtPos=lPos`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L727) **assignment_expression** `pFH = new SFileHandle`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L727) **new_expression** `new SFileHandle`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L728) **call_expression** `fread(&pFH->m_FileContext,sizeof(FILECONTEXT),1,m_pFile)`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L728) **sizeof_expression** `sizeof(FILECONTEXT)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L729) **call_expression** `fseek(m_pFile,pFH->m_FileContext.lNext,SEEK_SET)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L730) **assignment_expression** `pFH->m_lSrtPos = lSrtPos`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L731) **assignment_expression** `pFH->m_lCurPos = 0`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L732) **call_expression** `m_FileHandleList.push_back(pFH)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L735) **call_expression** `fseek(m_pFile,lPos,SEEK_SET)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L737) **return_statement** `return TRUE;`


### SFileSystem::CheckNameExist — [L740–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L740-L748)

`BOOL SFileSystem::CheckNameExist(const char* strName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L742) **binary_expression** `it!=m_FileHandleList.end()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L742) **call_expression** `m_FileHandleList.begin()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L742) **call_expression** `m_FileHandleList.end()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L742) **for_statement** `for(SFileHandleList_i it=m_FileHandleList.begin();it!=m_FileHandleList.end();++it)`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L742) **init_declarator** `it=m_FileHandleList.begin()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L742) **update_expression** `++it`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L744) **call_expression** `stricmp(strName,(*it)->m_FileContext.strName)`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L744) **if_statement** `if(!stricmp(strName,(*it)->m_FileContext.strName))`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L744) **return_statement** `return TRUE;`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L744) **unary_expression** `!stricmp(strName,(*it)->m_FileContext.strName)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L747) **return_statement** `return FALSE;`


### SFileSystem::GetNameOnly — [L750–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L750-L760)

`void SFileSystem::GetNameOnly(char* strDst,const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L753) **call_expression** `StringCchCopy(strTemp,_MAX_PATH,strPath)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L754) **call_expression** `strrev(strTemp)`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L756) **call_expression** `strtok(strTemp,"<string>")`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L756) **init_declarator** `* cp = strtok(strTemp,"<string>")`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L757) **call_expression** `StringCchCopy(strTemp,_MAX_PATH,cp)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L758) **call_expression** `strrev(strTemp)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L759) **call_expression** `GetSafeName(strDst,strTemp)`


### SFileSystem::GetPathOnly — [L762–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L762-L778)

`void SFileSystem::GetPathOnly(char* strDst,const char* strPath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L765) **call_expression** `GetNameOnly(strName,strPath)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L767) **binary_expression** `strlen(strPath)-strlen(strName)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L767) **call_expression** `strlen(strName)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L767) **call_expression** `strlen(strPath)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L767) **cast_expression** `(int)(strlen(strPath)-strlen(strName))`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L767) **init_declarator** `iLen = (int)(strlen(strPath)-strlen(strName))`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L769) **if_statement** `if(!iLen)`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L769) **unary_expression** `!iLen`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L771) **assignment_expression** `strDst[0] = "<string>"`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L775) **call_expression** `strncpy(strDst,strPath,iLen)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L776) **assignment_expression** `strDst[iLen] = "<string>"`


## Call-name cross-reference candidates
- [`AddDir`](../../../symbols/b9.md#sym-b9e747acda7b872a418dcd3bf15f159b30a82c0c): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134)
- [`AddFile`](../../../symbols/d5.md#sym-d581e2e4d3c1474afb00aab73116e6b055346d74): [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L529)
- [`AddFileForOptimize`](../../../symbols/bf.md#sym-bf6f9a0bae52dfdb0b6146ee152fde178ae06d86): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L157), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L288)
- [`ChangeDir`](../../../symbols/46.md#sym-46dee5363bab92c5b24dce7c968673c89053b926): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L134), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L176), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L177), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L219), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L256), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L299), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L332), [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L395), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L410), [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L462), [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L501)
- [`CheckNameExist`](../../../symbols/18.md#sym-18785b1b1de156b6e4f1bb3fe40a7e9b78a3fa5c): [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L476), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L559), [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L602), [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L660)
- [`CloseFile`](../../../symbols/95.md#sym-95ac27b68ed260c6f8a8cc8807abb6ed4be1b95e): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L151), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L155), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L198), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L282), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L286)
- [`CloseFileSystem`](../../../symbols/dd.md#sym-ddbe260e5579f5e91915c1d759616edaf21aaa94): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L68), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L73), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L205), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L298)
- [`GetFileContext`](../../../symbols/92.md#sym-920f8fdd3e87021d1ee3ad0e11cd13a40746c03f): [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L583), [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L620)
- [`GetNameOnly`](../../../symbols/9a.md#sym-9a364e54baa5286fc21d137f10128642bd229692): [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L335), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L413), [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L528), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L558), [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L601), [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L765)
- [`GetPathOnly`](../../../symbols/8b.md#sym-8bf2a5f8e21561f519e7780e8590787b762fe12d): [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L330), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L408)
- [`GetSafeName`](../../../symbols/80.md#sym-802606c9408f6e6a07d08e60021a20df543ba132): [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L475), [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L668), [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L759)
- [`NewFileSystem`](../../../symbols/b4.md#sym-b43d4577d2617ffe60e6098afa13d89a7572f2ce): [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251)
- [`OpenFileForOptimize`](../../../symbols/d9.md#sym-d9f80bc54ef4a96e7b89fb71897fe463b4199dd2): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L144), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L275)
- [`OpenFileSystem`](../../../symbols/86.md#sym-867c1414ef0cbf77a211d21592ee31e5f8a366ec): [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L251)
- [`OptimizeDir`](../../../symbols/e6.md#sym-e648a975d01a710654be0fbb1bd6b6e2642d7c7c): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L171), [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L270)
- [`Read`](../../../symbols/85.md#sym-852b438f91ad9eb2cdd84419a675a216d543c687): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L148), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L279)
- [`SearchDir`](../../../symbols/0b.md#sym-0b285acc023ec9ae9b7830119da425e2d6f87a6f): [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L709)
- [`SecureZeroMemory`](../../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L16), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L108), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L230), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L308), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L472), [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L484), [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L489), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L555), [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L598)
- [`SetCurDir`](../../../symbols/84.md#sym-842f7e7a45b51814d691862394bfd1ffc5d33098): [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L716)
- [`StringCchCat`](../../../symbols/c0.md#sym-c0169d3e9036cb48ca8c934864ada28cc91a99f7): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp#L103)
