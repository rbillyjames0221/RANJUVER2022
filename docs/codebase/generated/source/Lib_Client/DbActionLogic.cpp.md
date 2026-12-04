# RanSource/Lib_Client/DbActionLogic.cpp

Source: [RanSource/Lib_Client/DbActionLogic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp)

- Encoding: `cp949`; lines: 646
- Parsed function definitions: 60; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L2) `./DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L3) `./G-Logic/GLGaeaServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L4) `./G-Logic/GLChar.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLChar.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L5) `../Lib_Network/s_CSessionServer.h` — relative-exact: [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L7) `../Lib_Network/s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L8) `../Lib_Network/s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L12) `#endif`

## Function list
- [L14–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L14-L18) `CDbActSaveChar::CDbActSaveChar () : m_dwClient(UINT_MAX) , m_dwGaea(GAEAID_NULL)` → [`CDbActSaveChar`](../../symbols/03.md#sym-0340450f0f768a43f7f263be06c8f2563d1f457b)
- [L20–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L20-L22) `CDbActSaveChar::~CDbActSaveChar()` → [`~CDbActSaveChar`](../../symbols/d3.md#sym-d398e634198811854470d083caa2d3eacf939464)
- [L24–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L24-L33) `bool CDbActSaveChar::SetInfo ( DWORD dwClient, DWORD dwGaea, SCHARDATA2 *pCHARDATA )` → [`SetInfo`](../../symbols/f7.md#sym-f71af485c01d0a85dcc1bb2221e98f7f921e6ea0)
- [L35–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L35-L45) `int CDbActSaveChar::Execute ( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L47–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L47-L55) `CDbActToAgentMsg::CDbActToAgentMsg () : m_dwClientID(UINT_MAX)` → [`CDbActToAgentMsg`](../../symbols/e4.md#sym-e44b2c63bb5725ca18eabfac5651879e9317b84b)
- [L57–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L57-L59) `CDbActToAgentMsg::~CDbActToAgentMsg()` → [`~CDbActToAgentMsg`](../../symbols/3b.md#sym-3b7b7b459122039019b925e5687d0a0c0e82de9a)
- [L61–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L61-L80) `bool CDbActToAgentMsg::SetMsg ( DWORD dwClient, NET_MSG_GENERIC *nmg )` → [`SetMsg`](../../symbols/fc.md#sym-fce43cb99a49683d435be843e118a7664e70b9e5)
- [L82–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L82-L94) `int CDbActToAgentMsg::Execute ( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L96–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L96-L100) `CDelChaFriend::CDelChaFriend(int nChaP, int nChaS)` → [`CDelChaFriend`](../../symbols/c9.md#sym-c98d911f4c9bcf72ffe19236133c1e9de8bb9264)
- [L102–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L102-L106) `int CDelChaFriend::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L108–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L108-L112) `CAddChaFriend::CAddChaFriend(int nChaP, int nChaS)` → [`CAddChaFriend`](../../symbols/33.md#sym-33d9016e12dec05354672420f68065c2ab329b02)
- [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L114-L118) `int CAddChaFriend::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L120–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L120-L125) `CSetChaFriend::CSetChaFriend(int nChaP, int nChaS, int nFlag)` → [`CSetChaFriend`](../../symbols/bc.md#sym-bcac33fe7ad40a5417c31b3b1873bbaeed44bcc1)
- [L127–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L127-L131) `int CSetChaFriend::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L136–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L136-L139) `CItemChaCreateNumIncrease::CItemChaCreateNumIncrease(int nUserNum)` → [`CItemChaCreateNumIncrease`](../../symbols/d9.md#sym-d9bc4ed3c2e8106b4ac82637f8d3628b04404f9f)
- [L141–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L141-L144) `int CItemChaCreateNumIncrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L157–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L157-L162) `CSetChaStorageDate::CSetChaStorageDate(int nUserNum, int nStorageNum, __time64_t tTime)` → [`CSetChaStorageDate`](../../symbols/fe.md#sym-fefa6984baa141d6955c7076739a05330df0d660)
- [L164–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L164-L167) `int CSetChaStorageDate::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L179–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L179-L183) `CSetChaInvenNum::CSetChaInvenNum(int nChaNum, WORD wInvenLine)` → [`CSetChaInvenNum`](../../symbols/42.md#sym-422009d3d94835f2ad8986fec8afc350d46482ec)
- [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L185-L188) `int CSetChaInvenNum::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L192–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L192-L196) `CSetPremiumTime::CSetPremiumTime(int nUserNum, __time64_t tPremiumTime)` → [`CSetPremiumTime`](../../symbols/8f.md#sym-8f6477802d2dbcbd58016b1ca6d1f414c8f14cc3)
- [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L198-L201) `int CSetPremiumTime::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L206-L209) `CGetChatBlockTime::CGetChatBlockTime(int nUserNum)` → [`CGetChatBlockTime`](../../symbols/3c.md#sym-3c6fc66cf72ccae5705e5687dcede82cea8c9157)
- [L211–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L211-L217) `int CGetChatBlockTime::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L223–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L223-L227) `CSetChatBlockTime::CSetChatBlockTime(int nUserNum, __time64_t tBlockTime)` → [`CSetChatBlockTime`](../../symbols/5e.md#sym-5ebf6080c900a8b81920beea44c7cd03190a4ad9)
- [L229–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L229-L232) `int CSetChatBlockTime::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L236–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L236-L241) `CSetLastCallPos::CSetLastCallPos(int nChaNum, DWORD dwMapID, D3DXVECTOR3 vPos)` → [`CSetLastCallPos`](../../symbols/6e.md#sym-6e6d62e25572b6ffd0a0f302a5e113fdd22076b9)
- [L243–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L243-L246) `int CSetLastCallPos::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L256–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L256-L262) `CSetChaExp::CSetChaExp(int nChaNum, LONGLONG llExp) : m_nChaNum(0), m_llExp(0)` → [`CSetChaExp`](../../symbols/c0.md#sym-c0c81d12679945a06c877d5812357cae2c4f1f60)
- [L264–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L264-L267) `int CSetChaExp::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L278–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L278-L282) `CGetChaExp::CGetChaExp(int nChaNum) : m_nChaNum(0)` → [`CGetChaExp`](../../symbols/d0.md#sym-d0ee391da40610b5a29b545132b7965c8b907db8)
- [L284–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L284-L299) `int CGetChaExp::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L306–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L306-L311) `CSetClubRegion::CSetClubRegion(DWORD dwRegionID, DWORD dwClub, float fTax)` → [`CSetClubRegion`](../../symbols/26.md#sym-261669f2c82f1cd156fc8826c82ffac7ec467451)
- [L313–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L313-L316) `int CSetClubRegion::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L324–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L324-L328) `CDelClubRegion::CDelClubRegion(DWORD dwRegionID, DWORD dwClub)` → [`CDelClubRegion`](../../symbols/19.md#sym-193ae22bfe5288337d18ae116c4fc5ba68dbf060)
- [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L330-L333) `int CDelClubRegion::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L340–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L340-L356) `CRenameCharacter::CRenameCharacter( DWORD dwClientID, DWORD dwChaNum, const char* szCharName, WORD wPosX, WORD wPosY )` → [`CRenameCharacter`](../../symbols/e5.md#sym-e50fa9d2f5c71db4565f4b62c74e18c4f5dc5e31)
- [L358–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L358-L393) `int CRenameCharacter::Execute (CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L399–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L399-L405) `CSetChaHairColor::CSetChaHairColor( DWORD dwChaNum, int nHairColor )` → [`CSetChaHairColor`](../../symbols/4d.md#sym-4d8b6bbe49afcd40e889113a9a1f4b8fd447f4da)
- [L407–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L407-L410) `int CSetChaHairColor::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L415–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L415-L421) `CSetChaHairStyle::CSetChaHairStyle( DWORD dwChaNum, int nHairStyle )` → [`CSetChaHairStyle`](../../symbols/51.md#sym-51aff7caa97d67e84c97de60aae615d1b14b887e)
- [L423–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L423-L426) `int CSetChaHairStyle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L431–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L431-L437) `CSetChaFaceStyle::CSetChaFaceStyle( DWORD dwChaNum, int nFaceStyle )` → [`CSetChaFaceStyle`](../../symbols/15.md#sym-15de859d9885518d9abeb88bfbc106af8a318225)
- [L439–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L439-L442) `int CSetChaFaceStyle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L446–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L446-L460) `CSetChaGenderChange::CSetChaGenderChange( DWORD dwChaNum, int nClass, int nSex, int nFace, int nHair, int nHairColor ) : m_dwChaNum ( dwChaNum ) , m_nClass ( nClass ) , m_nSex ( nSex ) , m_nFace ( nFace ) , m_nHair ( nHair ) , m_nHairColor ( nHairColor )` → [`CSetChaGenderChange`](../../symbols/c5.md#sym-c5e0bc5759d7770ca4adf6a5ef2741cfb7988335)
- [L462–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L462-L465) `int CSetChaGenderChange::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L483–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L483-L517) `CSaveChaPos::CSaveChaPos( DWORD dwClientID, DWORD dwChaNum, DWORD dwFieldServer, DWORD dwStartMapID, DWORD dwStartGate, FLOAT fStartPosX, FLOAT fStartPosY, FLOAT fStartPosZ, DWORD dwSaveMapID, FLOAT fSavePosX, FLOAT fSavePosY, FLOAT fSavePosZ, DWORD dwLastCallMapID, FLOAT fLastCallPosX, FLOAT fLastCallPosY, FLOAT fLastCallPosZ ) : m_dwChaNum(dwChaNum) , m_dwFieldServer(dwFieldServer) , m_dwStartMapID(dwStartMapID) , m_dwStartGate(dwStartGate) , m_fStartPosX(fStartPosX) , m_fStartPosY(fStartPosY) , m_fStartPosZ(fStartPosZ) , m_dwSaveMapID(dwSaveMapID) , m_fSavePosX(fSavePosX) , m_fSavePosY(fSavePosY) , m_fSavePosZ(fSavePosZ) , m_dwLastCallMapID(dwLastCallMapID) , m_fLastCallPosX(fLastCallPosX) , m_fLastCallPosY(fLastCallPosY) , m_fLastCallPosZ(fLastCallPosZ)` → [`CSaveChaPos`](../../symbols/68.md#sym-68d39cec9f6cb87b2dd47c407bf6c19162525537)
- [L519–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L519-L550) `int CSaveChaPos::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L552–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L552-L560) `CInsertUserAttend::CInsertUserAttend( DWORD dwUserID , int nComboAttend , int nAttendReward )` → [`CInsertUserAttend`](../../symbols/75.md#sym-7547a0a8666edb0437edcc52aaabbb2c986e69f2)
- [L562–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L562-L565) `int CInsertUserAttend::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L567–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L567-L577) `CInsertAttendItem::CInsertAttendItem( const CString& strPurKey, const CString& strUserID, int nItemMID, int nItemSID )` → [`CInsertAttendItem`](../../symbols/4d.md#sym-4d1c6e84623a8ca0c2cab1da580b19b396b4f591)
- [L579–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L579-L582) `int CInsertAttendItem::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L584–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L584-L589) `CThaiCafeClassCheck::CThaiCafeClassCheck( const DWORD dwClientID, const DWORD dwCClassType, const TCHAR *pszIP )` → [`CThaiCafeClassCheck`](../../symbols/ee.md#sym-ee9b3c71eff10cbc3d1dfc71a4a100b8f8e728d1)
- [L591–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L591-L603) `int CThaiCafeClassCheck::Execute( CServer* pserver )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L605–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L605-L610) `CMyCafeClassCheck::CMyCafeClassCheck( const DWORD dwClientID, const DWORD dwCClassType, const TCHAR *pszIP )` → [`CMyCafeClassCheck`](../../symbols/c3.md#sym-c3f4bf23fa6e6f65df9256615e4852c627936f70)
- [L612–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L612-L624) `int CMyCafeClassCheck::Execute( CServer* pserver )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L626–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L626-L630) `CUpdateUserMoneyAdd::CUpdateUserMoneyAdd( const DWORD dwUserID, const LONGLONG lnUserMoney )` → [`CUpdateUserMoneyAdd`](../../symbols/0b.md#sym-0b041c2bd3b68f457f285b35c3cea9593280e65f)
- [L632–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L632-L635) `int CUpdateUserMoneyAdd::Execute( CServer* pserver )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L637–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L637-L641) `CUpdateUserLastInfoAdd::CUpdateUserLastInfoAdd( const DWORD dwUserID, const LONGLONG lnUserMoney )` → [`CUpdateUserLastInfoAdd`](../../symbols/03.md#sym-0399ee1a88d79a5ea33cfdd2195903c15ec90e9d)
- [L643–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L643-L646) `int CUpdateUserLastInfoAdd::Execute( CServer* pserver )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)

### CDbActSaveChar::CDbActSaveChar — [L14–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L14-L18)

`CDbActSaveChar::CDbActSaveChar () : m_dwClient(UINT_MAX) , m_dwGaea(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDbActSaveChar::~CDbActSaveChar — [L20–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L20-L22)

`CDbActSaveChar::~CDbActSaveChar()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDbActSaveChar::SetInfo — [L24–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L24-L33)

`bool CDbActSaveChar::SetInfo ( DWORD dwClient, DWORD dwGaea, SCHARDATA2 *pCHARDATA )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L26) **if_statement** `if ( !pCHARDATA )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L26) **return_statement** `return false;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L26) **unary_expression** `!pCHARDATA`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L28) **assignment_expression** `m_dwClient = dwClient`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L29) **assignment_expression** `m_dwGaea = dwGaea`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L30) **call_expression** `m_sCHARDATA.Assign ( *pCHARDATA )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L32) **return_statement** `return true;`

### CDbActSaveChar::Execute — [L35–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L35-L45)

`int CDbActSaveChar::Execute ( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L37) **binary_expression** `pServer==NULL`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L37) **if_statement** `if ( pServer==NULL )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L37) **return_statement** `return NET_ERROR;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L38) **binary_expression** `m_dwClient==UINT_MAX`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L38) **if_statement** `if ( m_dwClient==UINT_MAX )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L38) **return_statement** `return NET_ERROR;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L40) **call_expression** `m_pDbManager->SaveCharacter(&m_sCHARDATA)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L42) **call_expression** `GLGaeaServer::GetInstance()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L42) **call_expression** `GLGaeaServer::GetInstance().ResetSaveDBUserID ( m_sCHARDATA.GetUserID() )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L42) **call_expression** `m_sCHARDATA.GetUserID()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L44) **return_statement** `return NET_OK;`

### CDbActToAgentMsg::CDbActToAgentMsg — [L47–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L47-L55)

`CDbActToAgentMsg::CDbActToAgentMsg () : m_dwClientID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L50) **call_expression** `memset(m_aryMsg, 0, NET_DATA_BUFSIZE)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L51) **cast_expression** `(NET_MSG_GENERIC *) m_aryMsg`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L51) **init_declarator** `*nmg = (NET_MSG_GENERIC *) m_aryMsg`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L53) **assignment_expression** `nmg->dwSize = sizeof(NET_MSG_GENERIC)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L53) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L54) **assignment_expression** `nmg->nType = NET_MSG_BASE_ZERO`

