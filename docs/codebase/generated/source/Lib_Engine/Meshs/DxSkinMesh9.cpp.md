# RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp

Source: [RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp)

- Encoding: `utf-8-sig`; lines: 502
- Parsed function definitions: 24; syntax errors: 2
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L2) `SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L4) `DxMethods.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L5) `DxSkinMesh9_NORMAL.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinMesh9_NORMAL.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9_NORMAL.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L6) `DxSkinMesh9.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinMesh9.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L8) `DxSkinMeshContainer9.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L9) `DxBoneCollector.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxBoneCollector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxBoneCollector.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L10) `DxSkinMeshMan.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L11) `MemoryXFile.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/MemoryXFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MemoryXFile.h)

## Types, fields, declarations, enumerators and macros
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L17) **declaration** `METHOD DxSkinMesh9::m_SkinningMethod = D3DINDEXEDHLSLVS;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L18) **declaration** `DWORD DxSkinMesh9::m_dwBehaviorFlags = NULL;`

## Function list
- [L20–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L20-L42) `DxSkinMesh9::DxSkinMesh9 () : m_pFrameRoot(NULL), m_pSkeleton(0), m_vObjectCenter(0,0,0), m_fObjectRadius(0), m_pAnimController(NULL), m_bUseSoftwareVP(false), m_pMeshContainerHead(NULL), m_bOriginDraw(TRUE), m_bAlpha(FALSE), m_bShadow(FALSE), m_bAlphaTex(FALSE), m_bLevel(FALSE)` → [`DxSkinMesh9`](../../../symbols/5e.md#sym-5e04268ae15abdd1f67ab3b559657eb377ac6aa6)
- [L47–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L47-L102) `HRESULT DxSkinMesh9::SetupBoneMatrixPointersOnMesh( LPD3DXMESHCONTAINER pMeshContainerBase, LPD3DXFRAME pFrameBase )` → [`SetupBoneMatrixPointersOnMesh`](../../../symbols/9d.md#sym-9d2cf2821e3e740e7e0af1ded37b456005dfec78)
- [L107–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L107-L133) `HRESULT DxSkinMesh9::SetupBoneMatrixPointers( LPD3DXFRAME pFrame )` → [`SetupBoneMatrixPointers`](../../../symbols/25.md#sym-2594595e2dadc51f22a181d85716761e46e6f7ff)
- [L138–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L138-L156) `void DxSkinMesh9::UpdateFrameMatrices( LPD3DXFRAME pFrameBase, LPD3DXMATRIX pParentMatrix )` → [`UpdateFrameMatrices`](../../../symbols/91.md#sym-917e56309e5bbb9f2b5c8530d5daaada2862ccd8)
- [L161–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L161-L184) `void DxSkinMesh9::UpdateSkinningMethod( LPD3DXFRAME pFrameBase )` → [`UpdateSkinningMethod`](../../../symbols/ec.md#sym-ec38aedabffe9103cdcb574c9c1bd583f5ffca06)
- [L186–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L186-L211) `void DxSkinMesh9::ReleaseAttributeTable( LPD3DXFRAME pFrameBase )` → [`ReleaseAttributeTable`](../../../symbols/df.md#sym-df70d149e08cb16cb82657416c794927ced5b472)
- [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L213-L216) `HRESULT DxSkinMesh9::StaticCreate (IDirect3DDevice9* pd3dDevice )` → [`StaticCreate`](../../../symbols/28.md#sym-2881e2c2a3d466ba8dce438227c007a4879613a3)
- [L218–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L218-L221) `HRESULT DxSkinMesh9::StaticResetDevice ( IDirect3DDevice9* pd3dDevice )` → [`StaticResetDevice`](../../../symbols/0b.md#sym-0b612a67d06f4aa86b4f66fe896629db737e03c6)
- [L223–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L223-L226) `void DxSkinMesh9::StaticLost ()` → [`StaticLost`](../../../symbols/37.md#sym-379798a9a49c0f02ec598c059141d42e83d64e12)
- [L228–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L228-L231) `void DxSkinMesh9::StaticDestroy ()` → [`StaticDestroy`](../../../symbols/35.md#sym-35a3dc52cbba2492a05ced6fef8aebf894523dee)
- [L233–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L233-L279) `std::string DxSkinMesh9::GetSkinFilePath( const char* szFileName, BOOL &bEncrypted )` → [`GetSkinFilePath`](../../../symbols/24.md#sym-24548dc17179d3761069fe5ebd3bd949d5c510ad)
- [L281–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L281-L330) `HRESULT DxSkinMesh9::OnCreateSkin ( IDirect3DDevice9* pd3dDevice, const char* szSkinFile, const char *szSkeletonFile, BOOL bThread )` → [`OnCreateSkin`](../../../symbols/b1.md#sym-b1454b2ae846888634f7ff864017c556a228c70c)
- [L332–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L332-L340) `HRESULT DxSkinMesh9::OnSkinFrameMove ( double fTime, float fElapsedTime, D3DXMATRIXA16 &matWorld )` → [`OnSkinFrameMove`](../../../symbols/2a.md#sym-2a223c5342ed05ba5f253125257f23fcc8dea94f)
- [L342–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L342-L345) `void DxSkinMesh9::OnSkinFrameRender ( IDirect3DDevice9* pd3dDevice, double fTime, float fElapsedTime )` → [`OnSkinFrameRender`](../../../symbols/b8.md#sym-b84cc3cfa79f1424816fc577c3bb7456ee777d4c)
- [L347–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L347-L359) `HRESULT DxSkinMesh9::OnNewSkinnedMethod ( METHOD NewSkinningMethod )` → [`OnNewSkinnedMethod`](../../../symbols/9b.md#sym-9b825e267156df18e4f88a6c59c3a61cd0357ff2)
- [L367–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L367-L374) `void DxSkinMesh9::OnSkinDestroyDevice ()` → [`OnSkinDestroyDevice`](../../../symbols/c7.md#sym-c7d14765ff8b243b49e7b72c62a047ed03fcbe5b)
- [L376–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L376-L381) `void DxSkinMesh9::OnSkinCleanUp ()` → [`OnSkinCleanUp`](../../../symbols/e5.md#sym-e5ca6464f9383b101547dccffe6f9af6001a78d0)
- [L383–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L383-L406) `SMeshContainer* DxSkinMesh9::FindMeshContainer ( LPD3DXFRAME pFrame, char *szName )` → [`FindMeshContainer`](../../../symbols/c6.md#sym-c6729cd535832ce00f23cca06ab933139f9fb65d)
- [L408–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L408-L413) `SFrame* DxSkinMesh9::FindFrame ( char *szName )` → [`FindFrame`](../../../symbols/c9.md#sym-c9eddb2a5ed2565958475def495bcd6fee3ef9c6)
- [L415–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L415-L420) `SFrame* DxSkinMesh9::FindParentFrame ( SFrame* pFrame )` → [`FindParentFrame`](../../../symbols/aa.md#sym-aa584f2aee3b11c5fb7130e530c8423e73b0db28)
- [L422–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L422-L443) `HRESULT DxSkinMesh9::CalculateBoundingBox ( LPDIRECT3DDEVICEQ pd3dDevice, SMeshContainer* pmcMesh, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`CalculateBoundingBox`](../../../symbols/32.md#sym-32754af8250d606c72a3c19d8522dd07f99d2de7)
- [L445–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L445-L453) `void DxSkinMesh9::CreateCartoonMesh( LPDIRECT3DDEVICEQ pd3dDevice, float fThickness )` → [`CreateCartoonMesh`](../../../symbols/fc.md#sym-fcd92b38849941da892f69e0460bb6e34d935c55)
- [L455–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L455-L477) `void DxSkinMesh9::SaveNORMAL( TCHAR* pName )` → [`SaveNORMAL`](../../../symbols/85.md#sym-85123a23e05d5bd9493a38c1ae9f74f13f3a0f58)
- [L479–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L479-L500) `void DxSkinMesh9::SaveNORMAL( CSerialFile& SFile )` → [`SaveNORMAL`](../../../symbols/85.md#sym-85123a23e05d5bd9493a38c1ae9f74f13f3a0f58)

### DxSkinMesh9::DxSkinMesh9 — [L20–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L20-L42)

`DxSkinMesh9::DxSkinMesh9 () : m_pFrameRoot(NULL), m_pSkeleton(0), m_vObjectCenter(0,0,0), m_fObjectRadius(0), m_pAnimController(NULL), m_bUseSoftwareVP(false), m_pMeshContainerHead(NULL), m_bOriginDraw(TRUE), m_bAlpha(FALSE), m_bShadow(FALSE), m_bAlphaTex(FALSE), m_bLevel(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L37) **binary_expression** `sizeof(char)*MAX_PATH`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L37) **call_expression** `memset( m_szName, 0, sizeof(char)*MAX_PATH )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L37) **sizeof_expression** `sizeof(char)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L38) **binary_expression** `sizeof(char)*MAX_PATH`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L38) **call_expression** `memset( m_szSkeleton, 0, sizeof(char)*MAX_PATH )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L38) **sizeof_expression** `sizeof(char)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L40) **call_expression** `D3DXMatrixIdentity ( &m_matWorld )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L41) **call_expression** `Init_Detail_Texture ()`

### DxSkinMesh9::SetupBoneMatrixPointersOnMesh — [L47–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L47-L102)

`HRESULT DxSkinMesh9::SetupBoneMatrixPointersOnMesh( LPD3DXMESHCONTAINER pMeshContainerBase, LPD3DXFRAME pFrameBase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L49) **if_statement** `if ( !m_pSkeleton )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L49) **return_statement** `return E_FAIL;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L49) **unary_expression** `!m_pSkeleton`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L54) **cast_expression** `(SMeshContainer*)pMeshContainerBase`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L54) **init_declarator** `*pMeshContainer = (SMeshContainer*)pMeshContainerBase`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L57) **binary_expression** `pMeshContainer->pSkinInfo != NULL`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L57) **if_statement** `if (pMeshContainer->pSkinInfo != NULL)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L59) **assignment_expression** `cBones = pMeshContainer->pSkinInfo->GetNumBones()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L59) **call_expression** `pMeshContainer->pSkinInfo->GetNumBones()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L61) **assignment_expression** `pMeshContainer->ppBoneMatrixPtrs = new D3DXMATRIX`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L61) **new_expression** `new D3DXMATRIX`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L62) **binary_expression** `pMeshContainer->ppBoneMatrixPtrs == NULL`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L62) **if_statement** `if (pMeshContainer->ppBoneMatrixPtrs == NULL)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L63) **return_statement** `return E_OUTOFMEMORY;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L65) **assignment_expression** `iBone = 0`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L65) **binary_expression** `iBone < cBones`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L65) **for_statement** `for (iBone = 0; iBone < cBones; iBone++)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L65) **update_expression** `iBone++`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L67) **assignment_expression** `pBoneTrans = m_pSkeleton->FindBone ( pMeshContainer->pSkinInfo->GetBoneName(iBone) )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L67) **call_expression** `m_pSkeleton->FindBone ( pMeshContainer->pSkinInfo->GetBoneName(iBone) )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L67) **call_expression** `pMeshContainer->pSkinInfo->GetBoneName(iBone)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L68) **binary_expression** `pBoneTrans == NULL`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L68) **if_statement** `if ( pBoneTrans == NULL )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L68) **return_statement** `return E_FAIL;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L70) **assignment_expression** `pMeshContainer->ppBoneMatrixPtrs[iBone] = &pBoneTrans->matCombined`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L75) **cast_expression** `(SFrame*)pFrameBase`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L75) **init_declarator** `* pFrame = (SFrame*)pFrameBase`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L76) **call_expression** `FindParentFrame ( pFrame )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L76) **init_declarator** `* pframeParent = FindParentFrame ( pFrame )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L78) **if_statement** `if ( pframeParent )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L80) **call_expression** `FindParentFrame ( pframeParent )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L80) **init_declarator** `* pBoneFrame = FindParentFrame ( pframeParent )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L81) **binary_expression** `pBoneFrame && pBoneFrame->Name`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L81) **if_statement** `if( pBoneFrame && pBoneFrame->Name )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L83) **call_expression** `m_pSkeleton->FindBone ( pBoneFrame->Name )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L83) **init_declarator** `* pBoneTrans = m_pSkeleton->FindBone ( pBoneFrame->Name )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L84) **if_statement** `if ( pBoneTrans )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L86) **binary_expression** `strlen(pBoneFrame->Name)+1`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L86) **call_expression** `strlen(pBoneFrame->Name)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L86) **init_declarator** `tLen = strlen(pBoneFrame->Name)+1`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L87) **assignment_expression** `pMeshContainer->szBoneName = new char[tLen]`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L87) **new_expression** `new char[tLen]`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L88) **call_expression** `StringCchCopy ( pMeshContainer->szBoneName, tLen, pBoneFrame->Name )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L90) **assignment_expression** `cBones = 3`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L90) **assignment_expression** `pMeshContainer->dwNumBoneMatrix = cBones = 3`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L91) **new_expression** `new D3DXMATRIX`
- [L91–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L91-L93) **assignment_expression** `pMeshContainer->ppBoneMatrixPtrs = new D3DXMATRIX*[cBones]; pMeshContainer->ppBoneMatrixPtrs[0] = &pFrame->TransformationMatrix`
- [L91–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L91-L93) **binary_expression** `new D3DXMATRIX*[cBones]; pMeshContainer->ppBoneMatrixPtrs[0] = &pFrame->TransformationMatrix`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L93) **assignment_expression** `pMeshContainer->ppBoneMatrixPtrs[0] = &pFrame->TransformationMatrix`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L94) **assignment_expression** `pMeshContainer->ppBoneMatrixPtrs[1] = &pframeParent->TransformationMatrix`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L95) **assignment_expression** `pMeshContainer->ppBoneMatrixPtrs[2] = &pBoneTrans->matCombined`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L101) **return_statement** `return S_OK;`

### DxSkinMesh9::SetupBoneMatrixPointers — [L107–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L107-L133)

`HRESULT DxSkinMesh9::SetupBoneMatrixPointers( LPD3DXFRAME pFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L111) **binary_expression** `pFrame->pMeshContainer != NULL`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L111) **if_statement** `if (pFrame->pMeshContainer != NULL)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L113) **assignment_expression** `hr = SetupBoneMatrixPointersOnMesh(pFrame->pMeshContainer,pFrame)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L113) **call_expression** `SetupBoneMatrixPointersOnMesh(pFrame->pMeshContainer,pFrame)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L114) **call_expression** `FAILED(hr)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L114) **if_statement** `if (FAILED(hr))`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L115) **return_statement** `return hr;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L118) **binary_expression** `pFrame->pFrameSibling != NULL`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L118) **if_statement** `if (pFrame->pFrameSibling != NULL)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L120) **assignment_expression** `hr = SetupBoneMatrixPointers(pFrame->pFrameSibling)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L120) **call_expression** `SetupBoneMatrixPointers(pFrame->pFrameSibling)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L121) **call_expression** `FAILED(hr)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L121) **if_statement** `if (FAILED(hr))`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L122) **return_statement** `return hr;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L125) **binary_expression** `pFrame->pFrameFirstChild != NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L125) **if_statement** `if (pFrame->pFrameFirstChild != NULL)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L127) **assignment_expression** `hr = SetupBoneMatrixPointers(pFrame->pFrameFirstChild)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L127) **call_expression** `SetupBoneMatrixPointers(pFrame->pFrameFirstChild)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L128) **call_expression** `FAILED(hr)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L128) **if_statement** `if (FAILED(hr))`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L129) **return_statement** `return hr;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L132) **return_statement** `return S_OK;`

