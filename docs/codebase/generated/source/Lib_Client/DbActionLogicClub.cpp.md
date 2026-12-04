# RanSource/Lib_Client/DbActionLogicClub.cpp

Source: [RanSource/Lib_Client/DbActionLogicClub.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp)

- Encoding: `cp949`; lines: 560
- Parsed function definitions: 50; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L2) `./DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L3) `../Lib_Network/s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L5) `../Lib_Network/s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L9) `#endif`

## Function list
- [L19–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L19-L27) `CCreateClub::CCreateClub( DWORD dwClientID, CString strClubName, DWORD dwChaNum )` → [`CCreateClub`](../../symbols/5b.md#sym-5b0a001347f6869ad85d66eca55ff2070b30199f)
- [L29–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L29-L63) `int CCreateClub::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L72–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L72-L78) `CDeleteClub::CDeleteClub( DWORD dwClub, DWORD dwChaNum) : m_dwClub( dwClub ) , m_dwChaNum( dwChaNum )` → [`CDeleteClub`](../../symbols/72.md#sym-72d754c6e50cd8c53176fc34c26ac069e41e6a00)
- [L80–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L80-L84) `int CDeleteClub::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L91–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L91-L97) `CSetClubRank::CSetClubRank( DWORD dwClub, DWORD dwRank ) : m_dwClub( dwClub ) , m_dwRank( dwRank )` → [`CSetClubRank`](../../symbols/d3.md#sym-d353d70d9cfd8db08cb11a2902ae4e55c6b38119)
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L99-L102) `int CSetClubRank::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L111–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L111-L137) `CWriteClubMarkImage::CWriteClubMarkImage( DWORD dwClub, DWORD dwMarkVer, BYTE* pData, int nSize) : m_nSize(0) , m_dwMarkVer(0) , m_dwClub(0)` → [`CWriteClubMarkImage`](../../symbols/49.md#sym-49e0ce782a12511668e3c30d0b26da994467714e)
- [L139–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L139-L141) `CWriteClubMarkImage::~CWriteClubMarkImage()` → [`~CWriteClubMarkImage`](../../symbols/0c.md#sym-0c57bd6f60f3b878e6739d60ac77c19bf15d077d)
- [L143–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L143-L149) `int CWriteClubMarkImage::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L156–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L156-L162) `CSetClubDissolutionTime::CSetClubDissolutionTime( DWORD dwClub, __time64_t tDiss ) : m_dwClub( dwClub )` → [`CSetClubDissolutionTime`](../../symbols/45.md#sym-45fc28b9ab83996593024c1efa6935f3ffee1975)
- [L164–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L164-L168) `int CSetClubDissolutionTime::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L176–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L176-L182) `CSetClubAllianceSec::CSetClubAllianceSec( DWORD dwClub, __time64_t tSec ) : m_dwClub( dwClub )` → [`CSetClubAllianceSec`](../../symbols/d6.md#sym-d62a988fc756c78963fc4220b99f45b6856be2f9)
- [L184–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L184-L188) `int CSetClubAllianceSec::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L196–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L196-L202) `CSetClubAllianceDis::CSetClubAllianceDis( DWORD dwClub, __time64_t tDis ) : m_dwClub( dwClub )` → [`CSetClubAllianceDis`](../../symbols/ad.md#sym-ade147960010bcc7c9a94c75d5449d5e8457fe43)
- [L204–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L204-L208) `int CSetClubAllianceDis::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L217–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L217-L223) `CSetClubAuthorityTime::CSetClubAuthorityTime( DWORD dwClub, __time64_t tAuthority ) : m_dwClub( dwClub )` → [`CSetClubAuthorityTime`](../../symbols/0a.md#sym-0a7dd5156734293f4496466410579727551f5a4e)
- [L225–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L225-L229) `int CSetClubAuthorityTime::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L238–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L238-L244) `CAddClubMember::CAddClubMember( DWORD dwClub, DWORD dwChaNum ) : m_dwClub( dwClub ) , m_dwChaNum( dwChaNum )` → [`CAddClubMember`](../../symbols/9b.md#sym-9b555c5c2baf37d90fc1baa1f6d3c7012be4899e)
- [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L246-L249) `int CAddClubMember::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L255–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L255-L259) `CDeleteClubMember::CDeleteClubMember( DWORD dwChaNum ) : m_dwChaNum( dwChaNum )` → [`CDeleteClubMember`](../../symbols/27.md#sym-27ec98b92f1c6321ff85562ab5e095df75077a21)
- [L261–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L261-L265) `int CDeleteClubMember::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L272–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L272-L278) `CSetClubMoney::CSetClubMoney( DWORD dwClub, LONGLONG llMoney ) : m_dwClub( dwClub ) , m_llMoney( llMoney )` → [`CSetClubMoney`](../../symbols/35.md#sym-35475191e88ed9e309395b96d7fe3fd17bb54bc2)
- [L280–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L280-L284) `int CSetClubMoney::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L291–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L291-L297) `CSetClubIncomeMoney::CSetClubIncomeMoney( DWORD dwClub, LONGLONG llMoney ) : m_dwClub( dwClub ) , m_llMoney( llMoney )` → [`CSetClubIncomeMoney`](../../symbols/ed.md#sym-ed4ccb8e800c87dc0530469239a4a71adb078a0c)
- [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L299-L303) `int CSetClubIncomeMoney::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L311–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L311-L326) `CWriteClubStorage::CWriteClubStorage( DWORD dwClub, const BYTE* pData, int nSize ) : m_dwClub(0) , m_pData(NULL) , m_nSize(0)` → [`CWriteClubStorage`](../../symbols/55.md#sym-55016a0e49df7d69e20f04673e3ca61c0c76f02a)
- [L328–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L328-L331) `CWriteClubStorage::~CWriteClubStorage()` → [`~CWriteClubStorage`](../../symbols/69.md#sym-69cc009fac83344fbe55e3d26ac511a4667c77b9)
- [L333–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L333-L339) `int CWriteClubStorage::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L341–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L341-L349) `CGetClubStorage::CGetClubStorage( DWORD _dwClientID, DWORD _dwCharID, DWORD _dwClubID ) : m_dwClientID( _dwClientID ) , m_dwCharID( _dwCharID ) , m_dwClubID( _dwClubID )` → [`CGetClubStorage`](../../symbols/c0.md#sym-c0113af98dc31e6386848d18fa5ddaf2c3a918ed)
- [L351–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L351-L382) `int CGetClubStorage::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L389–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L389-L394) `CSetClubMasterFlags::CSetClubMasterFlags(DWORD dwClub, DWORD dwChaNum, DWORD dwSubMasterFlags)` → [`CSetClubMasterFlags`](../../symbols/97.md#sym-97a6e8b701d739738edf7c59ca3523bb2538365e)
- [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L396-L399) `int CSetClubMasterFlags::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L410–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L410-L414) `CSetClubAlliance::CSetClubAlliance(DWORD dwClubP, DWORD dwClubS)` → [`CSetClubAlliance`](../../symbols/43.md#sym-43d30e663141ad64b8351bdb4658e2572210ca39)
- [L416–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L416-L419) `int CSetClubAlliance::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L425–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L425-L429) `CDelClubAlliance::CDelClubAlliance(DWORD dwClubP, DWORD dwClubS)` → [`CDelClubAlliance`](../../symbols/a6.md#sym-a6d5d2d14c1ee9ce835b3a89ad614f4c15de0748)
- [L431–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L431-L434) `int CDelClubAlliance::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L441–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L441-L447) `CSetClubBattle::CSetClubBattle(DWORD dwClubP, DWORD dwClubS, DWORD dwEndTime, bool bAlliance ) : m_dwClubP ( dwClubP ) , m_dwClubS ( dwClubS ) , m_dwEndTime ( dwEndTime ) , m_bAlliance ( bAlliance )` → [`CSetClubBattle`](../../symbols/40.md#sym-401c5b24b1a6fbc581324bdef2a9455fcfe860a7)
- [L449–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L449-L452) `int CSetClubBattle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L461–475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L461-L475) `CEndClubBattle::CEndClubBattle( DWORD dwClubP, DWORD dwClubS, int nFlag, int nGuKillNum, int nGuDeathNum, bool bAlliance )` → [`CEndClubBattle`](../../symbols/c7.md#sym-c743ce0e7a7d2d2460e159d47a10727c65a7adcc)
- [L477–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L477-L481) `int CEndClubBattle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L491–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L491-L501) `CSaveClubBattle::CSaveClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuKillNum, int nGuDeathNum )` → [`CSaveClubBattle`](../../symbols/d7.md#sym-d7a6e9ad6b347bc8e8571e69291c0972db02cbf0)
- [L503–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L503-L506) `int CSaveClubBattle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L508–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L508-L511) `CReSetAllianceBattle:: CReSetAllianceBattle( DWORD dwClub ) : m_dwClub ( dwClub )` → [`CReSetAllianceBattle`](../../symbols/d0.md#sym-d08a50d42152bde2d4f132dc9b87021af87bf4a9)
- [L513–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L513-L516) `int CReSetAllianceBattle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L521–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L521-L531) `CSetClubNotice::CSetClubNotice(DWORD dwClub, const char* szClubNotice)` → [`CSetClubNotice`](../../symbols/6d.md#sym-6dd34887b111ce321890212d4c13c3b4a9f0f0e7)
- [L533–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L533-L536) `int CSetClubNotice::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L540–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L540-L544) `CSetClubDeputy::CSetClubDeputy(DWORD dwClub, DWORD dwDeputy)` → [`CSetClubDeputy`](../../symbols/fb.md#sym-fbc8b13074da6a018cf2f6ca53fec74e8c50b990)
- [L546–549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L546-L549) `int CSetClubDeputy::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L551–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L551-L555) `CSetClubAuthority::CSetClubAuthority(DWORD dwClub, DWORD dwMasterID)` → [`CSetClubAuthority`](../../symbols/1d.md#sym-1d41344ac9c716f0f81f2ab0e6edf022f62a577e)
- [L557–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L557-L560) `int CSetClubAuthority::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)