### CDbActToAgentMsg::~CDbActToAgentMsg — [L57–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L57-L59)

`CDbActToAgentMsg::~CDbActToAgentMsg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDbActToAgentMsg::SetMsg — [L61–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L61-L80)

`bool CDbActToAgentMsg::SetMsg ( DWORD dwClient, NET_MSG_GENERIC *nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L63) **binary_expression** `nmg == NULL`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L63) **if_statement** `if (nmg == NULL)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L65) **return_statement** `return false;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L69) **binary_expression** `nmg->dwSize < NET_DATA_BUFSIZE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L69) **if_statement** `if (nmg->dwSize < NET_DATA_BUFSIZE)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L71) **assignment_expression** `m_dwClientID = dwClient`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L72) **binary_expression** `sizeof(BYTE) * nmg->dwSize`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L72) **call_expression** `memcpy ( m_aryMsg, nmg, sizeof(BYTE) * nmg->dwSize )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L72) **sizeof_expression** `sizeof(BYTE)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L73) **return_statement** `return true;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L77) **return_statement** `return false;`

### CDbActToAgentMsg::Execute — [L82–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L82-L94)

`int CDbActToAgentMsg::Execute ( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L84) **binary_expression** `pServer == NULL`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L84) **if_statement** `if (pServer == NULL)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L86) **return_statement** `return NET_ERROR;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L90) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L90) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L91) **call_expression** `pTemp->SendAgent ( m_dwClientID, m_aryMsg )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L92) **return_statement** `return NET_OK;`

### CDelChaFriend::CDelChaFriend — [L96–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L96-L100)

`CDelChaFriend::CDelChaFriend(int nChaP, int nChaS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L98) **assignment_expression** `m_nChaP = nChaP`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L99) **assignment_expression** `m_nChaS = nChaS`