### DxSkinMesh9::UpdateFrameMatrices — [L138–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L138-L156)

`void DxSkinMesh9::UpdateFrameMatrices( LPD3DXFRAME pFrameBase, LPD3DXMATRIX pParentMatrix )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L140) **cast_expression** `(SFrame*)pFrameBase`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L140) **init_declarator** `*pFrame = (SFrame*)pFrameBase`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L142) **binary_expression** `pParentMatrix != NULL`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L142) **if_statement** `if (pParentMatrix != NULL)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L143) **call_expression** `D3DXMatrixMultiply ( &pFrame->CombinedTransformationMatrix, &pFrame->TransformationMatrix, pParentMatrix )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L145) **assignment_expression** `pFrame->CombinedTransformationMatrix = pFrame->TransformationMatrix`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L147) **binary_expression** `pFrame->pFrameSibling != NULL`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L147) **if_statement** `if (pFrame->pFrameSibling != NULL)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L149) **call_expression** `UpdateFrameMatrices(pFrame->pFrameSibling, pParentMatrix)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L152) **binary_expression** `pFrame->pFrameFirstChild != NULL`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L152) **if_statement** `if (pFrame->pFrameFirstChild != NULL)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L154) **call_expression** `UpdateFrameMatrices(pFrame->pFrameFirstChild, &pFrame->CombinedTransformationMatrix)`