### CCreateClub::CCreateClub — [L19–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L19-L27)

`CCreateClub::CCreateClub( DWORD dwClientID, CString strClubName, DWORD dwChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L24) **assignment_expression** `m_dwClient = dwClientID`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L25) **assignment_expression** `m_strClubName = strClubName`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L26) **assignment_expression** `m_dwChaNum = dwChaNum`

### CCreateClub::Execute — [L29–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L29-L63)

`int CCreateClub::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L32) **call_expression** `m_pDbManager->CreateClub(m_strClubName, m_dwChaNum)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L32) **init_declarator** `nRETCODE = m_pDbManager->CreateClub(m_strClubName, m_dwChaNum)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L35) **assignment_expression** `NetMsgDb2Agt.dwMasterID = m_dwChaNum`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L36) **assignment_expression** `NetMsgDb2Agt.dwClubID = 0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L37) **call_expression** `StringCchCopy ( NetMsgDb2Agt.szClubName, CHAR_SZNAME, m_strClubName.GetString() )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L37) **call_expression** `m_strClubName.GetString()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L39) **switch_statement** `switch ( nRETCODE )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L41) **case_statement** `case -1`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L42) **assignment_expression** `NetMsgDb2Agt.emFB = EMCLUB_NEW_FB_ALREADY`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L43) **break_statement** `break;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L45) **case_statement** `case -2`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L46) **assignment_expression** `NetMsgDb2Agt.emFB = EMCLUB_NEW_FB_NAME`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L47) **break_statement** `break;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L49) **case_statement** `case CLUB_NULL`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L50) **assignment_expression** `NetMsgDb2Agt.emFB = EMCLUB_NEW_FB_FAIL`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L51) **break_statement** `break;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L53) **case_statement** `default`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L54) **assignment_expression** `NetMsgDb2Agt.emFB = EMCLUB_NEW_FB_OK`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L55) **assignment_expression** `NetMsgDb2Agt.dwClubID = nRETCODE`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L56) **break_statement** `break;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L59) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L59) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L60) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &NetMsgDb2Agt )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L60) **cast_expression** `(char*) &NetMsgDb2Agt`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L62) **return_statement** `return nRETCODE;`