### CDelChaFriend::Execute — [L102–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L102-L106)

`int CDelChaFriend::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L104) **call_expression** `m_pDbManager->DelChaFriend(m_nChaP, m_nChaS)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L105) **return_statement** `return NET_OK;`

### CAddChaFriend::CAddChaFriend — [L108–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L108-L112)

`CAddChaFriend::CAddChaFriend(int nChaP, int nChaS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L110) **assignment_expression** `m_nChaP = nChaP`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L111) **assignment_expression** `m_nChaS = nChaS`

### CAddChaFriend::Execute — [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L114-L118)

`int CAddChaFriend::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L116) **call_expression** `m_pDbManager->AddChaFriend(m_nChaP, m_nChaS)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L117) **return_statement** `return NET_OK;`

### CSetChaFriend::CSetChaFriend — [L120–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L120-L125)

`CSetChaFriend::CSetChaFriend(int nChaP, int nChaS, int nFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L122) **assignment_expression** `m_nChaP = nChaP`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L123) **assignment_expression** `m_nChaS = nChaS`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L124) **assignment_expression** `m_nFlag = nFlag`

### CSetChaFriend::Execute — [L127–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L127-L131)

`int CSetChaFriend::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L129) **call_expression** `m_pDbManager->SetChaFriend(m_nChaP, m_nChaS, m_nFlag)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L130) **return_statement** `return NET_OK;`