### DxSkinMesh9::UpdateSkinningMethod — [L161–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L161-L184)

`void DxSkinMesh9::UpdateSkinningMethod( LPD3DXFRAME pFrameBase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L163) **cast_expression** `(SFrame*)pFrameBase`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L163) **init_declarator** `*pFrame = (SFrame*)pFrameBase`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L166) **assignment_expression** `pMeshContainer = (SMeshContainer *)pFrame->pMeshContainer`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L166) **cast_expression** `(SMeshContainer *)pFrame->pMeshContainer`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L168) **binary_expression** `pMeshContainer != NULL`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L168) **while_statement** `while( pMeshContainer != NULL )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L170) **call_expression** `DXUTGetD3DDevice()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L170) **call_expression** `pMeshContainer->GenerateSkinnedMesh ( DXUTGetD3DDevice(), m_bUseSoftwareVP )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L172) **assignment_expression** `pMeshContainer = (SMeshContainer *)pMeshContainer->pNextMeshContainer`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L172) **cast_expression** `(SMeshContainer *)pMeshContainer->pNextMeshContainer`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L175) **binary_expression** `pFrame->pFrameSibling != NULL`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L175) **if_statement** `if (pFrame->pFrameSibling != NULL)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L177) **call_expression** `UpdateSkinningMethod(pFrame->pFrameSibling)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L180) **binary_expression** `pFrame->pFrameFirstChild != NULL`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L180) **if_statement** `if (pFrame->pFrameFirstChild != NULL)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L182) **call_expression** `UpdateSkinningMethod(pFrame->pFrameFirstChild)`

### DxSkinMesh9::ReleaseAttributeTable — [L186–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L186-L211)

`void DxSkinMesh9::ReleaseAttributeTable( LPD3DXFRAME pFrameBase )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L188) **if_statement** `if ( !pFrameBase )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L188) **return_statement** `return;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L188) **unary_expression** `!pFrameBase`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L190) **cast_expression** `(SFrame*)pFrameBase`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L190) **init_declarator** `*pFrame = (SFrame*)pFrameBase`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L193) **assignment_expression** `pMeshContainer = (SMeshContainer *)pFrame->pMeshContainer`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L193) **cast_expression** `(SMeshContainer *)pFrame->pMeshContainer`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L195) **binary_expression** `pMeshContainer != NULL`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L195) **while_statement** `while( pMeshContainer != NULL )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L197) **call_expression** `SAFE_DELETE_ARRAY(pMeshContainer->pAttributeTable)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L199) **assignment_expression** `pMeshContainer = (SMeshContainer *)pMeshContainer->pNextMeshContainer`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L199) **cast_expression** `(SMeshContainer *)pMeshContainer->pNextMeshContainer`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L202) **binary_expression** `pFrame->pFrameSibling != NULL`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L202) **if_statement** `if (pFrame->pFrameSibling != NULL)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L204) **call_expression** `ReleaseAttributeTable(pFrame->pFrameSibling)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L207) **binary_expression** `pFrame->pFrameFirstChild != NULL`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L207) **if_statement** `if (pFrame->pFrameFirstChild != NULL)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L209) **call_expression** `ReleaseAttributeTable(pFrame->pFrameFirstChild)`

### DxSkinMesh9::StaticCreate — [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L213-L216)

`HRESULT DxSkinMesh9::StaticCreate (IDirect3DDevice9* pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L215) **return_statement** `return S_OK;`