### CDeleteClub::CDeleteClub — [L72–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L72-L78)

`CDeleteClub::CDeleteClub( DWORD dwClub, DWORD dwChaNum) : m_dwClub( dwClub ) , m_dwChaNum( dwChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDeleteClub::Execute — [L80–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L80-L84)

`int CDeleteClub::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L83) **call_expression** `m_pDbManager->DeleteClub(m_dwClub, m_dwChaNum)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L83) **return_statement** `return m_pDbManager->DeleteClub(m_dwClub, m_dwChaNum);`

### CSetClubRank::CSetClubRank — [L91–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L91-L97)

`CSetClubRank::CSetClubRank( DWORD dwClub, DWORD dwRank ) : m_dwClub( dwClub ) , m_dwRank( dwRank )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetClubRank::Execute — [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L99-L102)

`int CSetClubRank::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L101) **call_expression** `m_pDbManager->SetClubRank(m_dwClub, m_dwRank)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L101) **return_statement** `return m_pDbManager->SetClubRank(m_dwClub, m_dwRank);`

### CWriteClubMarkImage::CWriteClubMarkImage — [L111–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L111-L137)

`CWriteClubMarkImage::CWriteClubMarkImage( DWORD dwClub, DWORD dwMarkVer, BYTE* pData, int nSize) : m_nSize(0) , m_dwMarkVer(0) , m_dwClub(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L120) **binary_expression** `pData != NULL`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L120) **if_statement** `if (pData != NULL)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L122) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L122) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L122) **cast_expression** `(int) (sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L122) **init_declarator** `nMaxSize = (int) (sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L122) **sizeof_expression** `sizeof(DWORD)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L124) **assignment_expression** `m_dwClub = dwClub`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L125) **assignment_expression** `m_dwMarkVer = dwMarkVer`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L127) **binary_expression** `nSize <= 0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L127) **binary_expression** `nSize <= 0 \|\| nSize > nMaxSize`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L127) **binary_expression** `nSize > nMaxSize`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L127) **if_statement** `if ( nSize <= 0 \|\| nSize > nMaxSize )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L129) **assignment_expression** `m_nSize = 0`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L133) **assignment_expression** `m_nSize = nSize`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L134) **call_expression** `memcpy ( m_aryMark, pData, nSize )`

### CWriteClubMarkImage::~CWriteClubMarkImage — [L139–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L139-L141)

`CWriteClubMarkImage::~CWriteClubMarkImage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CWriteClubMarkImage::Execute — [L143–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L143-L149)