### CItemChaCreateNumIncrease::CItemChaCreateNumIncrease — [L136–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L136-L139)

`CItemChaCreateNumIncrease::CItemChaCreateNumIncrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L138) **assignment_expression** `m_nUserNum = nUserNum`

### CItemChaCreateNumIncrease::Execute — [L141–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L141-L144)

`int CItemChaCreateNumIncrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L143) **call_expression** `m_pDbManager->UserChaNumIncrease(m_nUserNum)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L143) **return_statement** `return m_pDbManager->UserChaNumIncrease(m_nUserNum);`

### CSetChaStorageDate::CSetChaStorageDate — [L157–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L157-L162)

`CSetChaStorageDate::CSetChaStorageDate(int nUserNum, int nStorageNum, __time64_t tTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L159) **assignment_expression** `m_nUserNum = nUserNum`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L160) **assignment_expression** `m_nStorageNum = nStorageNum`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L161) **assignment_expression** `m_tTime = tTime`

### CSetChaStorageDate::Execute — [L164–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L164-L167)

`int CSetChaStorageDate::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L166) **call_expression** `m_pDbManager->SetChaStorageDate(m_nUserNum, m_nStorageNum, m_tTime)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L166) **return_statement** `return m_pDbManager->SetChaStorageDate(m_nUserNum, m_nStorageNum, m_tTime);`

### CSetChaInvenNum::CSetChaInvenNum — [L179–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L179-L183)

`CSetChaInvenNum::CSetChaInvenNum(int nChaNum, WORD wInvenLine)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L181) **assignment_expression** `m_nChaNum = nChaNum`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L182) **assignment_expression** `m_wInvenLine = wInvenLine`

### CSetChaInvenNum::Execute — [L185–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L185-L188)

`int CSetChaInvenNum::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L187) **call_expression** `m_pDbManager->SetChaInvenNum(m_nChaNum, m_wInvenLine)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L187) **return_statement** `return m_pDbManager->SetChaInvenNum(m_nChaNum, m_wInvenLine);`

### CSetPremiumTime::CSetPremiumTime — [L192–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L192-L196)

`CSetPremiumTime::CSetPremiumTime(int nUserNum, __time64_t tPremiumTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L194) **assignment_expression** `m_nUserNum = nUserNum`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L195) **assignment_expression** `m_tPremiumTime = tPremiumTime`

### CSetPremiumTime::Execute — [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L198-L201)

`int CSetPremiumTime::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L200) **call_expression** `m_pDbManager->SetPremiumTime(m_nUserNum, m_tPremiumTime)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L200) **return_statement** `return m_pDbManager->SetPremiumTime(m_nUserNum, m_tPremiumTime);`

### CGetChatBlockTime::CGetChatBlockTime — [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L206-L209)

`CGetChatBlockTime::CGetChatBlockTime(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L208) **assignment_expression** `m_nUserNum = nUserNum`

### CGetChatBlockTime::Execute — [L211–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L211-L217)

`int CGetChatBlockTime::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L214) **call_expression** `m_pDbManager->GetChatBlockTime(m_nUserNum)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L216) **return_statement** `return 0;`

### CSetChatBlockTime::CSetChatBlockTime — [L223–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L223-L227)

`CSetChatBlockTime::CSetChatBlockTime(int nUserNum, __time64_t tBlockTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L225) **assignment_expression** `m_nUserNum = nUserNum`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L226) **assignment_expression** `m_tBlockTime = tBlockTime`

### CSetChatBlockTime::Execute — [L229–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L229-L232)

`int CSetChatBlockTime::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L231) **call_expression** `m_pDbManager->SetChatBlockTime(m_nUserNum, m_tBlockTime)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L231) **return_statement** `return m_pDbManager->SetChatBlockTime(m_nUserNum, m_tBlockTime);`

### CSetLastCallPos::CSetLastCallPos — [L236–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L236-L241)

`CSetLastCallPos::CSetLastCallPos(int nChaNum, DWORD dwMapID, D3DXVECTOR3 vPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L238) **assignment_expression** `m_nChaNum = nChaNum`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L239) **assignment_expression** `m_dwMapID = dwMapID`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L240) **assignment_expression** `m_vPos = vPos`

### CSetLastCallPos::Execute — [L243–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L243-L246)

`int CSetLastCallPos::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L245) **call_expression** `m_pDbManager->SetLastCallPos(m_nChaNum, m_dwMapID, m_vPos)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L245) **return_statement** `return m_pDbManager->SetLastCallPos(m_nChaNum, m_dwMapID, m_vPos);`

### CSetChaExp::CSetChaExp — [L256–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L256-L262)

`CSetChaExp::CSetChaExp(int nChaNum, LONGLONG llExp) : m_nChaNum(0), m_llExp(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L260) **assignment_expression** `m_nChaNum = nChaNum`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L261) **assignment_expression** `m_llExp = llExp`

### CSetChaExp::Execute — [L264–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L264-L267)

`int CSetChaExp::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L266) **call_expression** `m_pDbManager->SetChaExp(m_nChaNum, m_llExp)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L266) **return_statement** `return m_pDbManager->SetChaExp(m_nChaNum, m_llExp);`

### CGetChaExp::CGetChaExp — [L278–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L278-L282)

`CGetChaExp::CGetChaExp(int nChaNum) : m_nChaNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L281) **assignment_expression** `m_nChaNum = nChaNum`

### CGetChaExp::Execute — [L284–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L284-L299)

`int CGetChaExp::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L287) **assignment_expression** `llChaExp = m_pDbManager->GetChaExp(m_nChaNum)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L287) **call_expression** `m_pDbManager->GetChaExp(m_nChaNum)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L288) **binary_expression** `llChaExp < 0`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L288) **if_statement** `if (llChaExp < 0)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L291) **return_statement** `return DB_ERROR;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L297) **return_statement** `return DB_OK;`