### DxSkinMesh9::StaticResetDevice — [L218–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L218-L221)

`HRESULT DxSkinMesh9::StaticResetDevice ( IDirect3DDevice9* pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L220) **return_statement** `return S_OK;`

### DxSkinMesh9::StaticLost — [L223–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L223-L226)

`void DxSkinMesh9::StaticLost ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxSkinMesh9::StaticDestroy — [L228–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L228-L231)

`void DxSkinMesh9::StaticDestroy ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxSkinMesh9::GetSkinFilePath — [L233–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L233-L279)

`std::string DxSkinMesh9::GetSkinFilePath( const char* szFileName, BOOL &bEncrypted )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L235) **call_expression** `DxSkinMeshMan::GetInstance()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L235) **call_expression** `DxSkinMeshMan::GetInstance().GetFileTree()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L235) **init_declarator** `* pFileTree = DxSkinMeshMan::GetInstance().GetFileTree()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L236) **if_statement** `if ( !pFileTree )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L236) **return_statement** `return "<string>";`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L236) **unary_expression** `!pFileTree`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L238) **assignment_expression** `bEncrypted = FALSE`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L239) **init_declarator** `strFileName = szFileName`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L240) **call_expression** `std::transform ( strFileName.begin(), strFileName.end(), strFileName.begin(), std::tolower )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L240) **call_expression** `strFileName.begin()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L240) **call_expression** `strFileName.end()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L243) **call_expression** `strFileName.c_str()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L243) **init_declarator** `strFindEnc = strFileName.c_str()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L244) **call_expression** `strFindEnc.rfind( "<string>" )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L244) **init_declarator** `nfound = strFindEnc.rfind( "<string>" )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L245) **binary_expression** `nfound != std::string::npos`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L245) **if_statement** `if ( nfound != std::string::npos )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L247) **call_expression** `strFindEnc.erase( nfound )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L248) **call_expression** `strFindEnc.append( "<string>" )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L249) **call_expression** `pFileTree->FindPathName ( std::string(strFindEnc.c_str()) )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L249) **call_expression** `std::string(strFindEnc.c_str())`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L249) **call_expression** `strFindEnc.c_str()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L249) **init_declarator** `* pFilePath = pFileTree->FindPathName ( std::string(strFindEnc.c_str()) )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L250) **if_statement** `if ( pFilePath )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L252) **assignment_expression** `bEncrypted = TRUE`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L253) **call_expression** `pFilePath->c_str()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L253) **return_statement** `return pFilePath->c_str();`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L258) **call_expression** `pFileTree->FindPathName ( std::string(strFileName.c_str()) )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L258) **call_expression** `std::string(strFileName.c_str())`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L258) **call_expression** `strFileName.c_str()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L258) **init_declarator** `* pFilePath = pFileTree->FindPathName ( std::string(strFileName.c_str()) )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L259) **if_statement** `if ( pFilePath )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L262) **call_expression** `pFilePath->c_str()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L262) **init_declarator** `strFileFind = pFilePath->c_str()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L263) **assignment_expression** `bEncrypted = TRUE`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L263) **binary_expression** `strFileFind.rfind("<string>") != std::string::npos`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L263) **call_expression** `strFileFind.rfind("<string>")`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L263) **if_statement** `if ( strFileFind.rfind("<string>") != std::string::npos )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L265) **call_expression** `pFilePath->c_str()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L265) **return_statement** `return pFilePath->c_str();`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L269) **assignment_expression** `pFilePath = pFileTree->FindPathNameNoExtension ( std::string(strFileName.c_str()) )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L269) **call_expression** `pFileTree->FindPathNameNoExtension ( std::string(strFileName.c_str()) )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L269) **call_expression** `std::string(strFileName.c_str())`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L269) **call_expression** `strFileName.c_str()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L270) **if_statement** `if ( pFilePath )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L272) **call_expression** `pFilePath->c_str()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L272) **init_declarator** `strFileFind = pFilePath->c_str()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L273) **assignment_expression** `bEncrypted = TRUE`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L273) **binary_expression** `strFileFind.rfind("<string>") != std::string::npos`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L273) **call_expression** `strFileFind.rfind("<string>")`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L273) **if_statement** `if ( strFileFind.rfind("<string>") != std::string::npos )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L275) **call_expression** `pFilePath->c_str()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L275) **return_statement** `return pFilePath->c_str();`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L278) **return_statement** `return "<string>";`

### DxSkinMesh9::OnCreateSkin — [L281–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L281-L330)

`HRESULT DxSkinMesh9::OnCreateSkin ( IDirect3DDevice9* pd3dDevice, const char* szSkinFile, const char *szSkeletonFile, BOOL bThread )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L284) **call_expression** `StringCchCopy ( m_szName, MAX_PATH, szSkinFile )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L285) **call_expression** `StringCchCopy ( m_szSkeleton, MAX_PATH, szSkeletonFile )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L287) **assignment_expression** `m_pSkeleton = DxBoneCollector::GetInstance().Load ( m_szSkeleton, pd3dDevice )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L287) **call_expression** `DxBoneCollector::GetInstance()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L287) **call_expression** `DxBoneCollector::GetInstance().Load ( m_szSkeleton, pd3dDevice )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L288) **if_statement** `if ( !m_pSkeleton )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L288) **return_statement** `return E_FAIL;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L288) **unary_expression** `!m_pSkeleton`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L291) **assignment_expression** `Alloc.m_pSkinMesh = this`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L292) **assignment_expression** `Alloc.m_bThread = bThread`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L294) **init_declarator** `bEncrypted = FALSE`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L295) **call_expression** `GetSkinFilePath( m_szName, bEncrypted )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L295) **init_declarator** `strFileFind = GetSkinFilePath( m_szName, bEncrypted )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L296) **binary_expression** `strFileFind.size() <= 0`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L296) **call_expression** `strFileFind.size()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L296) **if_statement** `if ( strFileFind.size() <= 0 )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L298) **call_expression** `CDebugSet::ErrorFile( "<string>", m_szName )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L299) **return_statement** `return E_FAIL;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L302) **if_statement** `if ( bEncrypted )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L305) **call_expression** `cXFile.LoadFileDec( strFileFind.c_str() )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L305) **call_expression** `strFileFind.c_str()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L305) **if_statement** `if ( cXFile.LoadFileDec( strFileFind.c_str() ) )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L307) **call_expression** `cXFile.GetData()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L307) **init_declarator** `* pData = cXFile.GetData()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L308) **call_expression** `cXFile.GetSize()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L308) **init_declarator** `nSize = cXFile.GetSize()`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L310) **call_expression** `SAFE_RELEASE( m_pAnimController )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L311) **call_expression** `D3DXLoadMeshHierarchyFromXInMemory ( pData, nSize, D3DXMESH_MANAGED, pd3dDevice, &Alloc, NULL, &m_pFrameRoot, &m_pAnimController )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L311) **call_expression** `V_RETURN( D3DXLoadMeshHierarchyFromXInMemory ( pData, nSize, D3DXMESH_MANAGED, pd3dDevice, &Alloc, NULL, &m_pFrameRoot, &m_pAnimController ) )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L316) **call_expression** `SAFE_RELEASE( m_pAnimController )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L317) **call_expression** `D3DXLoadMeshHierarchyFromXA ( strFileFind.c_str(), D3DXMESH_MANAGED, pd3dDevice, &Alloc, NULL, &m_pFrameRoot, &m_pAnimController )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L317) **call_expression** `V_RETURN( D3DXLoadMeshHierarchyFromXA ( strFileFind.c_str(), D3DXMESH_MANAGED, pd3dDevice, &Alloc, NULL, &m_pFrameRoot, &m_pAnimController ) )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L317) **call_expression** `strFileFind.c_str()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L320) **call_expression** `SetupBoneMatrixPointers( m_pFrameRoot )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L320) **call_expression** `V_RETURN( SetupBoneMatrixPointers( m_pFrameRoot ) )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L321) **call_expression** `SetupNameOnMeshContainer( m_pFrameRoot )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L321) **call_expression** `V_RETURN( SetupNameOnMeshContainer( m_pFrameRoot ) )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L322) **call_expression** `D3DXFrameCalculateBoundingSphere( m_pFrameRoot, &m_vObjectCenter, &m_fObjectRadius )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L322) **call_expression** `V_RETURN( D3DXFrameCalculateBoundingSphere( m_pFrameRoot, &m_vObjectCenter, &m_fObjectRadius ) )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L326) **call_expression** `pd3dDevice->GetCreationParameters( &cp )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L327) **assignment_expression** `m_dwBehaviorFlags = cp.BehaviorFlags`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L329) **return_statement** `return S_OK;`