`int CWriteClubMarkImage::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L145) **binary_expression** `m_nSize > 0`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L145) **if_statement** `if (m_nSize > 0)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L146) **call_expression** `m_pDbManager->WriteClubMarkImage(m_dwClub, m_dwMarkVer, m_aryMark, m_nSize)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L146) **return_statement** `return m_pDbManager->WriteClubMarkImage(m_dwClub, m_dwMarkVer, m_aryMark, m_nSize);`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L148) **return_statement** `return DB_ERROR;`

### CSetClubDissolutionTime::CSetClubDissolutionTime — [L156–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L156-L162)

`CSetClubDissolutionTime::CSetClubDissolutionTime( DWORD dwClub, __time64_t tDiss ) : m_dwClub( dwClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L161) **assignment_expression** `m_tDiss = tDiss`

### CSetClubDissolutionTime::Execute — [L164–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L164-L168)

`int CSetClubDissolutionTime::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L167) **call_expression** `m_pDbManager->SetClubDissolutionTime(m_dwClub, m_tDiss)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L167) **return_statement** `return m_pDbManager->SetClubDissolutionTime(m_dwClub, m_tDiss);`

### CSetClubAllianceSec::CSetClubAllianceSec — [L176–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L176-L182)

`CSetClubAllianceSec::CSetClubAllianceSec( DWORD dwClub, __time64_t tSec ) : m_dwClub( dwClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L181) **assignment_expression** `m_tSec = tSec`

### CSetClubAllianceSec::Execute — [L184–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L184-L188)

`int CSetClubAllianceSec::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L187) **call_expression** `m_pDbManager->SetClubAllianceSec( m_dwClub, m_tSec )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L187) **return_statement** `return m_pDbManager->SetClubAllianceSec( m_dwClub, m_tSec );`

### CSetClubAllianceDis::CSetClubAllianceDis — [L196–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L196-L202)

`CSetClubAllianceDis::CSetClubAllianceDis( DWORD dwClub, __time64_t tDis ) : m_dwClub( dwClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L201) **assignment_expression** `m_tDis = tDis`

### CSetClubAllianceDis::Execute — [L204–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L204-L208)

`int CSetClubAllianceDis::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L207) **call_expression** `m_pDbManager->SetClubAllianceDis( m_dwClub, m_tDis )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L207) **return_statement** `return m_pDbManager->SetClubAllianceDis( m_dwClub, m_tDis );`

### CSetClubAuthorityTime::CSetClubAuthorityTime — [L217–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L217-L223)

`CSetClubAuthorityTime::CSetClubAuthorityTime( DWORD dwClub, __time64_t tAuthority ) : m_dwClub( dwClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L222) **assignment_expression** `m_tAuthority = tAuthority`

### CSetClubAuthorityTime::Execute — [L225–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L225-L229)

`int CSetClubAuthorityTime::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L228) **call_expression** `m_pDbManager->SetClubAuthorityTime( m_dwClub, m_tAuthority )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L228) **return_statement** `return m_pDbManager->SetClubAuthorityTime( m_dwClub, m_tAuthority );`

### CAddClubMember::CAddClubMember — [L238–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L238-L244)

`CAddClubMember::CAddClubMember( DWORD dwClub, DWORD dwChaNum ) : m_dwClub( dwClub ) , m_dwChaNum( dwChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CAddClubMember::Execute — [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L246-L249)

`int CAddClubMember::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L248) **call_expression** `m_pDbManager->AddClubMember(m_dwClub, m_dwChaNum)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L248) **return_statement** `return m_pDbManager->AddClubMember(m_dwClub, m_dwChaNum);`

### CDeleteClubMember::CDeleteClubMember — [L255–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L255-L259)

`CDeleteClubMember::CDeleteClubMember( DWORD dwChaNum ) : m_dwChaNum( dwChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDeleteClubMember::Execute — [L261–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L261-L265)

`int CDeleteClubMember::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L264) **call_expression** `m_pDbManager->DeleteClubMember(m_dwChaNum)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L264) **return_statement** `return m_pDbManager->DeleteClubMember(m_dwChaNum);`

### CSetClubMoney::CSetClubMoney — [L272–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L272-L278)

`CSetClubMoney::CSetClubMoney( DWORD dwClub, LONGLONG llMoney ) : m_dwClub( dwClub ) , m_llMoney( llMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetClubMoney::Execute — [L280–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L280-L284)

`int CSetClubMoney::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L283) **call_expression** `m_pDbManager->SetClubMoney( m_dwClub, m_llMoney )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L283) **return_statement** `return m_pDbManager->SetClubMoney( m_dwClub, m_llMoney );`