### CSetClubRegion::CSetClubRegion — [L306–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L306-L311)

`CSetClubRegion::CSetClubRegion(DWORD dwRegionID, DWORD dwClub, float fTax)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L308) **assignment_expression** `m_dwRegionID = dwRegionID`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L309) **assignment_expression** `m_dwClub = dwClub`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L310) **assignment_expression** `m_fTax = fTax`

### CSetClubRegion::Execute — [L313–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L313-L316)

`int CSetClubRegion::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L315) **call_expression** `m_pDbManager->SetClubRegion(m_dwRegionID, m_dwClub, m_fTax)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L315) **return_statement** `return m_pDbManager->SetClubRegion(m_dwRegionID, m_dwClub, m_fTax);`

### CDelClubRegion::CDelClubRegion — [L324–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L324-L328)

`CDelClubRegion::CDelClubRegion(DWORD dwRegionID, DWORD dwClub)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L326) **assignment_expression** `m_dwRegionID = dwRegionID`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L327) **assignment_expression** `m_dwClub = dwClub`

### CDelClubRegion::Execute — [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L330-L333)

`int CDelClubRegion::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L332) **call_expression** `m_pDbManager->DelClubRegion(m_dwRegionID, m_dwClub)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L332) **return_statement** `return m_pDbManager->DelClubRegion(m_dwRegionID, m_dwClub);`

### CRenameCharacter::CRenameCharacter — [L340–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L340-L356)

`CRenameCharacter::CRenameCharacter( DWORD dwClientID, DWORD dwChaNum, const char* szCharName, WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L347) **binary_expression** `sizeof(char) * CHR_ID_LENGTH`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L347) **call_expression** `memset(m_szCharName, 0, sizeof(char) * CHR_ID_LENGTH)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L347) **sizeof_expression** `sizeof(char)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L348) **assignment_expression** `m_dwClient = dwClientID`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L349) **assignment_expression** `m_dwChaNum = dwChaNum`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L350) **assignment_expression** `m_wPosX = wPosX`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L351) **assignment_expression** `m_wPosY = wPosY`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L352) **binary_expression** `szCharName != NULL`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L352) **if_statement** `if (szCharName != NULL)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L354) **call_expression** `StringCchCopy(m_szCharName, CHR_ID_LENGTH, szCharName)`

### CRenameCharacter::Execute — [L358–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L358-L393)

`int CRenameCharacter::Execute (CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L360) **binary_expression** `pServer == NULL`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L360) **if_statement** `if (pServer == NULL)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L362) **return_statement** `return DB_ERROR;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L366) **call_expression** `m_pDbManager->RenameCharacter(m_dwChaNum, m_szCharName)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L366) **init_declarator** `nRESULT = m_pDbManager->RenameCharacter(m_dwChaNum, m_szCharName)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L370) **binary_expression** `nRESULT == DB_OK`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L370) **if_statement** `if ( nRESULT == DB_OK ) // 이름변경 성공`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L372) **assignment_expression** `NetMsgDB2Fld.emFB = EMINVEN_RENAME_FROM_DB_OK`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L373) **assignment_expression** `NetMsgDB2Fld.wPosX = m_wPosX`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L374) **assignment_expression** `NetMsgDB2Fld.wPosY = m_wPosY`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L376) **call_expression** `StringCchCopy ( NetMsgDB2Fld.szName, CHAR_SZNAME, m_szCharName )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L378) **binary_expression** `nRESULT == -2`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L378) **if_statement** `if( nRESULT == -2 )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L380) **assignment_expression** `NetMsgDB2Fld.emFB = EMINVEN_RENAME_FROM_DB_BAD`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L381) **call_expression** `StringCchCopy ( NetMsgDB2Fld.szName, CHAR_SZNAME, m_szCharName )`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L385) **assignment_expression** `NetMsgDB2Fld.emFB = EMINVEN_RENAME_FROM_DB_FAIL`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L386) **call_expression** `StringCchCopy ( NetMsgDB2Fld.szName, CHAR_SZNAME, m_szCharName )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L389) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L389) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L390) **call_expression** `pTemp->InsertMsg(m_dwClient, (char*) &NetMsgDB2Fld )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L390) **cast_expression** `(char*) &NetMsgDB2Fld`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L391) **return_statement** `return nRESULT;`

### CSetChaHairColor::CSetChaHairColor — [L399–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L399-L405)

`CSetChaHairColor::CSetChaHairColor( DWORD dwChaNum, int nHairColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L403) **assignment_expression** `m_dwChaNum = dwChaNum`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L404) **assignment_expression** `m_nHairColor = nHairColor`

### CSetChaHairColor::Execute — [L407–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L407-L410)

`int CSetChaHairColor::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L409) **call_expression** `m_pDbManager->SetChaHairColor(m_dwChaNum, m_nHairColor)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L409) **return_statement** `return m_pDbManager->SetChaHairColor(m_dwChaNum, m_nHairColor);`

### CSetChaHairStyle::CSetChaHairStyle — [L415–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L415-L421)

`CSetChaHairStyle::CSetChaHairStyle( DWORD dwChaNum, int nHairStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L419) **assignment_expression** `m_dwChaNum = dwChaNum`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L420) **assignment_expression** `m_nHairStyle = nHairStyle`

### CSetChaHairStyle::Execute — [L423–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L423-L426)

`int CSetChaHairStyle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L425) **call_expression** `m_pDbManager->SetChaHairStyle(m_dwChaNum, m_nHairStyle)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L425) **return_statement** `return m_pDbManager->SetChaHairStyle(m_dwChaNum, m_nHairStyle);`

### CSetChaFaceStyle::CSetChaFaceStyle — [L431–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L431-L437)