### DxSkinMesh9::OnSkinFrameMove — [L332–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L332-L340)

`HRESULT DxSkinMesh9::OnSkinFrameMove ( double fTime, float fElapsedTime, D3DXMATRIXA16 &matWorld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L334) **binary_expression** `m_pAnimController != NULL`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L334) **if_statement** `if ( m_pAnimController != NULL )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L335) **call_expression** `m_pAnimController->AdvanceTime ( fElapsedTime, NULL )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L337) **call_expression** `UpdateFrameMatrices ( m_pFrameRoot, &matWorld )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L339) **return_statement** `return S_OK;`

### DxSkinMesh9::OnSkinFrameRender — [L342–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L342-L345)

`void DxSkinMesh9::OnSkinFrameRender ( IDirect3DDevice9* pd3dDevice, double fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L344) **call_expression** `DrawFrame( pd3dDevice, m_pFrameRoot )`

### DxSkinMesh9::OnNewSkinnedMethod — [L347–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L347-L359)

`HRESULT DxSkinMesh9::OnNewSkinnedMethod ( METHOD NewSkinningMethod )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L350) **binary_expression** `m_SkinningMethod != NewSkinningMethod`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L350) **if_statement** `if( m_SkinningMethod != NewSkinningMethod )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L352) **assignment_expression** `m_SkinningMethod = NewSkinningMethod`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L355) **call_expression** `UpdateSkinningMethod( m_pFrameRoot )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L358) **return_statement** `return S_OK;`