### CSetClubIncomeMoney::CSetClubIncomeMoney — [L291–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L291-L297)

`CSetClubIncomeMoney::CSetClubIncomeMoney( DWORD dwClub, LONGLONG llMoney ) : m_dwClub( dwClub ) , m_llMoney( llMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetClubIncomeMoney::Execute — [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L299-L303)

`int CSetClubIncomeMoney::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L302) **call_expression** `m_pDbManager->SetClubIncomeMoney( m_dwClub, m_llMoney )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L302) **return_statement** `return m_pDbManager->SetClubIncomeMoney( m_dwClub, m_llMoney );`

### CWriteClubStorage::CWriteClubStorage — [L311–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L311-L326)

`CWriteClubStorage::CWriteClubStorage( DWORD dwClub, const BYTE* pData, int nSize ) : m_dwClub(0) , m_pData(NULL) , m_nSize(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L319) **binary_expression** `(pData != NULL) && (nSize > 0)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L319) **binary_expression** `(pData != NULL) && (nSize > 0) && (dwClub > 0)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L319) **binary_expression** `dwClub > 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L319) **binary_expression** `nSize > 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L319) **binary_expression** `pData != NULL`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L319) **if_statement** `if ((pData != NULL) && (nSize > 0) && (dwClub > 0))`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L321) **assignment_expression** `m_dwClub = dwClub`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L322) **assignment_expression** `m_nSize = nSize`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L323) **assignment_expression** `m_pData = new BYTE[nSize]`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L323) **new_expression** `new BYTE[nSize]`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L324) **call_expression** `memcpy(m_pData, pData, nSize)`

### CWriteClubStorage::~CWriteClubStorage — [L328–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L328-L331)

`CWriteClubStorage::~CWriteClubStorage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L330) **call_expression** `SAFE_DELETE_ARRAY(m_pData)`

### CWriteClubStorage::Execute — [L333–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L333-L339)

`int CWriteClubStorage::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L335) **binary_expression** `(m_pData!=NULL) && (m_nSize>0)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L335) **binary_expression** `m_nSize>0`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L335) **binary_expression** `m_pData!=NULL`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L335) **if_statement** `if ( (m_pData!=NULL) && (m_nSize>0) )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L336) **call_expression** `m_pDbManager->WriteClubStorage(m_dwClub, m_pData, m_nSize)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L336) **return_statement** `return m_pDbManager->WriteClubStorage(m_dwClub, m_pData, m_nSize);`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L338) **return_statement** `return DB_ERROR;`

### CGetClubStorage::CGetClubStorage — [L341–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L341-L349)

`CGetClubStorage::CGetClubStorage( DWORD _dwClientID, DWORD _dwCharID, DWORD _dwClubID ) : m_dwClientID( _dwClientID ) , m_dwCharID( _dwCharID ) , m_dwClubID( _dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CGetClubStorage::Execute — [L351–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L351-L382)

`int CGetClubStorage::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L356) **call_expression** `m_pDbManager->GetClubMoney ( m_dwClubID )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L356) **init_declarator** `lnMoney = m_pDbManager->GetClubMoney ( m_dwClubID )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L357) **binary_expression** `lnMoney < 0`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L357) **if_statement** `if ( lnMoney < 0 )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L360) **return_statement** `return NET_OK;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L363) **init_declarator** `*pSTREAM = new CByteStream`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L363) **new_expression** `new CByteStream`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L364) **assignment_expression** `nRetCode = m_pDbManager->ReadClubStorage ( m_dwClubID, *pSTREAM )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L364) **call_expression** `m_pDbManager->ReadClubStorage ( m_dwClubID, *pSTREAM )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L365) **binary_expression** `nRetCode == DB_ERROR`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L365) **if_statement** `if (nRetCode == DB_ERROR)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L369) **call_expression** `SAFE_DELETE(pSTREAM)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L370) **return_statement** `return NET_OK;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L374) **assignment_expression** `NetMsg.m_dwCharID = m_dwCharID`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L375) **assignment_expression** `NetMsg.m_dwClubID = m_dwClubID`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L376) **assignment_expression** `NetMsg.m_lnStorageMoney = lnMoney`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L377) **assignment_expression** `NetMsg.m_pStream = pSTREAM`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L378) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L378) **init_declarator** `* pFieldServer = reinterpret_cast<CFieldServer*> (pServer)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L379) **call_expression** `pFieldServer->InsertMsg ( m_dwClientID, (char*) &NetMsg )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L379) **cast_expression** `(char*) &NetMsg`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L381) **return_statement** `return NET_OK;`