`CSetChaFaceStyle::CSetChaFaceStyle( DWORD dwChaNum, int nFaceStyle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L435) **assignment_expression** `m_dwChaNum = dwChaNum`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L436) **assignment_expression** `m_nFaceStyle = nFaceStyle`

### CSetChaFaceStyle::Execute — [L439–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L439-L442)

`int CSetChaFaceStyle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L441) **call_expression** `m_pDbManager->SetChaFaceStyle(m_dwChaNum, m_nFaceStyle)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L441) **return_statement** `return m_pDbManager->SetChaFaceStyle(m_dwChaNum, m_nFaceStyle);`

### CSetChaGenderChange::CSetChaGenderChange — [L446–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L446-L460)

`CSetChaGenderChange::CSetChaGenderChange( DWORD dwChaNum, int nClass, int nSex, int nFace, int nHair, int nHairColor ) : m_dwChaNum ( dwChaNum ) , m_nClass ( nClass ) , m_nSex ( nSex ) , m_nFace ( nFace ) , m_nHair ( nHair ) , m_nHairColor ( nHairColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSetChaGenderChange::Execute — [L462–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L462-L465)

`int CSetChaGenderChange::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L464) **call_expression** `m_pDbManager->SetChaGenderChange(m_dwChaNum, m_nClass,m_nSex, m_nFace,m_nHair,m_nHairColor )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L464) **return_statement** `return m_pDbManager->SetChaGenderChange(m_dwChaNum, m_nClass,m_nSex, m_nFace,m_nHair,m_nHairColor );`

### CSaveChaPos::CSaveChaPos — [L483–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L483-L517)

`CSaveChaPos::CSaveChaPos( DWORD dwClientID, DWORD dwChaNum, DWORD dwFieldServer, DWORD dwStartMapID, DWORD dwStartGate, FLOAT fStartPosX, FLOAT fStartPosY, FLOAT fStartPosZ, DWORD dwSaveMapID, FLOAT fSavePosX, FLOAT fSavePosY, FLOAT fSavePosZ, DWORD dwLastCallMapID, FLOAT fLastCallPosX, FLOAT fLastCallPosY, FLOAT fLastCallPosZ ) : m_dwChaNum(dwChaNum) , m_dwFieldServer(dwFieldServer) , m_dwStartMapID(dwStartMapID) , m_dwStartGate(dwStartGate) , m_fStartPosX(fStartPosX) , m_fStartPosY(fStartPosY) , m_fStartPosZ(fStartPosZ) , m_dwSaveMapID(dwSaveMapID) , m_fSavePosX(fSavePosX) , m_fSavePosY(fSavePosY) , m_fSavePosZ(fSavePosZ) , m_dwLastCallMapID(dwLastCallMapID) , m_fLastCallPosX(fLastCallPosX) , m_fLastCallPosY(fLastCallPosY) , m_fLastCallPosZ(fLastCallPosZ)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L516) **assignment_expression** `m_dwClient = dwClientID`

### CSaveChaPos::Execute — [L519–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L519-L550)

`int CSaveChaPos::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L522–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L522-L535) **call_expression** `m_pDbManager->SaveChaPos(m_dwChaNum, m_dwStartMapID, m_dwStartGate, m_fStartPosX, m_fStartPosY, m_fStartPosZ, m_dwSaveMapID, m_fSavePosX, m_fSavePosY, m_fSavePosZ, m_dwLastCallMapID, m_fLastCallPosX, m_fLastCallPosY, m_fLastCallPosZ)`
- [L522–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L522-L535) **init_declarator** `nResult = m_pDbManager->SaveChaPos(m_dwChaNum, m_dwStartMapID, m_dwStartGate, m_fStartPosX, m_fStartPosY, m_fStartPosZ, m_dwSaveMapID, m_fSavePosX, m_fSavePosY, m_fSavePosZ, m_dwLastCallMapID, m_fLastCallPosX, m_fLastCallPosY, m_fLastCallPosZ)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L539) **binary_expression** `nResult == DB_OK`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L539) **if_statement** `if ( nResult == DB_OK )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L541) **assignment_expression** `NetMsgDb2Agt.emFB = EMSAVECHARPOS_FB_OK`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L542) **assignment_expression** `NetMsgDb2Agt.dwCharID = m_dwChaNum`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L543) **assignment_expression** `NetMsgDb2Agt.dwFieldServer = m_dwFieldServer`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L546) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L546) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L547) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &NetMsgDb2Agt )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L547) **cast_expression** `(char*) &NetMsgDb2Agt`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L549) **return_statement** `return nResult;`

### CInsertUserAttend::CInsertUserAttend — [L552–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L552-L560)

`CInsertUserAttend::CInsertUserAttend( DWORD dwUserID , int nComboAttend , int nAttendReward )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L557) **assignment_expression** `m_dwUserID = dwUserID`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L558) **assignment_expression** `m_nComboAttend = nComboAttend`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L559) **assignment_expression** `m_nAttendReward = nAttendReward`

### CInsertUserAttend::Execute — [L562–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L562-L565)

`int CInsertUserAttend::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L564) **call_expression** `m_pDbManager->InsertUserAttend ( m_dwUserID, m_nComboAttend, m_nAttendReward )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L564) **return_statement** `return m_pDbManager->InsertUserAttend ( m_dwUserID, m_nComboAttend, m_nAttendReward );`

### CInsertAttendItem::CInsertAttendItem — [L567–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L567-L577)

`CInsertAttendItem::CInsertAttendItem( const CString& strPurKey, const CString& strUserID, int nItemMID, int nItemSID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L573) **assignment_expression** `m_strPurKey = strPurKey`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L574) **assignment_expression** `m_strUserID = strUserID`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L575) **assignment_expression** `m_nItemMID = nItemMID`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L576) **assignment_expression** `m_nItemSID = nItemSID`

### CInsertAttendItem::Execute — [L579–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L579-L582)