### DxSkinMesh9::OnSkinDestroyDevice — [L367–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L367-L374)

`void DxSkinMesh9::OnSkinDestroyDevice ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L370) **call_expression** `D3DXFrameDestroy( m_pFrameRoot, &Alloc )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L371) **assignment_expression** `m_pFrameRoot = NULL`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L373) **call_expression** `SAFE_RELEASE( m_pAnimController )`

### DxSkinMesh9::OnSkinCleanUp — [L376–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L376-L381)

`void DxSkinMesh9::OnSkinCleanUp ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L380) **call_expression** `ReleaseAttributeTable( m_pFrameRoot )`

### DxSkinMesh9::FindMeshContainer — [L383–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L383-L406)

`SMeshContainer* DxSkinMesh9::FindMeshContainer ( LPD3DXFRAME pFrame, char *szName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L385) **if_statement** `if ( !pFrame )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L385) **return_statement** `return NULL;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L385) **unary_expression** `!pFrame`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L387) **binary_expression** `pFrame->pMeshContainer!=NULL`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L387) **if_statement** `if ( pFrame->pMeshContainer!=NULL )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L389) **call_expression** `strcmp(pFrame->pMeshContainer->Name,szName)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L389) **if_statement** `if ( !strcmp(pFrame->pMeshContainer->Name,szName) )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L389) **unary_expression** `!strcmp(pFrame->pMeshContainer->Name,szName)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L390) **cast_expression** `(SMeshContainer*)pFrame->pMeshContainer`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L390) **return_statement** `return (SMeshContainer*)pFrame->pMeshContainer;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L393) **binary_expression** `pFrame->pFrameSibling != NULL`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L393) **if_statement** `if (pFrame->pFrameSibling != NULL)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L395) **call_expression** `FindMeshContainer(pFrame->pFrameSibling,szName)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L395) **init_declarator** `* pMeshContainer = FindMeshContainer(pFrame->pFrameSibling,szName)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L396) **cast_expression** `(SMeshContainer*)pMeshContainer`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L396) **if_statement** `if ( pMeshContainer )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L396) **return_statement** `return (SMeshContainer*)pMeshContainer;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L399) **binary_expression** `pFrame->pFrameFirstChild != NULL`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L399) **if_statement** `if (pFrame->pFrameFirstChild != NULL)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L401) **call_expression** `FindMeshContainer(pFrame->pFrameFirstChild,szName)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L401) **init_declarator** `* pMeshContainer = FindMeshContainer(pFrame->pFrameFirstChild,szName)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L402) **cast_expression** `(SMeshContainer*)pMeshContainer`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L402) **if_statement** `if ( pMeshContainer )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L402) **return_statement** `return (SMeshContainer*)pMeshContainer;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L405) **return_statement** `return NULL;`

### DxSkinMesh9::FindFrame — [L408–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L408-L413)

`SFrame* DxSkinMesh9::FindFrame ( char *szName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L410) **binary_expression** `m_pFrameRoot == NULL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L410) **if_statement** `if ( m_pFrameRoot == NULL )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L410) **return_statement** `return NULL;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L412) **call_expression** `((SFrame*)m_pFrameRoot)->FindFrame ( szName )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L412) **cast_expression** `(SFrame*)m_pFrameRoot`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L412) **return_statement** `return ((SFrame*)m_pFrameRoot)->FindFrame ( szName );`

### DxSkinMesh9::FindParentFrame — [L415–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L415-L420)

`SFrame* DxSkinMesh9::FindParentFrame ( SFrame* pFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L417) **binary_expression** `m_pFrameRoot == NULL`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L417) **binary_expression** `m_pFrameRoot == NULL \|\| pFrame == NULL`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L417) **binary_expression** `pFrame == NULL`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L417) **if_statement** `if ( m_pFrameRoot == NULL \|\| pFrame == NULL )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L417) **return_statement** `return NULL;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L419) **call_expression** `((SFrame*)m_pFrameRoot)->FindParentFrame ( pFrame )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L419) **cast_expression** `(SFrame*)m_pFrameRoot`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L419) **return_statement** `return ((SFrame*)m_pFrameRoot)->FindParentFrame ( pFrame );`

### DxSkinMesh9::CalculateBoundingBox — [L422–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L422-L443)

`HRESULT DxSkinMesh9::CalculateBoundingBox ( LPDIRECT3DDEVICEQ pd3dDevice, SMeshContainer* pmcMesh, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L425) **if_statement** `if ( !pmcMesh->pSkinInfo )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L425) **return_statement** `return E_FAIL;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L425) **unary_expression** `!pmcMesh->pSkinInfo`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L427) **call_expression** `pmcMesh->pSkinInfo->GetNumBones()`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L427) **init_declarator** `cBones = pmcMesh->pSkinInfo->GetNumBones()`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L430) **binary_expression** `iBone < cBones`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L430) **for_statement** `for ( DWORD iBone = 0; iBone < cBones; ++iBone )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L430) **init_declarator** `iBone = 0`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L430) **update_expression** `++iBone`
- [L432–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L432-L437) **call_expression** `D3DXMatrixMultiply ( &DxSkinMesh9_NORMAL::g_pBoneMatrices[iBone], // output &pmcMesh->pBoneOffsetMatrices[iBone], pmcMesh->ppBoneMatrixPtrs[iBone] )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L440) **assignment_expression** `hr = pmcMesh->CalculateBoundingBox ( pd3dDevice, DxSkinMesh9_NORMAL::g_pBoneMatrices, vMax, vMin )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L440) **call_expression** `pmcMesh->CalculateBoundingBox ( pd3dDevice, DxSkinMesh9_NORMAL::g_pBoneMatrices, vMax, vMin )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L442) **return_statement** `return hr;`

### DxSkinMesh9::CreateCartoonMesh — [L445–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L445-L453)

`void DxSkinMesh9::CreateCartoonMesh( LPDIRECT3DDEVICEQ pd3dDevice, float fThickness )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxSkinMesh9::SaveNORMAL — [L455–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L455-L477)