### CSetClubMasterFlags::CSetClubMasterFlags — [L389–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L389-L394)

`CSetClubMasterFlags::CSetClubMasterFlags(DWORD dwClub, DWORD dwChaNum, DWORD dwSubMasterFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L391) **assignment_expression** `m_dwClub = dwClub`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L392) **assignment_expression** `m_dwChaNum = dwChaNum`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L393) **assignment_expression** `m_dwSubMasterFlags = dwSubMasterFlags`

### CSetClubMasterFlags::Execute — [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L396-L399)

`int CSetClubMasterFlags::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L398) **call_expression** `m_pDbManager->SetClubMasterFlags(m_dwClub, m_dwChaNum, m_dwSubMasterFlags)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L398) **return_statement** `return m_pDbManager->SetClubMasterFlags(m_dwClub, m_dwChaNum, m_dwSubMasterFlags);`

### CSetClubAlliance::CSetClubAlliance — [L410–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L410-L414)

`CSetClubAlliance::CSetClubAlliance(DWORD dwClubP, DWORD dwClubS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L412) **assignment_expression** `m_dwClubP = dwClubP`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L413) **assignment_expression** `m_dwClubS = dwClubS`

### CSetClubAlliance::Execute — [L416–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L416-L419)

`int CSetClubAlliance::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L418) **call_expression** `m_pDbManager->SetClubAlliance(m_dwClubP, m_dwClubS)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L418) **return_statement** `return m_pDbManager->SetClubAlliance(m_dwClubP, m_dwClubS);`

### CDelClubAlliance::CDelClubAlliance — [L425–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L425-L429)

`CDelClubAlliance::CDelClubAlliance(DWORD dwClubP, DWORD dwClubS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L427) **assignment_expression** `m_dwClubP = dwClubP`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L428) **assignment_expression** `m_dwClubS = dwClubS`

### CDelClubAlliance::Execute — [L431–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L431-L434)

`int CDelClubAlliance::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L433) **call_expression** `m_pDbManager->DelClubAlliance(m_dwClubP, m_dwClubS)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L433) **return_statement** `return m_pDbManager->DelClubAlliance(m_dwClubP, m_dwClubS);`

### CSetClubBattle::CSetClubBattle — [L441–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L441-L447)

`CSetClubBattle::CSetClubBattle(DWORD dwClubP, DWORD dwClubS, DWORD dwEndTime, bool bAlliance ) : m_dwClubP ( dwClubP ) , m_dwClubS ( dwClubS ) , m_dwEndTime ( dwEndTime ) , m_bAlliance ( bAlliance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetClubBattle::Execute — [L449–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L449-L452)

`int CSetClubBattle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L451) **call_expression** `m_pDbManager->SetClubBattle(m_dwClubP, m_dwClubS, m_dwEndTime, (int)m_bAlliance )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L451) **cast_expression** `(int)m_bAlliance`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L451) **return_statement** `return m_pDbManager->SetClubBattle(m_dwClubP, m_dwClubS, m_dwEndTime, (int)m_bAlliance );`

### CEndClubBattle::CEndClubBattle — [L461–475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L461-L475)

`CEndClubBattle::CEndClubBattle( DWORD dwClubP, DWORD dwClubS, int nFlag, int nGuKillNum, int nGuDeathNum, bool bAlliance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L469) **assignment_expression** `m_dwClubP = dwClubP`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L470) **assignment_expression** `m_dwClubS = dwClubS`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L471) **assignment_expression** `m_nFlag = nFlag`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L472) **assignment_expression** `m_nGuKillNum = nGuKillNum`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L473) **assignment_expression** `m_nGuDeathNum = nGuDeathNum`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L474) **assignment_expression** `m_bAlliance = bAlliance`

### CEndClubBattle::Execute — [L477–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L477-L481)

`int CEndClubBattle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L479–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L479-L480) **call_expression** `m_pDbManager->EndClubBattle(m_dwClubP, m_dwClubS, m_nFlag, m_nGuKillNum, m_nGuDeathNum, m_bAlliance)`
- [L479–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L479-L480) **return_statement** `return m_pDbManager->EndClubBattle(m_dwClubP, m_dwClubS, m_nFlag, m_nGuKillNum, m_nGuDeathNum, m_bAlliance);`

### CSaveClubBattle::CSaveClubBattle — [L491–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L491-L501)