`int CInsertAttendItem::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L581) **call_expression** `m_pDbManager->InsertAttendItem ( m_strPurKey, m_strUserID, m_nItemMID, m_nItemSID )`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L581) **return_statement** `return m_pDbManager->InsertAttendItem ( m_strPurKey, m_strUserID, m_nItemMID, m_nItemSID );`

### CThaiCafeClassCheck::CThaiCafeClassCheck — [L584–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L584-L589)

`CThaiCafeClassCheck::CThaiCafeClassCheck( const DWORD dwClientID, const DWORD dwCClassType, const TCHAR *pszIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L586) **assignment_expression** `m_dwClient = dwClientID`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L587) **assignment_expression** `m_dwCClassType = dwCClassType`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L588) **binary_expression** `MAX_IP_LENGTH+1`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L588) **call_expression** `StringCchCopy(m_szIp, MAX_IP_LENGTH+1, pszIP)`

### CThaiCafeClassCheck::Execute — [L591–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L591-L603)

`int CThaiCafeClassCheck::Execute( CServer* pserver )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L593) **call_expression** `m_pDbManager->ThaiUserClassCheck( m_szIp )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L593) **init_declarator** `nResult = m_pDbManager->ThaiUserClassCheck( m_szIp )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L594) **binary_expression** `nResult != m_dwCClassType`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L594) **if_statement** `if( nResult != m_dwCClassType )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L597) **assignment_expression** `NetMsg.dwCyberCafeClass = nResult`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L599) **call_expression** `reinterpret_cast<CAgentServer*> (pserver)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L599) **init_declarator** `* pTemp1 = reinterpret_cast<CAgentServer*> (pserver)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L600) **call_expression** `pTemp1->InsertMsg ( m_dwClient, (char*) &NetMsg )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L600) **cast_expression** `(char*) &NetMsg`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L602) **return_statement** `return nResult;`

### CMyCafeClassCheck::CMyCafeClassCheck — [L605–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L605-L610)

`CMyCafeClassCheck::CMyCafeClassCheck( const DWORD dwClientID, const DWORD dwCClassType, const TCHAR *pszIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L607) **assignment_expression** `m_dwClient = dwClientID`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L608) **assignment_expression** `m_dwCClassType = dwCClassType`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L609) **binary_expression** `MAX_IP_LENGTH+1`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L609) **call_expression** `StringCchCopy(m_szIp, MAX_IP_LENGTH+1, pszIP)`

### CMyCafeClassCheck::Execute — [L612–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L612-L624)

`int CMyCafeClassCheck::Execute( CServer* pserver )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L614) **call_expression** `m_pDbManager->MyUserClassCheck( m_szIp )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L614) **init_declarator** `nResult = m_pDbManager->MyUserClassCheck( m_szIp )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L615) **binary_expression** `nResult != m_dwCClassType`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L615) **if_statement** `if( nResult != m_dwCClassType )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L618) **assignment_expression** `NetMsg.dwCyberCafeClass = nResult`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L620) **call_expression** `reinterpret_cast<CAgentServer*> (pserver)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L620) **init_declarator** `* pTemp1 = reinterpret_cast<CAgentServer*> (pserver)`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L621) **call_expression** `pTemp1->InsertMsg ( m_dwClient, (char*) &NetMsg )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L621) **cast_expression** `(char*) &NetMsg`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L623) **return_statement** `return nResult;`

### CUpdateUserMoneyAdd::CUpdateUserMoneyAdd — [L626–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L626-L630)

`CUpdateUserMoneyAdd::CUpdateUserMoneyAdd( const DWORD dwUserID, const LONGLONG lnUserMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L628) **assignment_expression** `m_dwUserID = dwUserID`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L629) **assignment_expression** `m_lnUserMoney = lnUserMoney`

### CUpdateUserMoneyAdd::Execute — [L632–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L632-L635)

`int CUpdateUserMoneyAdd::Execute( CServer* pserver )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L634) **call_expression** `m_pDbManager->UpdateUserMoneyAdd ( m_dwUserID, m_lnUserMoney )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L634) **return_statement** `return m_pDbManager->UpdateUserMoneyAdd ( m_dwUserID, m_lnUserMoney );`

### CUpdateUserLastInfoAdd::CUpdateUserLastInfoAdd — [L637–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L637-L641)

`CUpdateUserLastInfoAdd::CUpdateUserLastInfoAdd( const DWORD dwUserID, const LONGLONG lnUserMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L639) **assignment_expression** `m_dwUserID = dwUserID`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L640) **assignment_expression** `m_lnUserMoney = lnUserMoney`

### CUpdateUserLastInfoAdd::Execute — [L643–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L643-L646)

`int CUpdateUserLastInfoAdd::Execute( CServer* pserver )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L645) **call_expression** `m_pDbManager->UpdateUserLastInfoAdd ( m_dwUserID, m_lnUserMoney )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L645) **return_statement** `return m_pDbManager->UpdateUserLastInfoAdd ( m_dwUserID, m_lnUserMoney );`