`void DxSkinMesh9::SaveNORMAL( TCHAR* pName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L457) **call_expression** `DxSkinMeshMan::GetInstance()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L457) **call_expression** `DxSkinMeshMan::GetInstance().GetPath()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L457) **init_declarator** `strFileName = DxSkinMeshMan::GetInstance().GetPath()`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L458) **assignment_expression** `strFileName += m_szName`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L459) **call_expression** `strFileName.empty()`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L459) **if_statement** `if( strFileName.empty() )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L459) **return_statement** `return;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L461) **assignment_expression** `strFileName = ChangeExtName( strFileName.c_str(), _T("<string>") )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L461) **call_expression** `ChangeExtName( strFileName.c_str(), _T("<string>") )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L461) **call_expression** `_T("<string>")`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L461) **call_expression** `strFileName.c_str()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L465) **call_expression** `SFile.OpenFile ( FOT_WRITE, strFileName.c_str() )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L465) **call_expression** `strFileName.c_str()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L465) **init_declarator** `bOpened = SFile.OpenFile ( FOT_WRITE, strFileName.c_str() )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L466) **if_statement** `if ( !bOpened )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L466) **unary_expression** `!bOpened`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L468) **call_expression** `MessageBox ( NULL, _T("<string>"), _T("<string>"), MB_OK )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L468) **call_expression** `_T("<string>")`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L469) **return_statement** `return;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L472) **binary_expression** `SFile << DxSkinMesh9_NORMAL::VERSION`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L474) **call_expression** `SaveNORMAL( SFile )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L476) **call_expression** `SFile.CloseFile()`

### DxSkinMesh9::SaveNORMAL — [L479–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L479-L500)

`void DxSkinMesh9::SaveNORMAL( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L481) **init_declarator** `* pCur = m_pMeshContainerHead`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L482) **init_declarator** `dwCount(0L)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L483) **while_statement** `while( pCur )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L485) **update_expression** `++dwCount`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L486) **assignment_expression** `pCur = pCur->pGlobalNext`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L488) **binary_expression** `SFile << dwCount`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L490) **call_expression** `SFile.BeginBlock( EMBLOCK_00 )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L492) **assignment_expression** `pCur = m_pMeshContainerHead`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L493) **while_statement** `while( pCur )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L495) **call_expression** `pCur->SaveNORMAL( SFile )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L496) **assignment_expression** `pCur = pCur->pGlobalNext`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L499) **call_expression** `SFile.EndBlock( EMBLOCK_00 )`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L17) **init_declarator** `DxSkinMesh9::m_SkinningMethod = D3DINDEXEDHLSLVS`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L18) **init_declarator** `DxSkinMesh9::m_dwBehaviorFlags = NULL`

## Call-name cross-reference candidates
- [`AdvanceTime`](../../../symbols/2b.md#sym-2bee40f525d80acd699acffc3255215873acd69e): [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L335)
- [`BeginBlock`](../../../symbols/14.md#sym-14752cf98c654bceb6740996dae1b8f65fdfdefc): [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L490)
- [`CalculateBoundingBox`](../../../symbols/32.md#sym-32754af8250d606c72a3c19d8522dd07f99d2de7): [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L440)
- [`ChangeExtName`](../../../symbols/bc.md#sym-bc6c81bcde814f05ae41257d11f6578ec1180b1a): [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L461)
- [`CloseFile`](../../../symbols/95.md#sym-95ac27b68ed260c6f8a8cc8807abb6ed4be1b95e): [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L476)
- [`D3DXFrameCalculateBoundingSphere`](../../../symbols/5d.md#sym-5d50b6a9523cbb5b01039506201c9ea8262ed30a): [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L322)
- [`D3DXFrameDestroy`](../../../symbols/05.md#sym-05cb6395c946c33a842f812058b213f7c29f9dfb): [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L370)
- [`D3DXLoadMeshHierarchyFromXA`](../../../symbols/2e.md#sym-2e880e1885a6ba10ba3a8792ffeba25b050429dd): [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L317)
- [`D3DXLoadMeshHierarchyFromXInMemory`](../../../symbols/ba.md#sym-ba44f09e9bebeab5017b0719ade4db1e9aa99df3): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L311)
- [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L40)
- [`D3DXMatrixMultiply`](../../../symbols/24.md#sym-249bdaa27ba4d76a1094804d2dd509339bb0fc29): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L143), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L432)
- [`DXUTGetD3DDevice`](../../../symbols/10.md#sym-107ec0fcc9f6e53ec11e6eb839770ea4e91e3357): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L170)
- [`DrawFrame`](../../../symbols/b7.md#sym-b7dcac3dd5ca8b05f1213066215be28476d7a4e0): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L344)
- [`EndBlock`](../../../symbols/f1.md#sym-f106195508155dc2ce9583ee301da36bc226d90e): [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L499)
- [`ErrorFile`](../../../symbols/c2.md#sym-c2022d5d53bfa1d13e4526a07fed855014e06621): [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L298)
- [`FAILED`](../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L114), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L121), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L128)
- [`FindBone`](../../../symbols/4b.md#sym-4b8cb9f2342dadadfaaf1997c41cb047460bfa18): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L67), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L83)
- [`FindFrame`](../../../symbols/c9.md#sym-c9eddb2a5ed2565958475def495bcd6fee3ef9c6): [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L412)
- [`FindMeshContainer`](../../../symbols/c6.md#sym-c6729cd535832ce00f23cca06ab933139f9fb65d): [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L395), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L401)
- [`FindParentFrame`](../../../symbols/aa.md#sym-aa584f2aee3b11c5fb7130e530c8423e73b0db28): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L76), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L80), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L419)
- [`FindPathName`](../../../symbols/78.md#sym-789d9962dc4a9999122dd8db66cb2995c239b02b): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L249), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L258)
- [`FindPathNameNoExtension`](../../../symbols/9e.md#sym-9e09a88f885e0e2422306e0333b8544dc484f3b3): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L269)
- [`GenerateSkinnedMesh`](../../../symbols/00.md#sym-0060cc459daa8b81ac3c54fc0343e48163003e8c): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L170)
- [`GetBoneName`](../../../symbols/96.md#sym-96f82afdc5a9ece308a5ef94c341425cca08b5b0): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L67)
- [`GetCreationParameters`](../../../symbols/9a.md#sym-9a279aed7945d73b8ac2542bbee0bd84dfb14032): [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L326)
- [`GetData`](../../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L307)
- [`GetFileTree`](../../../symbols/ac.md#sym-aca62cd90f1063a256c8086ff6cf3fbf59730051): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L235)
- [`GetInstance`](../../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L235), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L287), [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L457)
- [`GetNumBones`](../../../symbols/0e.md#sym-0e190ab00e797163cf30d75f35c3510016499fc3): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L59), [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L427)
- [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L457)
- [`GetSize`](../../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L308)
- [`GetSkinFilePath`](../../../symbols/24.md#sym-24548dc17179d3761069fe5ebd3bd949d5c510ad): [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L295)
- [`Init_Detail_Texture`](../../../symbols/39.md#sym-392b626ce5edb6f6d6386c8b6feee5f005dea443): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L41)
- [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa): [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L287)
- [`LoadFileDec`](../../../symbols/1b.md#sym-1b17fe5cae69eea0c8bf4ab76df97ebbaf8afe7b): [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L305)
- [`MessageBox`](../../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L468)
- [`OpenFile`](../../../symbols/f8.md#sym-f89511e6449f4d72c17e5b2730171b3d593b5ed7): [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L465)
- [`ReleaseAttributeTable`](../../../symbols/df.md#sym-df70d149e08cb16cb82657416c794927ced5b472): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L204), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L209), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L380)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L197)
- [`SAFE_RELEASE`](../../../symbols/ff.md#sym-ff783a204496f5618ae07e8275080ee07c779df2): [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L310), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L316), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L373)
- [`SaveNORMAL`](../../../symbols/85.md#sym-85123a23e05d5bd9493a38c1ae9f74f13f3a0f58): [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L474), [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L495)
- [`SetupBoneMatrixPointers`](../../../symbols/25.md#sym-2594595e2dadc51f22a181d85716761e46e6f7ff): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L120), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L127), [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L320)
- [`SetupBoneMatrixPointersOnMesh`](../../../symbols/9d.md#sym-9d2cf2821e3e740e7e0af1ded37b456005dfec78): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L113)
- [`SetupNameOnMeshContainer`](../../../symbols/33.md#sym-33a1d81b374d429449a3959e3458a6582b657a02): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L321)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L88), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L284), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L285)
- [`UpdateFrameMatrices`](../../../symbols/91.md#sym-917e56309e5bbb9f2b5c8530d5daaada2862ccd8): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L149), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L154), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L337)
- [`UpdateSkinningMethod`](../../../symbols/ec.md#sym-ec38aedabffe9103cdcb574c9c1bd583f5ffca06): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L177), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L182), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L355)
- [`V_RETURN`](../../../symbols/25.md#sym-256a4845112911f989a60ca02aefa354219bcacd): [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L311), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L317), [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L320), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L321), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L322)
- [`_T`](../../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L461), [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L468)
- [`append`](../../../symbols/db.md#sym-db43bff34c78044870bc6b1ae2aa16902bb1bb8a): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L248)
- [`begin`](../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L240)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L243), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L249), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L253), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L258), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L262), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L265), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L269), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L272), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L275), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L305), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L317), [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L461), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L465)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L459)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L240)
- [`erase`](../../../symbols/f9.md#sym-f9423825bbdc0bb8f4adc5b2b82bf13d7b5a9d50): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L247)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L38)
- [`rfind`](../../../symbols/f2.md#sym-f2fd376ee76abd02596bfe26dbca5a3f3236f014): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L244), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L263), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L273)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L296)
- [`strcmp`](../../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L389)
- [`string`](../../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L249), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L258), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L269)
- [`strlen`](../../../symbols/6c.md#sym-6c19df52f4536474beeb594b4c186a34750bfbba): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L86)
- [`transform`](../../../symbols/dd.md#sym-dd8ce13ad1ba5d660b1c242d9f2cb063a8429155): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L240)

## Lexical fallback (review macro or parser coverage)
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L52) `DxBoneTrans* pBoneTrans;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L73) `else`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L144) `else`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L164) `SMeshContainer *pMeshContainer;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L191) `SMeshContainer *pMeshContainer;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L213) `HRESULT DxSkinMesh9::StaticCreate (IDirect3DDevice9* pd3dDevice )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L218) `HRESULT DxSkinMesh9::StaticResetDevice ( IDirect3DDevice9* pd3dDevice )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L233) `std::string DxSkinMesh9::GetSkinFilePath( const char* szFileName, BOOL &bEncrypted )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L281) `HRESULT DxSkinMesh9::OnCreateSkin ( IDirect3DDevice9* pd3dDevice, const char* szSkinFile, const char *szSkeletonFile, BOOL bThread )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L314) `else`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L342) `void DxSkinMesh9::OnSkinFrameRender ( IDirect3DDevice9* pd3dDevice, double fTime, float fElapsedTime )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L383) `SMeshContainer* DxSkinMesh9::FindMeshContainer ( LPD3DXFRAME pFrame, char *szName )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L408) `SFrame* DxSkinMesh9::FindFrame ( char *szName )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L415) `SFrame* DxSkinMesh9::FindParentFrame ( SFrame* pFrame )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L422) `HRESULT DxSkinMesh9::CalculateBoundingBox ( LPDIRECT3DDEVICEQ pd3dDevice, SMeshContainer* pmcMesh, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L455) `void DxSkinMesh9::SaveNORMAL( TCHAR* pName )`

## Parser issue locations
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L61) ERROR
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp#L91) ERROR