`CSaveClubBattle::CSaveClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuKillNum, int nGuDeathNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L497) **assignment_expression** `m_dwClubP = dwClubP`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L498) **assignment_expression** `m_dwClubS = dwClubS`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L499) **assignment_expression** `m_nGuKillNum = nGuKillNum`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L500) **assignment_expression** `m_nGuDeathNum = nGuDeathNum`

### CSaveClubBattle::Execute — [L503–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L503-L506)

`int CSaveClubBattle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L505) **call_expression** `m_pDbManager->SaveClubBattle(m_dwClubP, m_dwClubS, m_nGuKillNum, m_nGuDeathNum)`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L505) **return_statement** `return m_pDbManager->SaveClubBattle(m_dwClubP, m_dwClubS, m_nGuKillNum, m_nGuDeathNum);`

### CReSetAllianceBattle:: CReSetAllianceBattle — [L508–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L508-L511)

`CReSetAllianceBattle:: CReSetAllianceBattle( DWORD dwClub ) : m_dwClub ( dwClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CReSetAllianceBattle::Execute — [L513–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L513-L516)

`int CReSetAllianceBattle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L515) **call_expression** `m_pDbManager->ReSetAllianceBattle( m_dwClub )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L515) **return_statement** `return m_pDbManager->ReSetAllianceBattle( m_dwClub );`

### CSetClubNotice::CSetClubNotice — [L521–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L521-L531)

`CSetClubNotice::CSetClubNotice(DWORD dwClub, const char* szClubNotice)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L523) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L523) **binary_expression** `sizeof(char) * (EMCLUB_NOTICE_LEN+1)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L523) **call_expression** `memset(m_szNotice, 0, sizeof(char) * (EMCLUB_NOTICE_LEN+1))`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L523) **sizeof_expression** `sizeof(char)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L525) **assignment_expression** `m_dwClub = dwClub`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L528) **assignment_expression** `strTemp = szClubNotice`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L529) **call_expression** `_T("<string>")`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L529) **call_expression** `strTemp.Replace(_T("<string>"), _T("<string>"))`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L530) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L530) **call_expression** `StringCchCopy(m_szNotice, EMCLUB_NOTICE_LEN+1, strTemp.GetString())`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L530) **call_expression** `strTemp.GetString()`

### CSetClubNotice::Execute — [L533–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L533-L536)

`int CSetClubNotice::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L535) **call_expression** `m_pDbManager->SetClubNotice(m_dwClub, (const char*) m_szNotice)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L535) **cast_expression** `(const char*) m_szNotice`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L535) **return_statement** `return m_pDbManager->SetClubNotice(m_dwClub, (const char*) m_szNotice);`

### CSetClubDeputy::CSetClubDeputy — [L540–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L540-L544)

`CSetClubDeputy::CSetClubDeputy(DWORD dwClub, DWORD dwDeputy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L542) **assignment_expression** `m_dwClub = dwClub`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L543) **assignment_expression** `m_dwDeputy = dwDeputy`

### CSetClubDeputy::Execute — [L546–549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L546-L549)

`int CSetClubDeputy::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L548) **call_expression** `m_pDbManager->SetClubDeputy(m_dwClub, m_dwDeputy)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L548) **return_statement** `return m_pDbManager->SetClubDeputy(m_dwClub, m_dwDeputy);`

### CSetClubAuthority::CSetClubAuthority — [L551–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L551-L555)

`CSetClubAuthority::CSetClubAuthority(DWORD dwClub, DWORD dwMasterID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L553) **assignment_expression** `m_dwClub = dwClub`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L554) **assignment_expression** `m_dwMasterID = dwMasterID`

### CSetClubAuthority::Execute — [L557–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L557-L560)

`int CSetClubAuthority::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L559) **call_expression** `m_pDbManager->SetClubAuthority(m_dwClub, m_dwMasterID)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L559) **return_statement** `return m_pDbManager->SetClubAuthority(m_dwClub, m_dwMasterID);`