## Call-name cross-reference candidates
- [`AddChaFriend`](../../symbols/5e.md#sym-5e8da7aa827f84531ba77316e0f7afc657513e36): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L116)
- [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L30)
- [`DelChaFriend`](../../symbols/4d.md#sym-4d0fee72eebdcdcb6b70d1449e896d1204b4678c): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L104)
- [`DelClubRegion`](../../symbols/42.md#sym-42985d902569ea529b054bfd6840d0c29be7c684): [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L332)
- [`GetChaExp`](../../symbols/a2.md#sym-a2f5bbd9e4c6b90768fd8e673104cea8e7745dd6): [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L287)
- [`GetChatBlockTime`](../../symbols/74.md#sym-741540174227cca9c1ee7b2f1f2b4ff1c79e366f): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L214)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L42)
- [`GetUserID`](../../symbols/2f.md#sym-2fbc44262dcb31ee38ec147b4132b8977fb71c7b): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L42)
- [`InsertAttendItem`](../../symbols/fb.md#sym-fbbb571becbcfa153ac77758e5def676f7b82c9a): [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L581)
- [`InsertMsg`](../../symbols/c8.md#sym-c818362871dd8f6f21a94cbfce52bbb9f9abafa8): [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L390), [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L547), [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L600), [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L621)
- [`InsertUserAttend`](../../symbols/7c.md#sym-7c5012e70a91e64c544d7a5c2c1c847735bafd87): [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L564)
- [`MyUserClassCheck`](../../symbols/c0.md#sym-c00c17ad9dab91883c322e978d4fe2f5c2dd2a39): [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L614)
- [`RenameCharacter`](../../symbols/14.md#sym-14ac9dd4f392ab6131a32e68ad67ba49cff05357): [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L366)
- [`ResetSaveDBUserID`](../../symbols/50.md#sym-505457fc2d372b1595be49f3f81d656b0b7a44d6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L42)
- [`SaveChaPos`](../../symbols/ac.md#sym-aca56ca6e7a922f1e7aed555e66cacac21cacb03): [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L522)
- [`SaveCharacter`](../../symbols/55.md#sym-555cd161a0612abb2312a5c967536a9a39c51b3c): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L40)
- [`SendAgent`](../../symbols/f8.md#sym-f8f3121b1430835ffb3b601513f857c8623521c3): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L91)
- [`SetChaExp`](../../symbols/f0.md#sym-f0179edb4236940847654458ce0593dc79723ddf): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L266)
- [`SetChaFaceStyle`](../../symbols/83.md#sym-837112dbeb6c16fad687fe1a575be6f816cedb10): [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L441)
- [`SetChaFriend`](../../symbols/af.md#sym-af09f90c426e6afc468db924e0ef509864741b8b): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L129)
- [`SetChaGenderChange`](../../symbols/45.md#sym-45f117d5700fd670506ea1fde44abde95922371e): [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L464)
- [`SetChaHairColor`](../../symbols/0a.md#sym-0aa58e598d1a4c5180565c1f791095905e9fc645): [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L409)
- [`SetChaHairStyle`](../../symbols/34.md#sym-345702bb44cb5cff22834e5db04f8644c5213e94): [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L425)
- [`SetChaInvenNum`](../../symbols/23.md#sym-237044bc74a67c8021d8ec6076559feebb89e243): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L187)
- [`SetChaStorageDate`](../../symbols/36.md#sym-3601019e95897c8652e6665b87ab39541659fb28): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L166)
- [`SetChatBlockTime`](../../symbols/17.md#sym-17dd85ec66b73aca1cf39edb2f0468438aec19b0): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L231)
- [`SetClubRegion`](../../symbols/4c.md#sym-4c0ad941c135f8c91ff7dfe5dc242302cf89b91e): [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L315)
- [`SetLastCallPos`](../../symbols/a3.md#sym-a34201950426321ab58091ffab75a7c0ce2a1c51): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L245)
- [`SetPremiumTime`](../../symbols/c4.md#sym-c4f8b0bb32e3b1540f20722ed920e70f60815431): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L200)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L354), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L376), [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L381), [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L386), [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L588), [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L609)
- [`ThaiUserClassCheck`](../../symbols/d0.md#sym-d08d7295c17a7a8dc913bdc3e6965e09c2b40b4c): [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L593)
- [`UpdateUserLastInfoAdd`](../../symbols/90.md#sym-900c28237eb36dac7b92829d5d307ad862d9f938): [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L645)
- [`UpdateUserMoneyAdd`](../../symbols/82.md#sym-82dbd6a76bbe3b4742ad7e1589a91a9a027c6f13): [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L634)
- [`UserChaNumIncrease`](../../symbols/c6.md#sym-c60a5d0e27e53da01e2b09672284318d87d23b62): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L143)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L72)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L50), [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L347)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L90), [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L389), [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L546), [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L599), [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L620)

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L24) `bool CDbActSaveChar::SetInfo ( DWORD dwClient, DWORD dwGaea, SCHARDATA2 *pCHARDATA )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L35) `int CDbActSaveChar::Execute ( CServer* pServer )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L61) `bool CDbActToAgentMsg::SetMsg ( DWORD dwClient, NET_MSG_GENERIC *nmg )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L67) `else`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L75) `else`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L82) `int CDbActToAgentMsg::Execute ( CServer* pServer )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L88) `else`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L102) `int CDelChaFriend::Execute(CServer* pServer)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L114) `int CAddChaFriend::Execute(CServer* pServer)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L127) `int CSetChaFriend::Execute(CServer* pServer)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L141) `int CItemChaCreateNumIncrease::Execute(CServer* pServer)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L164) `int CSetChaStorageDate::Execute(CServer* pServer)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L185) `int CSetChaInvenNum::Execute(CServer* pServer)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L198) `int CSetPremiumTime::Execute(CServer* pServer)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L211) `int CGetChatBlockTime::Execute(CServer* pServer)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L229) `int CSetChatBlockTime::Execute(CServer* pServer)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L243) `int CSetLastCallPos::Execute(CServer* pServer)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L264) `int CSetChaExp::Execute(CServer* pServer)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L284) `int CGetChaExp::Execute(CServer* pServer)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L293) `else`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L313) `int CSetClubRegion::Execute(CServer* pServer)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L330) `int CDelClubRegion::Execute(CServer* pServer)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L343) `const char* szCharName,`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L358) `int CRenameCharacter::Execute (CServer* pServer)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L364) `else`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L383) `else`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L407) `int CSetChaHairColor::Execute(CServer* pServer)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L423) `int CSetChaHairStyle::Execute(CServer* pServer)`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L439) `int CSetChaFaceStyle::Execute(CServer* pServer)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L462) `int CSetChaGenderChange::Execute(CServer* pServer)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L519) `int CSaveChaPos::Execute(CServer* pServer)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L562) `int CInsertUserAttend::Execute( CServer* pServer )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L579) `int CInsertAttendItem::Execute( CServer* pServer )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L584) `CThaiCafeClassCheck::CThaiCafeClassCheck( const DWORD dwClientID, const DWORD dwCClassType, const TCHAR *pszIP )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L591) `int CThaiCafeClassCheck::Execute( CServer* pserver )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L605) `CMyCafeClassCheck::CMyCafeClassCheck( const DWORD dwClientID, const DWORD dwCClassType, const TCHAR *pszIP )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L612) `int CMyCafeClassCheck::Execute( CServer* pserver )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L632) `int CUpdateUserMoneyAdd::Execute( CServer* pserver )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.cpp#L643) `int CUpdateUserLastInfoAdd::Execute( CServer* pserver )`