## Call-name cross-reference candidates
- [`AddClubMember`](../../symbols/13.md#sym-1369a847283ce5cf26b0cd857bbfbf9f5d977ef8): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L248)
- [`CreateClub`](../../symbols/95.md#sym-95a91f6406d9c9ed3808d5af9971c49388d1dfaf): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L32)
- [`DelClubAlliance`](../../symbols/cc.md#sym-cca27b424dc4583ec7b802adb59cd070306f1fe8): [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L433)
- [`DeleteClub`](../../symbols/53.md#sym-5358d6aac74c4d6dcda2e83c729a14a88d1bcdb2): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L83)
- [`DeleteClubMember`](../../symbols/b5.md#sym-b5a760fdf29ac37ef8eeadf32f92e19e40e3a3fd): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L264)
- [`EndClubBattle`](../../symbols/8c.md#sym-8c63ebc0f1d5e04ce4e57f04a7189b2aa38b38bd): [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L479)
- [`GetClubMoney`](../../symbols/a9.md#sym-a97c68039bec78dc80485ee6afdd500454ad7653): [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L356)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L37), [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L530)
- [`InsertMsg`](../../symbols/c8.md#sym-c818362871dd8f6f21a94cbfce52bbb9f9abafa8): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L60), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L379)
- [`ReSetAllianceBattle`](../../symbols/14.md#sym-142c8cd679107f420c29c69a89791819f0438390): [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L515)
- [`ReadClubStorage`](../../symbols/fc.md#sym-fcc8835b38888e0eb67e71cb64634c3f5e076b0d): [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L364)
- [`Replace`](../../symbols/a7.md#sym-a7cf7b25a703b308887c7f1d100c4326ef20ac46): [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L529)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L369)
- [`SAFE_DELETE_ARRAY`](../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L330)
- [`SaveClubBattle`](../../symbols/ba.md#sym-bab611aca9c0a1bd7c5084b41a229e5d1c173957): [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L505)
- [`SetClubAlliance`](../../symbols/93.md#sym-935a719f111c392cecba8596ce86b516fbd9881a): [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L418)
- [`SetClubAllianceDis`](../../symbols/d4.md#sym-d4757e16f017a60854e315b071ad4e3996fbd772): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L207)
- [`SetClubAllianceSec`](../../symbols/db.md#sym-dbead386a429b0ac8c32b33f4233d3539c04604b): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L187)
- [`SetClubAuthority`](../../symbols/7e.md#sym-7e726c2aff74fdf39bdb4c1874eb3c8a35b3f310): [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L559)
- [`SetClubAuthorityTime`](../../symbols/25.md#sym-2545306414a5dbb441504596ddcfd6d5573ea5fd): [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L228)
- [`SetClubBattle`](../../symbols/04.md#sym-0415a24047b1ae4c7f58cd64a615baa9541784bf): [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L451)
- [`SetClubDeputy`](../../symbols/cf.md#sym-cf390bf224935a0c57d97b699dcdad1b9459ac98): [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L548)
- [`SetClubDissolutionTime`](../../symbols/6d.md#sym-6d5de3779c4405150982b7face5d04b988456437): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L167)
- [`SetClubIncomeMoney`](../../symbols/b3.md#sym-b3e57146bd6599d2b9fa31e9c10ede32e42a815d): [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L302)
- [`SetClubMasterFlags`](../../symbols/ec.md#sym-ec7953bf5d4c963f2593cc4bba177adfd57f641f): [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L398)
- [`SetClubMoney`](../../symbols/f9.md#sym-f994e619f357bff7464cf481e6c29c675718c23b): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L283)
- [`SetClubNotice`](../../symbols/31.md#sym-319eb57631afcb6ee958806c65737900f9946a6e): [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L535)
- [`SetClubRank`](../../symbols/69.md#sym-694aa3facdd6db6f343a5257c70cfc45a8dcd54c): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L101)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L37), [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L530)
- [`WriteClubMarkImage`](../../symbols/f8.md#sym-f8803c8581c79ec81ed167b766da03ed4754aa93): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L146)
- [`WriteClubStorage`](../../symbols/eb.md#sym-eb56808cd75b524836f2960f1badd955c7cfbab7): [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L336)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L529)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L134), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L324)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L523)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L59), [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L378)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L30) `CServer* pServer )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L81) `CServer* pServer )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L99) `int CSetClubRank::Execute(CServer* pServer)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L114) `BYTE* pData,`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L131) `else`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L143) `int CWriteClubMarkImage::Execute(CServer* pServer)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L147) `else`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L165) `CServer* pServer )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L185) `CServer* pServer )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L205) `CServer* pServer )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L226) `CServer* pServer )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L246) `int CAddClubMember::Execute(CServer* pServer)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L262) `CServer* pServer )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L281) `CServer* pServer )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L300) `CServer* pServer )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L313) `const BYTE* pData,`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L333) `int CWriteClubStorage::Execute(CServer* pServer)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L337) `else`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L352) `CServer* pServer )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L396) `int CSetClubMasterFlags::Execute(CServer* pServer)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L416) `int CSetClubAlliance::Execute(CServer* pServer)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L431) `int CDelClubAlliance::Execute(CServer* pServer)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L449) `int CSetClubBattle::Execute(CServer* pServer)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L477) `int CEndClubBattle::Execute(CServer* pServer)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L503) `int CSaveClubBattle::Execute(CServer* pServer)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L513) `int CReSetAllianceBattle::Execute(CServer* pServer)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L521) `CSetClubNotice::CSetClubNotice(DWORD dwClub, const char* szClubNotice)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L533) `int CSetClubNotice::Execute(CServer* pServer)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L546) `int CSetClubDeputy::Execute(CServer* pServer)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicClub.cpp#L557) `int CSetClubAuthority::Execute(CServer* pServer)`
