# RanSource/Lib_Client/G-Logic/GLCharAG.cpp — part 1

[Back to file index](GLCharAG.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L2) `./GLCharAG.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharAG.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L3) `./DbActionLogic.h` — basename-candidate: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L5) `./GLAgentServer.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAgentServer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L6) `./GLItemLMT.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLITEMLMT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h)


## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L10) `#endif`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L252) `#if defined(TH_PARAM)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L264) `#elif defined(MYE_PARAM ) \|\| defined(MY_PARAM)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L276) `#endif`


## Function list
- [L12–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L12-L56) `GLCharAG::GLCharAG(void) : m_dwClientID(0), m_nChannel(0), m_dwGaeaID(0), m_dwPartyID(PARTY_NULL), m_dwCurFieldSvr(FIELDSERVER_MAX), m_pPCNode(NULL), m_dwActState(NULL), m_sNextMapID(MAXLANDMID,MAXLANDSID), m_dwNextGateID(0), m_vNextPos(FLT_MAX,FLT_MAX,FLT_MAX), m_dwNextFieldSvr(FIELDSERVER_MAX), m_bFIELDCK_OK(false), m_dwFIELDCK_NUM(0), m_dwFIELDCK_BEING(0), m_bViewWhisperMSG(FALSE), m_fFRIEND_TIMER(0.0f), m_bFriendWindowOpen(false), m_bClubWindowOpen(false), m_bReciveEventTime(false), m_bTracingUser(false), m_dwComboAttend( 0 ), m_fCyberClassCheck(0.0f), m_tLoginTime(0), //fastrevive fix m_bDeathTimer( FALSE ), m_fDeathTimer( 0.0f )` → [`GLCharAG`](../../../symbols/f9.md#sym-f9494a4238e89b6cd6ed02af722bce7c77c1a2f3)
- [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L58-L63) `GLCharAG::~GLCharAG(void)` → [`~GLCharAG`](../../../symbols/e5.md#sym-e53f51d31fee50c144b57510aa10cc8770dd3aa5)
- [L65–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L65-L70) `HRESULT GLCharAG::CreateChar ( GLCHARAG_DATA *pchar_data )` → [`CreateChar`](../../../symbols/af.md#sym-af1b58935a854b9594586f9097cf49677fce5964)
- [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L74-L77) `bool GLCharAG::IsDoneFieldCheck ()` → [`IsDoneFieldCheck`](../../../symbols/c2.md#sym-c232f0f9b9d8daa1fafb5b78397d498fda1bc6e3)
- [L82–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L82-L101) `bool GLCharAG::IsFieldCheckComplete ( bool *pFieldSvr )` → [`IsFieldCheckComplete`](../../../symbols/3f.md#sym-3f844d28141354b851e5dcd1532e0a7d1fa3f7b8)
- [L103–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L103-L130) `void GLCharAG::SetCurrentField ( DWORD dwSvr, SNATIVEID &sNID )` → [`SetCurrentField`](../../../symbols/9c.md#sym-9cb3fd018b423782b40b970f6ab9029f84990afc)
- [L132–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L132-L139) `void GLCharAG::SetNextFieldSvr ( SNATIVEID sMID, DWORD dwGateID, D3DXVECTOR3 vPos, DWORD dwFieldSvr )` → [`SetNextFieldSvr`](../../../symbols/30.md#sym-300a6623525ac28d68ed4e328eca3cff6a467454)
- [L141–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L141-L147) `void GLCharAG::ResetNextFieldSvr ()` → [`ResetNextFieldSvr`](../../../symbols/1a.md#sym-1a547877464fda3e048e7fc0498a080e50a33159)
- [L150–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L150-L161) `const SCONFT_LOG* GLCharAG::GETCONFRONT_LOG ( DWORD dwCHARID )` → [`GETCONFRONT_LOG`](../../../symbols/22.md#sym-226965e91e847bb02548386e800a3c6be627ca4e)
- [L163–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L163-L184) `void GLCharAG::SaveLogConfront ()` → [`SaveLogConfront`](../../../symbols/59.md#sym-596d5a6681dd0df03402ed14392a5e2e4fbc1cee)
- [L186–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L186-L199) `void GLCharAG::ResetConfront ( EMCONFRONT_END emEND )` → [`ResetConfront`](../../../symbols/c7.md#sym-c70a5799fec9277e241fde486a20298ee0624bac)
- [L201–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L201-L208) `void GLCharAG::ResetConfrontOk ()` → [`ResetConfrontOk`](../../../symbols/56.md#sym-56b5404a3d2a0aeaa6f88d90e381e9475287d250)
- [L210–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L210-L232) `void GLCharAG::StartConfront ( EMCONFT_TYPE emType, DWORD dwTAR_ID, const SCONFT_OPTION &sOption )` → [`StartConfront`](../../../symbols/0c.md#sym-0c7a9a32b987dc11edba0888ecd4f8ad031e9a82)
- [L234–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L234-L248) `bool GLCharAG::IsCHATBLOCK ()` → [`IsCHATBLOCK`](../../../symbols/cd.md#sym-cd1607a7061e0eec994a4ccaeaf6ac94ceebcb53)
- [L250–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L250-L503) `HRESULT GLCharAG::FrameMove ( float fTime, float fElapsedTime )` → [`FrameMove`](../../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L505–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L505-L562) `void GLCharAG::AddFriend ( char *szFriend )` → [`AddFriend`](../../../symbols/1f.md#sym-1f7dee5c61c3e7aa89f56cdb9a0553e2c3f4f38d)
- [L564–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L564-L613) `bool GLCharAG::DelFriend ( char* szFriend )` → [`DelFriend`](../../../symbols/9e.md#sym-9ea533537f2b71db5734e9648964084b8c36cd0f)
- [L615–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L615-L761) `bool GLCharAG::BlockFriend ( char* szFriend, bool bBLOCK )` → [`BlockFriend`](../../../symbols/66.md#sym-6673b8cf80dce5daa4f9c6070d6fcb055d199df2)
- [L763–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L763-L787) `void GLCharAG::SetStateFriend ( char *szFriend, DWORD dwFlag )` → [`SetStateFriend`](../../../symbols/99.md#sym-99c4cbd0bdc7288f305d3c29d6932b1ab2ecb932)
- [L789–796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L789-L796) `int GLCharAG::GetStateFriend ( char *szFriend )` → [`GetStateFriend`](../../../symbols/8e.md#sym-8ec42b7774a0721bff923849d75f536dc6e27387)
- [L798–832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L798-L832) `HRESULT GLCharAG::MsgActState ( NET_MSG_GENERIC* nmg )` → [`MsgActState`](../../../symbols/ca.md#sym-cacf43ebb5c9a5d41893d9eb7abf30c527e7a89c)
- [L837–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L837-L869) `HRESULT GLCharAG::MsgReqFriendList ( NET_MSG_GENERIC* nmg )` → [`MsgReqFriendList`](../../../symbols/b0.md#sym-b02b7ac66e15c31ac5eec98f12cb3ca68a89eb8c)
- [L871–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L871-L891) `HRESULT GLCharAG::MsgReqFriendAdd ( NET_MSG_GENERIC* nmg )` → [`MsgReqFriendAdd`](../../../symbols/d1.md#sym-d17eb981c670a5d9895acb29aca1ca433262ece2)
- [L893–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L893-L935) `HRESULT GLCharAG::MsgReqFriendAddAns ( NET_MSG_GENERIC* nmg )` → [`MsgReqFriendAddAns`](../../../symbols/e1.md#sym-e1ae466fdfd91fe51ace2cec1bd59c2e4edcc141)
- [L937–953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L937-L953) `HRESULT GLCharAG::MsgReqFriendDel ( NET_MSG_GENERIC* nmg )` → [`MsgReqFriendDel`](../../../symbols/b7.md#sym-b7fd7ac1ec5710871fe50e4e959fc1507c8a7bcc)
- [L955–980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L955-L980) `HRESULT GLCharAG::MsgReqFriendBlock ( NET_MSG_GENERIC* nmg )` → [`MsgReqFriendBlock`](../../../symbols/a1.md#sym-a1c23a1bae87cbb84b31a6229637ccb2dce25b10)
- [L985–1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L985-L1100) `HRESULT GLCharAG::MsgRenameBrd ( NET_MSG_GENERIC* nmg )` → [`MsgRenameBrd`](../../../symbols/14.md#sym-14df6d37a6bf43d09024c3c7ec20ed7a0d8e88eb)
- [L1102–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1102-L1141) `HRESULT GLCharAG::MsgPhoneNumberBrd( NET_MSG_GENERIC* nmg )` → [`MsgPhoneNumberBrd`](../../../symbols/12.md#sym-12efda754d37f8c84833d9961b1da8516fefa97c)
- [L1143–1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1143-L1153) `HRESULT GLCharAG::MsgUpdateStartMap ( NET_MSG_GENERIC* nmg )` → [`MsgUpdateStartMap`](../../../symbols/bd.md#sym-bd44e61f256ef55221f9ac28ff3174f59e432cb7)
- [L1155–1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1155-L1161) `HRESULT GLCharAG::MsgChangeArm( NET_MSG_GENERIC* nmg )` → [`MsgChangeArm`](../../../symbols/0d.md#sym-0d229f41f3c0b5cf4332552d9d1144f1270539d7)
- [L1163–1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1163-L1177) `HRESULT GLCharAG::MsgFriendClubWindowOpen( NET_MSG_GENERIC* nmg )` → [`MsgFriendClubWindowOpen`](../../../symbols/de.md#sym-deb8170226e58be0a952989b5dfb3efa5c8294d7)
- [L1179–1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1179-L1189) `HRESULT GLCharAG::MsgReqQboxOption( NET_MSG_GENERIC* nmg )` → [`MsgReqQboxOption`](../../../symbols/5a.md#sym-5a91bb27beef86972fe325dd3894c9a3434a2b82)
- [L1191–1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1191-L1232) `HRESULT GLCharAG::MsgReqAttendList( NET_MSG_GENERIC* nmg )` → [`MsgReqAttendList`](../../../symbols/f9.md#sym-f90fb6351c26523f62ad150e97c336bb2f1cdb47)
- [L1235–1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1235-L1321) `HRESULT GLCharAG::MsgReqAttendance( NET_MSG_GENERIC *nmg )` → [`MsgReqAttendance`](../../../symbols/49.md#sym-49250381b48f910dc5c028e9bfb9aebb07725774)
- [L1323–1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1323-L1344) `void GLCharAG::CarcAttendCombo()` → [`CarcAttendCombo`](../../../symbols/f0.md#sym-f06670bce7cc43c8435e116468ca338a8c23b5ef)
- [L1346–1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1346-L1400) `HRESULT GLCharAG::MsgProcess ( NET_MSG_GENERIC* nmg )` → [`MsgProcess`](../../../symbols/68.md#sym-6844d119ecb933e271afac4f8aa7003cf541e4d8)


### GLCharAG::GLCharAG — [L12–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L12-L56)

`GLCharAG::GLCharAG(void) : m_dwClientID(0), m_nChannel(0), m_dwGaeaID(0), m_dwPartyID(PARTY_NULL), m_dwCurFieldSvr(FIELDSERVER_MAX), m_pPCNode(NULL), m_dwActState(NULL), m_sNextMapID(MAXLANDMID,MAXLANDSID), m_dwNextGateID(0), m_vNextPos(FLT_MAX,FLT_MAX,FLT_MAX), m_dwNextFieldSvr(FIELDSERVER_MAX), m_bFIELDCK_OK(false), m_dwFIELDCK_NUM(0), m_dwFIELDCK_BEING(0), m_bViewWhisperMSG(FALSE), m_fFRIEND_TIMER(0.0f), m_bFriendWindowOpen(false), m_bClubWindowOpen(false), m_bReciveEventTime(false), m_bTracingUser(false), m_dwComboAttend( 0 ), m_fCyberClassCheck(0.0f), m_tLoginTime(0), //fastrevive fix m_bDeathTimer( FALSE ), m_fDeathTimer( 0.0f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L47) **binary_expression** `c<MAX_CHANNEL_NUMBER`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L47) **for_statement** `for ( int c=0; c<MAX_CHANNEL_NUMBER; ++c )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L47) **init_declarator** `c=0`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L47) **update_expression** `++c`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L49) **assignment_expression** `m_bFIELD_CK[c][i] = false`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L49) **binary_expression** `i<FIELDSERVER_MAX`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L49) **for_statement** `for ( int i=0; i<FIELDSERVER_MAX; ++i )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L49) **init_declarator** `i=0`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L49) **update_expression** `++i`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L52) **call_expression** `m_vecGetWhisperList.clear()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L53) **call_expression** `m_mapFriend.clear()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L54) **call_expression** `m_vecAttend.clear()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L55) **call_expression** `m_mapPartyReq.clear()`


### GLCharAG::~GLCharAG — [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L58-L63)

`GLCharAG::~GLCharAG(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L60) **call_expression** `m_mapFriend.clear()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L61) **call_expression** `m_vecAttend.clear()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L62) **call_expression** `m_mapPartyReq.clear()`


### GLCharAG::CreateChar — [L65–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L65-L70)

`HRESULT GLCharAG::CreateChar ( GLCHARAG_DATA *pchar_data )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L67) **call_expression** `GLCHARAG_DATA::operator = ( *pchar_data )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L69) **return_statement** `return S_OK;`


### GLCharAG::IsDoneFieldCheck — [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L74-L77)

`bool GLCharAG::IsDoneFieldCheck ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L76) **return_statement** `return m_bFIELDCK_OK;`


### GLCharAG::IsFieldCheckComplete — [L82–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L82-L101)

`bool GLCharAG::IsFieldCheckComplete ( bool *pFieldSvr )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L84) **if_statement** `if ( m_bFIELDCK_OK )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L86) **call_expression** `GLAgentServer::GetInstance()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L86) **call_expression** `GLAgentServer::GetInstance().DEBUGMSG_WRITE ( "<string>" )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L87) **return_statement** `return false;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L90) **binary_expression** `c<MAX_CHANNEL_NUMBER`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L90) **for_statement** `for ( int c=0; c<MAX_CHANNEL_NUMBER; ++c )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L90) **init_declarator** `c=0`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L90) **update_expression** `++c`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L92) **binary_expression** `i<FIELDSERVER_MAX`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L92) **for_statement** `for ( int i=0; i<FIELDSERVER_MAX; ++i )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L92) **init_declarator** `i=0`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L92) **update_expression** `++i`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L94) **binary_expression** `c*MAX_CHANNEL_NUMBER`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L94) **binary_expression** `c*MAX_CHANNEL_NUMBER+i`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L94) **binary_expression** `m_bFIELD_CK[c][i]!=pFieldSvr[c*MAX_CHANNEL_NUMBER+i]`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L94) **if_statement** `if ( m_bFIELD_CK[c][i]!=pFieldSvr[c*MAX_CHANNEL_NUMBER+i] )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L94) **return_statement** `return false;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L98) **assignment_expression** `m_bFIELDCK_OK = true`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L100) **return_statement** `return true;`


### GLCharAG::SetCurrentField — [L103–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L103-L130)

`void GLCharAG::SetCurrentField ( DWORD dwSvr, SNATIVEID &sNID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L105) **binary_expression** `m_dwPartyID!=PARTY_NULL`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L105) **binary_expression** `m_dwPartyID!=PARTY_NULL && m_sCurMapID!=sNID`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L105) **binary_expression** `m_sCurMapID!=sNID`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L105) **if_statement** `if ( m_dwPartyID!=PARTY_NULL && m_sCurMapID!=sNID )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L110) **assignment_expression** `NetMsgMap.dwPartyID = m_dwPartyID`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L111) **assignment_expression** `NetMsgMap.dwGaeaID = m_dwGaeaID`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L112) **assignment_expression** `NetMsgMap.sMapID = sNID`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L114) **call_expression** `GLAgentServer::GetInstance()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L114) **call_expression** `GLAgentServer::GetInstance().SENDTOPARTY ( m_dwPartyID, &NetMsgMap )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L118) **call_expression** `GLAgentServer::GetInstance()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L118) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgMap )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L121) **assignment_expression** `m_dwCurFieldSvr = dwSvr`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L123) **call_expression** `GLAgentServer::GetInstance()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L123) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( m_sCurMapID )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L123) **init_declarator** `* pOLD_LAND = GLAgentServer::GetInstance().GetByMapID ( m_sCurMapID )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L124) **call_expression** `pOLD_LAND->DropOutPC ( m_dwGaeaID )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L124) **if_statement** `if ( pOLD_LAND )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L126) **call_expression** `GLAgentServer::GetInstance()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L126) **call_expression** `GLAgentServer::GetInstance().GetByMapID ( sNID )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L126) **init_declarator** `* pNEW_LAND = GLAgentServer::GetInstance().GetByMapID ( sNID )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L127) **call_expression** `pNEW_LAND->DropPC ( m_dwGaeaID )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L127) **if_statement** `if ( pNEW_LAND )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L129) **assignment_expression** `m_sCurMapID = sNID`


### GLCharAG::SetNextFieldSvr — [L132–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L132-L139)

`void GLCharAG::SetNextFieldSvr ( SNATIVEID sMID, DWORD dwGateID, D3DXVECTOR3 vPos, DWORD dwFieldSvr )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L134) **assignment_expression** `m_sNextMapID = sMID`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L135) **assignment_expression** `m_dwNextGateID = dwGateID`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L136) **assignment_expression** `m_vNextPos = vPos`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L138) **assignment_expression** `m_dwNextFieldSvr = dwFieldSvr`


### GLCharAG::ResetNextFieldSvr — [L141–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L141-L147)

`void GLCharAG::ResetNextFieldSvr ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L143) **assignment_expression** `m_sNextMapID = SNATIVEID(MAXLANDMID,MAXLANDSID)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L143) **call_expression** `SNATIVEID(MAXLANDMID,MAXLANDSID)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L144) **assignment_expression** `m_dwNextGateID = 0`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L146) **assignment_expression** `m_dwNextFieldSvr = FIELDSERVER_MAX`


### GLCharAG::GETCONFRONT_LOG — [L150–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L150-L161)

`const SCONFT_LOG* GLCharAG::GETCONFRONT_LOG ( DWORD dwCHARID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L152) **call_expression** `m_mapCONFT.find ( dwCHARID )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L152) **init_declarator** `iter = m_mapCONFT.find ( dwCHARID )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L153) **binary_expression** `iter!= m_mapCONFT.end()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L153) **call_expression** `m_mapCONFT.end()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L153) **if_statement** `if ( iter!= m_mapCONFT.end() )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L155) **init_declarator** `&sCONFT = (*iter).second`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L157) **return_statement** `return &sCONFT;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L160) **return_statement** `return NULL;`


### GLCharAG::SaveLogConfront — [L163–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L163-L184)

`void GLCharAG::SaveLogConfront ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L166) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L166) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L168) **binary_expression** `m_sCONFTING.emTYPE == EMCONFT_ONE`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L168) **if_statement** `if ( m_sCONFTING.emTYPE == EMCONFT_ONE )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L170) **init_declarator** `sCONFT_LOG(0,0.0f)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L171) **call_expression** `m_mapCONFT.find ( m_sCONFTING.dwCHARID )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L171) **init_declarator** `iter = m_mapCONFT.find ( m_sCONFTING.dwCHARID )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L172) **binary_expression** `iter!=m_mapCONFT.end()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L172) **call_expression** `m_mapCONFT.end()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L172) **if_statement** `if ( iter!=m_mapCONFT.end() )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L174) **assignment_expression** `sCONFT_LOG = (*iter).second`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L175) **call_expression** `m_mapCONFT.erase ( iter )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L178) **update_expression** `sCONFT_LOG.dwCOUNT++`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L179) **assignment_expression** `sCONFT_LOG.fTIMER = 0.0f`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L181) **assignment_expression** `m_mapCONFT[m_sCONFTING.dwCHARID] = sCONFT_LOG`


### GLCharAG::ResetConfront — [L186–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L186-L199)

`void GLCharAG::ResetConfront ( EMCONFRONT_END emEND )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L188) **call_expression** `SaveLogConfront ()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L190) **call_expression** `m_sCONFTING.RESET ()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L193) **assignment_expression** `NetMsgClt.emEND = emEND`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L194) **call_expression** `GLAgentServer::GetInstance()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L194) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgClt )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L197) **assignment_expression** `NetMsgFld.emEND = emEND`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L198) **call_expression** `GLAgentServer::GetInstance()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L198) **call_expression** `GLAgentServer::GetInstance().SENDTOFIELD ( m_dwClientID, &NetMsgFld )`


### GLCharAG::ResetConfrontOk — [L201–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L201-L208)

`void GLCharAG::ResetConfrontOk ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L203) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L203) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L205) **call_expression** `SaveLogConfront ()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L206) **call_expression** `m_sCONFTING.RESET ()`


### GLCharAG::StartConfront — [L210–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L210-L232)

`void GLCharAG::StartConfront ( EMCONFT_TYPE emType, DWORD dwTAR_ID, const SCONFT_OPTION &sOption )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L212) **init_declarator** `dwCHARID(0)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L213) **call_expression** `GLAgentServer::GetInstance()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L213) **call_expression** `GLAgentServer::GetInstance().GetChar ( dwTAR_ID )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L213) **init_declarator** `pCHAR = GLAgentServer::GetInstance().GetChar ( dwTAR_ID )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L214) **assignment_expression** `dwCHARID = pCHAR->m_dwCharID`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L214) **if_statement** `if ( pCHAR )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L217) **call_expression** `m_sCONFTING.RESET ()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L219) **assignment_expression** `m_sCONFTING.dwTAR_ID = dwTAR_ID`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L220) **assignment_expression** `m_sCONFTING.dwCHARID = dwCHARID`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L221) **assignment_expression** `m_sCONFTING.emTYPE = emType`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L222) **assignment_expression** `m_sCONFTING.fTIMER = 0.0f`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L223) **assignment_expression** `m_sCONFTING.sOption = sOption`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L228) **assignment_expression** `NetMsgFld.emTYPE = emType`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L229) **assignment_expression** `NetMsgFld.dwTARID = dwTAR_ID`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L230) **assignment_expression** `NetMsgFld.sOption = sOption`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L231) **call_expression** `GLAgentServer::GetInstance()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L231) **call_expression** `GLAgentServer::GetInstance().SENDTOFIELD ( m_dwClientID, &NetMsgFld )`


### GLCharAG::IsCHATBLOCK — [L234–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L234-L248)

`bool GLCharAG::IsCHATBLOCK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L236) **binary_expression** `m_tCHATBLOCK==0`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L236) **if_statement** `if ( m_tCHATBLOCK==0 )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L236) **return_statement** `return false;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L242) **binary_expression** `cBLOCK > cCUR`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L242) **if_statement** `if ( cBLOCK > cCUR )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L242) **return_statement** `return true;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L245) **assignment_expression** `m_tCHATBLOCK = 0`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L247) **return_statement** `return false;`


### GLCharAG::FrameMove — [L250–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L250-L503)

`HRESULT GLCharAG::FrameMove ( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L253) **binary_expression** `m_dwThaiCCafeClass == 1`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L253) **binary_expression** `m_dwThaiCCafeClass == 1 \|\| m_dwThaiCCafeClass == 2`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L253) **binary_expression** `m_dwThaiCCafeClass == 1 \|\| m_dwThaiCCafeClass == 2 \|\| m_dwThaiCCafeClass == 3`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L253) **binary_expression** `m_dwThaiCCafeClass == 2`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L253) **binary_expression** `m_dwThaiCCafeClass == 3`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L253) **if_statement** `if( m_dwThaiCCafeClass == 1 \|\| m_dwThaiCCafeClass == 2 \|\| m_dwThaiCCafeClass == 3 )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L255) **binary_expression** `m_fCyberClassCheck >= 3600`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L255) **if_statement** `if( m_fCyberClassCheck >= 3600 )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L257) **assignment_expression** `m_fCyberClassCheck = 0.0f`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L258) **init_declarator** `*pDbAction = new CThaiCafeClassCheck( m_dwClientID, m_dwThaiCCafeClass, m_szIp )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L258) **new_expression** `new CThaiCafeClassCheck( m_dwClientID, m_dwThaiCCafeClass, m_szIp )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L259) **call_expression** `GLAgentServer::GetInstance()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L259) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L259) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbAction )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L261) **assignment_expression** `m_fCyberClassCheck += fElapsedTime`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L264) **binary_expression** `defined(MYE_PARAM ) \|\| defined(MY_PARAM)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L265) **binary_expression** `m_nMyCCafeClass == 1`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L265) **binary_expression** `m_nMyCCafeClass == 1 \|\| m_nMyCCafeClass == 2`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L265) **binary_expression** `m_nMyCCafeClass == 1 \|\| m_nMyCCafeClass == 2 \|\| m_nMyCCafeClass == 3`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L265) **binary_expression** `m_nMyCCafeClass == 2`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L265) **binary_expression** `m_nMyCCafeClass == 3`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L265) **if_statement** `if( m_nMyCCafeClass == 1 \|\| m_nMyCCafeClass == 2 \|\| m_nMyCCafeClass == 3 )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L267) **binary_expression** `m_fCyberClassCheck >= 3600`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L267) **if_statement** `if( m_fCyberClassCheck >= 3600 )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L269) **assignment_expression** `m_fCyberClassCheck = 0.0f`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L270) **init_declarator** `*pDbAction = new CMyCafeClassCheck( m_dwClientID, m_nMyCCafeClass, m_szIp )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L270) **new_expression** `new CMyCafeClassCheck( m_dwClientID, m_nMyCCafeClass, m_szIp )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L271) **call_expression** `GLAgentServer::GetInstance()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L271) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L271) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbAction )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L273) **assignment_expression** `m_fCyberClassCheck += fElapsedTime`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L279) **if_statement** `if ( m_bDeathTimer )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L281) **assignment_expression** `m_fDeathTimer += fElapsedTime`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L282) **binary_expression** `m_fDeathTimer >= 4.0f`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L282) **if_statement** `if ( m_fDeathTimer >= 4.0f )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L284) **assignment_expression** `m_bDeathTimer = FALSE`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L285) **assignment_expression** `m_fDeathTimer = 0.0f`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L289) **call_expression** `m_mapCONFT.empty()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L289) **if_statement** `if ( !m_mapCONFT.empty() )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L289) **unary_expression** `!m_mapCONFT.empty()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L291) **call_expression** `m_mapCONFT.begin()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L291) **init_declarator** `iter = m_mapCONFT.begin()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L292) **binary_expression** `iter!=m_mapCONFT.end()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L292) **call_expression** `m_mapCONFT.end()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L292) **for_statement** `for ( ; iter!=m_mapCONFT.end(); ++iter )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L292) **update_expression** `++iter`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L294) **init_declarator** `&sCONFT = (*iter).second`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L298) **assignment_expression** `sCONFT.fTIMER += fElapsedTime`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L299) **binary_expression** `sCONFT.fTIMER > GLCONST_CHAR::fCONFRONT_RESET`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L299) **if_statement** `if ( sCONFT.fTIMER > GLCONST_CHAR::fCONFRONT_RESET )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L301) **assignment_expression** `sCONFT.dwCOUNT = 0`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L306) **call_expression** `m_sCONFTING.IsCONFRONTING()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L306) **if_statement** `if ( m_sCONFTING.IsCONFRONTING() )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L310) **init_declarator** `bvalid(false)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L311) **init_declarator** `pTAR_ONE(NULL)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L312) **switch_statement** `switch ( m_sCONFTING.emTYPE )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L314) **case_statement** `case EMCONFT_ONE`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L316) **assignment_expression** `pTAR_ONE = GLAgentServer::GetInstance().GetChar ( m_sCONFTING.dwTAR_ID )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L316) **call_expression** `GLAgentServer::GetInstance()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L316) **call_expression** `GLAgentServer::GetInstance().GetChar ( m_sCONFTING.dwTAR_ID )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L317) **if_statement** `if ( pTAR_ONE )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L319) **call_expression** `pTAR_ONE->GETCONFRONTING()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L319) **init_declarator** `& sTAR_CONFT = pTAR_ONE->GETCONFRONTING()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L320) **assignment_expression** `bvalid = true`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L320) **call_expression** `m_sCONFTING.IsSAMENESS(sTAR_CONFT.emTYPE,pTAR_ONE->m_dwGaeaID)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L320) **if_statement** `if ( m_sCONFTING.IsSAMENESS(sTAR_CONFT.emTYPE,pTAR_ONE->m_dwGaeaID) )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L323) **break_statement** `break;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L325) **case_statement** `case EMCONFT_PARTY`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L327) **init_declarator** `bpartyA(false)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L327) **init_declarator** `bpartyB(false)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L328) **assignment_expression** `bpartyA = true`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L328) **binary_expression** `PARTY_NULL!=m_dwPartyID`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L328) **binary_expression** `PARTY_NULL!=m_dwPartyID && GLAgentServer::GetInstance().GetParty(m_dwPartyID)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L328) **call_expression** `GLAgentServer::GetInstance()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L328) **call_expression** `GLAgentServer::GetInstance().GetParty(m_dwPartyID)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L328) **if_statement** `if ( PARTY_NULL!=m_dwPartyID && GLAgentServer::GetInstance().GetParty(m_dwPartyID) )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L329) **assignment_expression** `bpartyB = true`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L329) **binary_expression** `PARTY_NULL!=m_sCONFTING.dwTAR_ID`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L329) **binary_expression** `PARTY_NULL!=m_sCONFTING.dwTAR_ID && GLAgentServer::GetInstance().GetParty(m_sCONFTING.dwTAR_ID)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L329) **call_expression** `GLAgentServer::GetInstance()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L329) **call_expression** `GLAgentServer::GetInstance().GetParty(m_sCONFTING.dwTAR_ID)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L329) **if_statement** `if ( PARTY_NULL!=m_sCONFTING.dwTAR_ID && GLAgentServer::GetInstance().GetParty(m_sCONFTING.dwTAR_ID) )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L331) **assignment_expression** `bvalid = true`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L331) **binary_expression** `bpartyA && bpartyB`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L331) **if_statement** `if ( bpartyA && bpartyB )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L333) **break_statement** `break;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L335) **case_statement** `case EMCONFT_GUILD`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L337) **call_expression** `GLAgentServer::GetInstance()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L337) **call_expression** `GLAgentServer::GetInstance().GetClubMan()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L337) **init_declarator** `&sClubMan = GLAgentServer::GetInstance().GetClubMan()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L339) **init_declarator** `bclubA(false)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L339) **init_declarator** `bclubB(false)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L340) **assignment_expression** `bclubA = true`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L340) **binary_expression** `CLUB_NULL!=m_dwGuild`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L340) **binary_expression** `CLUB_NULL!=m_dwGuild && sClubMan.GetClub(m_dwGuild)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L340) **call_expression** `sClubMan.GetClub(m_dwGuild)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L340) **if_statement** `if ( CLUB_NULL!=m_dwGuild && sClubMan.GetClub(m_dwGuild) )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L341) **assignment_expression** `bclubB = true`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L341) **binary_expression** `CLUB_NULL!=m_sCONFTING.dwTAR_ID`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L341) **binary_expression** `CLUB_NULL!=m_sCONFTING.dwTAR_ID && sClubMan.GetClub(m_sCONFTING.dwTAR_ID)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L341) **call_expression** `sClubMan.GetClub(m_sCONFTING.dwTAR_ID)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L341) **if_statement** `if ( CLUB_NULL!=m_sCONFTING.dwTAR_ID && sClubMan.GetClub(m_sCONFTING.dwTAR_ID) )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L343) **assignment_expression** `bvalid = true`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L343) **binary_expression** `bclubA && bclubB`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L343) **if_statement** `if ( bclubA && bclubB )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L345) **break_statement** `break;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L348) **if_statement** `if ( !bvalid )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L348) **unary_expression** `!bvalid`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L352) **call_expression** `ResetConfront ( EMCONFRONT_END_FAIL )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L356) **switch_statement** `switch ( m_sCONFTING.emTYPE )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L358) **case_statement** `case EMCONFT_ONE`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L361) **assignment_expression** `m_sCONFTING.fTIMER += fElapsedTime`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L362) **binary_expression** `m_sCONFTING.fTIMER > GLCONST_CHAR::fCONFRONT_TIME`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L362) **if_statement** `if ( m_sCONFTING.fTIMER > GLCONST_CHAR::fCONFRONT_TIME )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L366) **call_expression** `ResetConfront ( EMCONFRONT_END_TIME )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L370) **call_expression** `pTAR_ONE->ResetConfront ( EMCONFRONT_END_TIME )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L373) **binary_expression** `m_sCurMapID != pTAR_ONE->m_sCurMapID`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L373) **if_statement** `if ( m_sCurMapID != pTAR_ONE->m_sCurMapID )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L377) **call_expression** `ResetConfront ( EMCONFRONT_END_MOVEMAP )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L381) **call_expression** `pTAR_ONE->ResetConfront ( EMCONFRONT_END_MOVEMAP )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L383) **break_statement** `break;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L385) **case_statement** `case EMCONFT_PARTY`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L386) **break_statement** `break;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L388) **case_statement** `case EMCONFT_GUILD`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L389) **break_statement** `break;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L394) **assignment_expression** `m_fFRIEND_TIMER += fElapsedTime`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L395) **binary_expression** `m_fFRIEND_TIMER > 2.f`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L395) **if_statement** `if ( m_fFRIEND_TIMER > 2.f )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L397) **assignment_expression** `m_fFRIEND_TIMER = 0.0f`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L401) **init_declarator** `pCHAR = NULL`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L403) **call_expression** `m_mapFriend.begin()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L403) **init_declarator** `iter = m_mapFriend.begin()`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L404) **binary_expression** `iter!=m_mapFriend.end()`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L404) **call_expression** `m_mapFriend.end()`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L404) **for_statement** `for ( ; iter!=m_mapFriend.end(); ++iter )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L404) **update_expression** `++iter`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L406) **init_declarator** `&cFRIEND = (*iter).second`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L408) **binary_expression** `!cFRIEND.IsVALID() \|\| cFRIEND.IsBETRAY()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L408) **call_expression** `cFRIEND.IsBETRAY()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L408) **call_expression** `cFRIEND.IsVALID()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L408) **continue_statement** `continue;`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L408) **if_statement** `if ( !cFRIEND.IsVALID() \|\| cFRIEND.IsBETRAY() )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L408) **unary_expression** `!cFRIEND.IsVALID()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L410) **init_declarator** `bONLINE(false)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L411) **init_declarator** `nCHANNEL(0)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L414) **assignment_expression** `pCHAR = GLAgentServer::GetInstance().GetChar ( cFRIEND.szCharName )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L414) **call_expression** `GLAgentServer::GetInstance()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L414) **call_expression** `GLAgentServer::GetInstance().GetChar ( cFRIEND.szCharName )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L415) **if_statement** `if ( pCHAR )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L418) **assignment_expression** `bONLINE = true`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L419) **assignment_expression** `nCHANNEL = pCHAR->m_nChannel`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L422) **binary_expression** `( bONLINE!=cFRIEND.bONLINE ) \|\| ( nCHANNEL!=cFRIEND.nCHANNEL)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L422) **binary_expression** `bONLINE!=cFRIEND.bONLINE`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L422) **binary_expression** `nCHANNEL!=cFRIEND.nCHANNEL`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L422) **if_statement** `if( ( bONLINE!=cFRIEND.bONLINE ) \|\| ( nCHANNEL!=cFRIEND.nCHANNEL) )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L424) **assignment_expression** `cFRIEND.bONLINE = bONLINE`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L425) **assignment_expression** `cFRIEND.nCHANNEL = nCHANNEL`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L428) **assignment_expression** `NetMsg.nChaFlag = cFRIEND.nCharFlag`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L429) **assignment_expression** `NetMsg.bONLINE = cFRIEND.bONLINE`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L430) **assignment_expression** `NetMsg.nCHANNEL = cFRIEND.nCHANNEL`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L431) **binary_expression** `CHR_ID_LENGTH+1`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L431) **call_expression** `StringCchCopy ( NetMsg.szCHAR, CHR_ID_LENGTH+1, cFRIEND.szCharName )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L432) **call_expression** `GLAgentServer::GetInstance()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L432) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsg )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L457) **if_statement** `if( m_bClubWindowOpen )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L461) **call_expression** `GLAgentServer::GetInstance()`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L461) **call_expression** `GLAgentServer::GetInstance().GetClubMan()`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L461) **init_declarator** `&cClubMan = GLAgentServer::GetInstance().GetClubMan()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L462) **call_expression** `cClubMan.GetClub ( m_dwGuild )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L462) **init_declarator** `*pCLUB = cClubMan.GetClub ( m_dwGuild )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L463) **if_statement** `if ( pCLUB )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L466) **init_declarator** `pCHAR = NULL`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L467) **init_declarator** `bINSERT = false`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L468) **call_expression** `pCLUB->m_mapMembers.begin()`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L468) **init_declarator** `pos = pCLUB->m_mapMembers.begin()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L469) **binary_expression** `pos!=pCLUB->m_mapMembers.end()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L469) **call_expression** `pCLUB->m_mapMembers.end()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L469) **for_statement** `for ( ; pos!=pCLUB->m_mapMembers.end(); ++pos )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L469) **update_expression** `++pos`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L471) **init_declarator** `&sMember = (*pos).second`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L473) **assignment_expression** `pCHAR = GLAgentServer::GetInstance().GetCharID ( sMember.dwID )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L473) **call_expression** `GLAgentServer::GetInstance()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L473) **call_expression** `GLAgentServer::GetInstance().GetCharID ( sMember.dwID )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L474) **init_declarator** `bONLINE(false)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L475) **init_declarator** `nCHANNEL(0)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L476) **init_declarator** `nidMAP(false)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L478) **if_statement** `if ( pCHAR )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L480) **assignment_expression** `bONLINE = true`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L481) **assignment_expression** `nCHANNEL = pCHAR->m_nChannel`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L482) **assignment_expression** `nidMAP = pCHAR->m_sCurMapID`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L485) **assignment_expression** `bINSERT = NetMsgState.ADD ( sMember.dwID, bONLINE, nCHANNEL, nidMAP )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L485) **call_expression** `NetMsgState.ADD ( sMember.dwID, bONLINE, nCHANNEL, nidMAP )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L486) **if_statement** `if ( !bINSERT )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L486) **unary_expression** `!bINSERT`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L488) **call_expression** `GLAgentServer::GetInstance()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L488) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgState )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L489) **call_expression** `NetMsgState.RESET()`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L490) **call_expression** `NetMsgState.ADD ( sMember.dwID, bONLINE, nCHANNEL, nidMAP )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L494) **binary_expression** `NetMsgState.dwNumber!=0`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L494) **if_statement** `if ( NetMsgState.dwNumber!=0 )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L496) **call_expression** `GLAgentServer::GetInstance()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L496) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgState )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L502) **return_statement** `return S_OK;`


### GLCharAG::AddFriend — [L505–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L505-L562)

`void GLCharAG::AddFriend ( char *szFriend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L507) **if_statement** `if ( !szFriend )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L507) **return_statement** `return;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L507) **unary_expression** `!szFriend`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L508) **call_expression** `strcmp(szFriend,m_szName)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L508) **if_statement** `if ( !strcmp(szFriend,m_szName) )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L508) **return_statement** `return;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L508) **unary_expression** `!strcmp(szFriend,m_szName)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L511) **call_expression** `GLAgentServer::GetInstance()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L511) **call_expression** `GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L511) **init_declarator** `pChar = GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L512) **if_statement** `if ( !pChar )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L512) **return_statement** `return;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L512) **unary_expression** `!pChar`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L515) **call_expression** `m_mapFriend.find ( szFriend )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L515) **init_declarator** `iter = m_mapFriend.find ( szFriend )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L516) **binary_expression** `iter!=m_mapFriend.end()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L516) **call_expression** `m_mapFriend.end()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L516) **if_statement** `if ( iter!=m_mapFriend.end() )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L519) **init_declarator** `*pDbStateChaFriend = new CSetChaFriend ( m_dwCharID, pChar->m_dwCharID, EMFRIEND_VALID )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L519) **new_expression** `new CSetChaFriend ( m_dwCharID, pChar->m_dwCharID, EMFRIEND_VALID )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L520) **call_expression** `GLAgentServer::GetInstance()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L520) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L520) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbStateChaFriend )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L523) **call_expression** `SetStateFriend ( szFriend, EMFRIEND_VALID )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L524) **return_statement** `return;`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L544) **binary_expression** `CHR_ID_LENGTH+1`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L544) **call_expression** `StringCchCopy(sFRIEND.szCharName,CHR_ID_LENGTH+1,szFriend)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L545) **call_expression** `StringCchCopy(sFRIEND.szPhoneNumber,SMS_RECEIVER,pChar->m_szPhoneNumber)`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L546) **assignment_expression** `sFRIEND.nCharID = pChar->m_dwCharID`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L547) **assignment_expression** `sFRIEND.nCharFlag = EMFRIEND_VALID`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L548) **assignment_expression** `sFRIEND.bONLINE = true`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L549) **assignment_expression** `sFRIEND.nCHANNEL = pChar->m_nChannel`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L550) **assignment_expression** `m_mapFriend[std::string(szFriend)] = sFRIEND`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L550) **call_expression** `std::string(szFriend)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L554) **init_declarator** `*pDBAddChaFriend = new CAddChaFriend ( m_dwCharID, pChar->m_dwCharID )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L554) **new_expression** `new CAddChaFriend ( m_dwCharID, pChar->m_dwCharID )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L555) **call_expression** `GLAgentServer::GetInstance()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L555) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L555) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDBAddChaFriend )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L560) **assignment_expression** `NetMsg.sFRIEND = sFRIEND`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L561) **call_expression** `GLAgentServer::GetInstance()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L561) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsg )`


### GLCharAG::DelFriend — [L564–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L564-L613)

`bool GLCharAG::DelFriend ( char* szFriend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L567) **call_expression** `m_mapFriend.find ( szFriend )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L567) **init_declarator** `iter = m_mapFriend.find ( szFriend )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L568) **binary_expression** `iter==m_mapFriend.end()`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L568) **call_expression** `m_mapFriend.end()`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L568) **if_statement** `if ( iter==m_mapFriend.end() )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L568) **return_statement** `return false;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L573) **init_declarator** `&cFRIEND = (*iter).second`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L576) **call_expression** `GLITEMLMT::GetInstance()`
- [L576–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L576-L586) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwCharID, // 당사자. EMLOGACT_FRIEND_DEL, // 행위. // ID_CHAR, pFRIEND->nCharID, // 상대방. ID_CHAR, cFRIEND.nCharID, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L591) **init_declarator** `*pDbDelChaFriend = new CDelChaFriend ( m_dwCharID, cFRIEND.nCharID )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L591) **new_expression** `new CDelChaFriend ( m_dwCharID, cFRIEND.nCharID )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L592) **call_expression** `GLAgentServer::GetInstance()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L592) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L592) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbDelChaFriend )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L596) **init_declarator** `*pDbStateChaFriend = new CSetChaFriend ( cFRIEND.nCharID, m_dwCharID, EMFRIEND_BETRAY )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L596) **new_expression** `new CSetChaFriend ( cFRIEND.nCharID, m_dwCharID, EMFRIEND_BETRAY )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L597) **call_expression** `GLAgentServer::GetInstance()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L597) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L597) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbStateChaFriend )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L601) **call_expression** `m_mapFriend.erase ( iter )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L605) **call_expression** `GLAgentServer::GetInstance()`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L605) **call_expression** `GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L605) **init_declarator** `pCharDel = GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L606) **if_statement** `if ( pCharDel )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L609) **call_expression** `pCharDel->SetStateFriend ( m_szName, EMFRIEND_BETRAY )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L612) **return_statement** `return true;`


### GLCharAG::BlockFriend — [L615–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L615-L761)

`bool GLCharAG::BlockFriend ( char* szFriend, bool bBLOCK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L617) **if_statement** `if ( !bBLOCK )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L617) **unary_expression** `!bBLOCK`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L620) **call_expression** `m_mapFriend.find ( szFriend )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L620) **init_declarator** `iter = m_mapFriend.find ( szFriend )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L621) **binary_expression** `iter==m_mapFriend.end()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L621) **call_expression** `m_mapFriend.end()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L621) **if_statement** `if ( iter==m_mapFriend.end() )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L621) **return_statement** `return false;`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L626) **init_declarator** `&cFRIEND = (*iter).second`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L629) **call_expression** `GLITEMLMT::GetInstance()`
- [L629–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L629-L639) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwCharID, // 당사자. EMLOGACT_FRIEND_DEL, // 행위. // ID_CHAR, pFRIEND->nCharID, // 상대방. ID_CHAR, cFRIEND.nCharID, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L644) **init_declarator** `*pDbDelChaFriend = new CDelChaFriend ( m_dwCharID, cFRIEND.nCharID )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L644) **new_expression** `new CDelChaFriend ( m_dwCharID, cFRIEND.nCharID )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L645) **call_expression** `GLAgentServer::GetInstance()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L645) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L645) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbDelChaFriend )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L649) **call_expression** `m_mapFriend.erase ( iter )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L651) **return_statement** `return true;`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L654) **init_declarator** `bOLD_FRIEND(false)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L658) **call_expression** `GLAgentServer::GetInstance()`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L658) **call_expression** `GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L658) **init_declarator** `pCharBlock = GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L659) **if_statement** `if ( !pCharBlock )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L659) **return_statement** `return false;`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L659) **unary_expression** `!pCharBlock`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L662) **call_expression** `m_mapFriend.find ( szFriend )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L662) **init_declarator** `iter = m_mapFriend.find ( szFriend )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L663) **binary_expression** `iter!=m_mapFriend.end()`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L663) **call_expression** `m_mapFriend.end()`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L663) **if_statement** `if ( iter!=m_mapFriend.end() )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L665) **assignment_expression** `bOLD_FRIEND = true`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L669) **assignment_expression** `pFRIEND = &(*iter).second`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L672) **assignment_expression** `pFRIEND->nCharFlag = EMFRIEND_BLOCK`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L693) **call_expression** `GLAgentServer::GetInstance()`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L693) **call_expression** `GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L693) **init_declarator** `pCharBlock = GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L694) **if_statement** `if ( !pCharBlock )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L694) **return_statement** `return false;`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L694) **unary_expression** `!pCharBlock`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L700) **assignment_expression** `sNEW_BLOCK.nCharID = (int) pCharBlock->m_dwCharID`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L700) **cast_expression** `(int) pCharBlock->m_dwCharID`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L701) **binary_expression** `CHR_ID_LENGTH+1`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L701) **call_expression** `StringCchCopy ( sNEW_BLOCK.szCharName, CHR_ID_LENGTH+1, pCharBlock->m_szName )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L702) **assignment_expression** `sNEW_BLOCK.nCharFlag = EMFRIEND_BLOCK`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L704) **assignment_expression** `pFRIEND = &sNEW_BLOCK`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L705) **assignment_expression** `m_mapFriend[std::string(szFriend)] = *pFRIEND`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L705) **call_expression** `std::string(szFriend)`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L708) **assignment_expression** `iter = pCharBlock->m_mapFriend.find( m_szName )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L708) **call_expression** `pCharBlock->m_mapFriend.find( m_szName )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L709) **binary_expression** `iter!=pCharBlock->m_mapFriend.end()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L709) **call_expression** `pCharBlock->m_mapFriend.end()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L709) **if_statement** `if ( iter!=pCharBlock->m_mapFriend.end() )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L711) **init_declarator** `&cFRIEND = (*iter).second`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L714) **call_expression** `cFRIEND.IsBLOCK()`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L714) **if_statement** `if( !cFRIEND.IsBLOCK() )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L714) **unary_expression** `!cFRIEND.IsBLOCK()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L716) **if_statement** `if( bOLD_FRIEND )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L719) **init_declarator** `*pDbStateChaFriend = new CSetChaFriend ( pFRIEND->nCharID, m_dwCharID, EMFRIEND_BETRAY )`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L719) **new_expression** `new CSetChaFriend ( pFRIEND->nCharID, m_dwCharID, EMFRIEND_BETRAY )`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L720) **call_expression** `GLAgentServer::GetInstance()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L720) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L720) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbStateChaFriend )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L725) **call_expression** `pCharBlock->SetStateFriend ( m_szName, EMFRIEND_BETRAY )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L730) **if_statement** `if ( !bOLD_FRIEND )`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L730) **unary_expression** `!bOLD_FRIEND`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L732) **init_declarator** `*pDBAddChaFriend = new CAddChaFriend ( m_dwCharID, pFRIEND->nCharID )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L732) **new_expression** `new CAddChaFriend ( m_dwCharID, pFRIEND->nCharID )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L733) **call_expression** `GLAgentServer::GetInstance()`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L733) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L733) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDBAddChaFriend )`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L737) **call_expression** `GLITEMLMT::GetInstance()`
- [L737–746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L737-L746) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( m_dwCharID, // 당사자. EMLOGACT_FRIEND_BLOCK, // 행위. ID_CHAR, pFRIEND->nCharID, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L749) **init_declarator** `*pDbStateChaFriend = new CSetChaFriend ( m_dwCharID, pFRIEND->nCharID, EMFRIEND_BLOCK )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L749) **new_expression** `new CSetChaFriend ( m_dwCharID, pFRIEND->nCharID, EMFRIEND_BLOCK )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L750) **call_expression** `GLAgentServer::GetInstance()`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L750) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L750) **call_expression** `GLAgentServer::GetInstance().GetDBMan()->AddJob ( pDbStateChaFriend )`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L754) **assignment_expression** `NetMsg.sFRIEND = *pFRIEND`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L755) **call_expression** `GLAgentServer::GetInstance()`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L755) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsg )`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L758) **call_expression** `SetStateFriend( szFriend, EMFRIEND_BLOCK )`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L760) **return_statement** `return true;`


### GLCharAG::SetStateFriend — [L763–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L763-L787)

`void GLCharAG::SetStateFriend ( char *szFriend, DWORD dwFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L766) **call_expression** `m_mapFriend.find ( szFriend )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L766) **init_declarator** `iter = m_mapFriend.find ( szFriend )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L767) **binary_expression** `iter==m_mapFriend.end()`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L767) **call_expression** `m_mapFriend.end()`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L767) **if_statement** `if ( iter==m_mapFriend.end() )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L767) **return_statement** `return;`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L771) **init_declarator** `&sFRIEND = (*iter).second`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L775) **assignment_expression** `sFRIEND.nCharFlag = dwFlag`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L777) **call_expression** `GLAgentServer::GetInstance()`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L777) **call_expression** `GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L777) **init_declarator** `pCHAR = GLAgentServer::GetInstance().GetChar ( szFriend )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L779) **binary_expression** `pCHAR!=NULL`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L779) **init_declarator** `bONLINE = ( pCHAR!=NULL )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L783) **assignment_expression** `NetMsg.nChaFlag = dwFlag`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L784) **assignment_expression** `NetMsg.bONLINE = bONLINE`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L785) **binary_expression** `CHR_ID_LENGTH+1`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L785) **call_expression** `StringCchCopy ( NetMsg.szCHAR, CHR_ID_LENGTH+1, szFriend )`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L786) **call_expression** `GLAgentServer::GetInstance()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L786) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsg )`


### GLCharAG::GetStateFriend — [L789–796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L789-L796)

`int GLCharAG::GetStateFriend ( char *szFriend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L792) **call_expression** `m_mapFriend.find ( szFriend )`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L792) **init_declarator** `iter = m_mapFriend.find ( szFriend )`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L793) **binary_expression** `iter==m_mapFriend.end()`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L793) **call_expression** `m_mapFriend.end()`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L793) **if_statement** `if ( iter==m_mapFriend.end() )`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L793) **return_statement** `return EMFRIEND_OFF;`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L795) **return_statement** `return (*iter).second.nCharFlag;`


### GLCharAG::MsgActState — [L798–832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L798-L832)

`HRESULT GLCharAG::MsgActState ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L800) **cast_expression** `(GLMSG::SNETPC_ACTSTATE *)nmg`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L800) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_ACTSTATE *)nmg`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L802) **init_declarator** `dwOldActState = m_dwActState`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L806) **binary_expression** `m_dwUserLvl >= USER_GM3`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L806) **binary_expression** `m_dwUserLvl >= USER_GM3 \|\| GLCONST_CHAR::bBATTLEROYAL`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L806) **if_statement** `if ( m_dwUserLvl >= USER_GM3 \|\| GLCONST_CHAR::bBATTLEROYAL )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L808) **binary_expression** `pNetMsg->dwActState & EM_REQ_VISIBLENONE`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L808) **call_expression** `SetSTATE ( EM_REQ_VISIBLENONE )`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L808) **if_statement** `if ( pNetMsg->dwActState & EM_REQ_VISIBLENONE )`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L809) **call_expression** `ReSetSTATE ( EM_REQ_VISIBLENONE )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L811) **binary_expression** `pNetMsg->dwActState & EM_REQ_VISIBLEOFF`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L811) **call_expression** `SetSTATE ( EM_REQ_VISIBLEOFF )`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L811) **if_statement** `if ( pNetMsg->dwActState & EM_REQ_VISIBLEOFF )`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L812) **call_expression** `ReSetSTATE ( EM_REQ_VISIBLEOFF )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L815) **binary_expression** `pNetMsg->dwActState & EM_ACT_PEACEMODE`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L815) **call_expression** `SetSTATE ( EM_ACT_PEACEMODE )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L815) **if_statement** `if ( pNetMsg->dwActState & EM_ACT_PEACEMODE )`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L816) **call_expression** `ReSetSTATE ( EM_ACT_PEACEMODE )`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L819) **binary_expression** `pNetMsg->dwActState & EM_ACT_VEHICLE_BOOSTER`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L819) **if_statement** `if ( pNetMsg->dwActState & EM_ACT_VEHICLE_BOOSTER )`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L820) **call_expression** `SetSTATE ( EM_ACT_VEHICLE_BOOSTER )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L822) **call_expression** `ReSetSTATE ( EM_ACT_VEHICLE_BOOSTER )`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L824) **binary_expression** `dwOldActState != m_dwActState`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L824) **binary_expression** `dwOldActState != m_dwActState \|\| GLCONST_CHAR::bBATTLEROYAL`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L824) **if_statement** `if ( dwOldActState != m_dwActState \|\| GLCONST_CHAR::bBATTLEROYAL )`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L827) **assignment_expression** `NetMsgToField.dwActState = m_dwActState`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L828) **call_expression** `GLAgentServer::GetInstance()`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L828) **call_expression** `GLAgentServer::GetInstance().SENDTOFIELD ( m_dwClientID, &NetMsgToField )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L831) **return_statement** `return S_OK;`


### GLCharAG::MsgReqFriendList — [L837–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L837-L869)

`HRESULT GLCharAG::MsgReqFriendList ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L839) **init_declarator** `pCHAR = NULL`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L840) **init_declarator** `bONLINE = false`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L842) **call_expression** `m_mapFriend.begin()`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L842) **init_declarator** `iter = m_mapFriend.begin()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L843) **binary_expression** `iter!=m_mapFriend.end()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L843) **call_expression** `m_mapFriend.end()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L843) **for_statement** `for ( ; iter!=m_mapFriend.end(); ++iter )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L843) **update_expression** `++iter`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L847) **init_declarator** `&sFRIEND = (*iter).second`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L851) **assignment_expression** `pCHAR = GLAgentServer::GetInstance().GetChar ( sFRIEND.szCharName )`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L851) **call_expression** `GLAgentServer::GetInstance()`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L851) **call_expression** `GLAgentServer::GetInstance().GetChar ( sFRIEND.szCharName )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L852) **assignment_expression** `bONLINE = ( pCHAR!=NULL )`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L852) **binary_expression** `pCHAR!=NULL`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L855) **assignment_expression** `sFRIEND.bONLINE = bONLINE`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L856) **if_statement** `if ( pCHAR )`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L859) **assignment_expression** `sFRIEND.nCHANNEL = pCHAR->m_nChannel`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L864) **assignment_expression** `NetMsg.sFRIEND = sFRIEND`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L865) **call_expression** `GLAgentServer::GetInstance()`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L865) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsg )`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L868) **return_statement** `return S_OK;`


### GLCharAG::MsgReqFriendAdd — [L871–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L871-L891)

`HRESULT GLCharAG::MsgReqFriendAdd ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L873) **cast_expression** `(GLMSG::SNETPC_REQ_FRIENDADD *) nmg`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L873) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_FRIENDADD *) nmg`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L875) **call_expression** `GLAgentServer::GetInstance()`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L875) **call_expression** `GLAgentServer::GetInstance().GetChar ( pNetMsg->szADD_CHAR )`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L875) **init_declarator** `pChar = GLAgentServer::GetInstance().GetChar ( pNetMsg->szADD_CHAR )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L876) **if_statement** `if ( !pChar )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L876) **unary_expression** `!pChar`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L879) **binary_expression** `CHR_ID_LENGTH+1`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L879) **call_expression** `StringCchCopy ( NetMsgFB.szADD_CHAR, CHR_ID_LENGTH+1, pNetMsg->szADD_CHAR )`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L880) **assignment_expression** `NetMsgFB.emFB = EMFRIENDADD_ABSENCE`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L881) **call_expression** `GLAgentServer::GetInstance()`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L881) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L882) **return_statement** `return S_OK;`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L887) **binary_expression** `CHR_ID_LENGTH+1`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L887) **call_expression** `StringCchCopy ( NetMsgLure.szREQ_CHAR, CHR_ID_LENGTH+1, m_szName )`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L888) **call_expression** `GLAgentServer::GetInstance()`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L888) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( pChar->m_dwClientID, &NetMsgLure )`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L890) **return_statement** `return S_OK;`


### GLCharAG::MsgReqFriendAddAns — [L893–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L893-L935)

`HRESULT GLCharAG::MsgReqFriendAddAns ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L895) **cast_expression** `(GLMSG::SNETPC_REQ_FRIENDADD_ANS *) nmg`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L895) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_FRIENDADD_ANS *) nmg`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L898) **call_expression** `GLAgentServer::GetInstance()`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L898) **call_expression** `GLAgentServer::GetInstance().GetChar ( pNetMsg->szREQ_CHAR )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L898) **init_declarator** `pChar = GLAgentServer::GetInstance().GetChar ( pNetMsg->szREQ_CHAR )`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L899) **if_statement** `if ( !pChar )`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L899) **unary_expression** `!pChar`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L902) **binary_expression** `CHR_ID_LENGTH+1`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L902) **call_expression** `StringCchCopy ( NetMsgFB.szADD_CHAR, CHR_ID_LENGTH+1, pNetMsg->szREQ_CHAR )`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L903) **assignment_expression** `NetMsgFB.emFB = EMFRIENDADD_ABSENCE`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L904) **call_expression** `GLAgentServer::GetInstance()`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L904) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L905) **return_statement** `return S_OK;`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L908) **if_statement** `if ( !pNetMsg->bOK )`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L908) **unary_expression** `!pNetMsg->bOK`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L911) **binary_expression** `CHR_ID_LENGTH+1`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L911) **call_expression** `StringCchCopy ( NetMsgFB.szADD_CHAR, CHR_ID_LENGTH+1, m_szName )`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L912) **assignment_expression** `NetMsgFB.emFB = EMFRIENDADD_REFUSE`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L913) **call_expression** `GLAgentServer::GetInstance()`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L913) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( pChar->m_dwClientID, &NetMsgFB )`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L914) **return_statement** `return S_OK;`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L918) **call_expression** `GLITEMLMT::GetInstance()`
- [L918–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L918-L927) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( pChar->m_dwCharID, // 당사자. EMLOGACT_FRIEND_ADD, // 행위. ID_CHAR, m_dwCharID, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L931) **call_expression** `AddFriend ( pNetMsg->szREQ_CHAR )`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L932) **call_expression** `pChar->AddFriend ( m_szName )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L934) **return_statement** `return S_OK;`


### GLCharAG::MsgReqFriendDel — [L937–953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L937-L953)

`HRESULT GLCharAG::MsgReqFriendDel ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L939) **cast_expression** `(GLMSG::SNETPC_REQ_FRIENDDEL *) nmg`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L939) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_FRIENDDEL *) nmg`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L942) **call_expression** `DelFriend ( pNetMsg->szDEL_CHAR )`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L942) **init_declarator** `bDEL = DelFriend ( pNetMsg->szDEL_CHAR )`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L947) **assignment_expression** `NetMsgFB.emFB = EMFRIENDDEL_OK`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L947) **if_statement** `if ( bDEL )`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L948) **assignment_expression** `NetMsgFB.emFB = EMFRIENDDEL_FAIL`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L949) **binary_expression** `CHR_ID_LENGTH+1`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L949) **call_expression** `StringCchCopy ( NetMsgFB.szDEL_CHAR, CHR_ID_LENGTH+1, pNetMsg->szDEL_CHAR )`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L950) **call_expression** `GLAgentServer::GetInstance()`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L950) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L952) **return_statement** `return S_OK;`


### GLCharAG::MsgReqFriendBlock — [L955–980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L955-L980)

`HRESULT GLCharAG::MsgReqFriendBlock ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L957) **cast_expression** `(GLMSG::SNETPC_REQ_FRIENDBLOCK *) nmg`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L957) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_REQ_FRIENDBLOCK *) nmg`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L960) **call_expression** `BlockFriend ( pNetMsg->szCHAR, pNetMsg->bBLOCK )`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L960) **init_declarator** `bOK = BlockFriend ( pNetMsg->szCHAR, pNetMsg->bBLOCK )`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L965) **assignment_expression** `NetMsgFB.emFB = (pNetMsg->bBLOCK?EMFRIENDBLOCK_ON:EMFRIENDBLOCK_OFF)`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L965) **conditional_expression** `pNetMsg->bBLOCK?EMFRIENDBLOCK_ON:EMFRIENDBLOCK_OFF`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L965) **if_statement** `if ( bOK )`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L966) **assignment_expression** `NetMsgFB.emFB = EMFRIENDBLOCK_FAIL`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L968) **binary_expression** `CHR_ID_LENGTH+1`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L968) **call_expression** `StringCchCopy ( NetMsgFB.szCHAR, CHR_ID_LENGTH+1, pNetMsg->szCHAR )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L969) **call_expression** `GLAgentServer::GetInstance()`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L969) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L971) **if_statement** `if ( !pNetMsg->bBLOCK )`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L971) **unary_expression** `!pNetMsg->bBLOCK`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L974) **assignment_expression** `NetMsgFB.emFB = EMFRIENDDEL_OK`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L975) **binary_expression** `CHR_ID_LENGTH+1`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L975) **call_expression** `StringCchCopy ( NetMsgFB.szDEL_CHAR, CHR_ID_LENGTH+1, pNetMsg->szCHAR )`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L976) **call_expression** `GLAgentServer::GetInstance()`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L976) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( m_dwClientID, &NetMsgFB )`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L979) **return_statement** `return S_OK;`


### GLCharAG::MsgRenameBrd — [L985–1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L985-L1100)

`HRESULT GLCharAG::MsgRenameBrd ( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L987) **cast_expression** `(GLMSG::SNETPC_INVEN_RENAME_AGTBRD *) nmg`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L987) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_INVEN_RENAME_AGTBRD *) nmg`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L991) **assignment_expression** `NetMsgFriendClt.dwGaeaID = m_dwGaeaID`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L992) **call_expression** `StringCchCopy ( NetMsgFriendClt.szOldName, CHAR_SZNAME, pNetMsg->szOldName )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L993) **call_expression** `StringCchCopy ( NetMsgFriendClt.szNewName, CHAR_SZNAME, pNetMsg->szNewName )`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L995) **init_declarator** `pFriend = NULL`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L996) **call_expression** `m_mapFriend.begin()`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L996) **init_declarator** `iter = m_mapFriend.begin()`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L997) **binary_expression** `iter!=m_mapFriend.end()`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L997) **call_expression** `m_mapFriend.end()`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L997) **for_statement** `for ( ; iter!=m_mapFriend.end(); ++iter )`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L997) **update_expression** `++iter`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1001) **init_declarator** `&cFRIEND = (*iter).second`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1004) **assignment_expression** `pFriend = GLAgentServer::GetInstance().GetChar ( cFRIEND.szCharName )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1004) **call_expression** `GLAgentServer::GetInstance()`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1004) **call_expression** `GLAgentServer::GetInstance().GetChar ( cFRIEND.szCharName )`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1006) **if_statement** `if ( pFriend )`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1008) **call_expression** `pFriend->m_mapFriend.find ( m_szName )`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1008) **init_declarator** `iter = pFriend->m_mapFriend.find ( m_szName )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1009) **binary_expression** `iter!=pFriend->m_mapFriend.end()`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1009) **call_expression** `pFriend->m_mapFriend.end()`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1009) **if_statement** `if ( iter!=pFriend->m_mapFriend.end() )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1011) **call_expression** `pFriend->m_mapFriend.erase ( m_szName )`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1014) **call_expression** `StringCchCopy(sFRIEND.szCharName, CHR_ID_LENGTH, pNetMsg->szNewName)`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1015) **assignment_expression** `sFRIEND.nCharID = m_dwCharID`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1016) **assignment_expression** `sFRIEND.nCharFlag = EMFRIEND_VALID`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1017) **assignment_expression** `sFRIEND.bONLINE = true`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1018) **assignment_expression** `sFRIEND.nCHANNEL = m_nChannel`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1019) **assignment_expression** `pFriend->m_mapFriend[std::string(pNetMsg->szNewName)] = sFRIEND`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1019) **call_expression** `std::string(pNetMsg->szNewName)`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1021) **call_expression** `GLAgentServer::GetInstance()`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1021) **call_expression** `GLAgentServer::GetInstance().SENDTOCLIENT ( pFriend->m_dwClientID, &NetMsgFriendClt )`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1048) **call_expression** `GLAgentServer::GetInstance()`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1048) **call_expression** `GLAgentServer::GetInstance().GetParty ( m_dwPartyID )`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1048) **init_declarator** `* pParty = GLAgentServer::GetInstance().GetParty ( m_dwPartyID )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1049) **if_statement** `if ( pParty )`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1053) **assignment_expression** `NetMsgPartyClt.dwPartyID = m_dwPartyID`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1054) **assignment_expression** `NetMsgPartyClt.dwGaeaID = m_dwGaeaID`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1055) **call_expression** `StringCchCopy ( NetMsgPartyClt.szName, CHAR_SZNAME, pNetMsg->szNewName )`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1056) **call_expression** `GLAgentServer::GetInstance()`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1056) **call_expression** `GLAgentServer::GetInstance().SENDTOPARTY ( m_dwPartyID, &NetMsgPartyClt )`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1060) **assignment_expression** `NetMsgPartyFld.dwPartyID = m_dwPartyID`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1061) **assignment_expression** `NetMsgPartyFld.dwGaeaID = m_dwGaeaID`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1062) **call_expression** `StringCchCopy ( NetMsgPartyFld.szName, CHAR_SZNAME, pNetMsg->szNewName )`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1063) **call_expression** `GLAgentServer::GetInstance()`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1063) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgPartyFld )`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1067) **call_expression** `GLAgentServer::GetInstance()`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1067) **call_expression** `GLAgentServer::GetInstance().GetClubMan()`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1067) **init_declarator** `&cClubMan = GLAgentServer::GetInstance().GetClubMan()`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1068) **call_expression** `cClubMan.GetClub ( m_dwGuild )`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1068) **init_declarator** `*pCLUB = cClubMan.GetClub ( m_dwGuild )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1069) **if_statement** `if ( pCLUB )`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1071) **call_expression** `pCLUB->GetMember ( m_dwCharID )`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1071) **init_declarator** `* pClubMember = pCLUB->GetMember ( m_dwCharID )`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1073) **call_expression** `pCLUB->IsMaster ( m_dwCharID )`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1073) **if_statement** `if ( pCLUB->IsMaster ( m_dwCharID ) )`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1075) **call_expression** `StringCchCopy ( pCLUB->m_szMasterName, CHAR_SZNAME, pNetMsg->szNewName )`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1078) **if_statement** `if ( pClubMember )`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1080) **call_expression** `StringCchCopy ( pClubMember->m_szName, CHAR_SZNAME, pNetMsg->szNewName )`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1084) **assignment_expression** `NetMsgClubClt.dwClubID = pCLUB->m_dwID`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1085) **assignment_expression** `NetMsgClubClt.dwCharID = m_dwCharID`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1086) **call_expression** `StringCchCopy ( NetMsgClubClt.szName, CHAR_SZNAME, pNetMsg->szNewName )`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1087) **call_expression** `GLAgentServer::GetInstance()`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1087) **call_expression** `GLAgentServer::GetInstance().SENDTOCLUBCLIENT ( pCLUB->m_dwID, &NetMsgClubClt )`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1091) **assignment_expression** `NetMsgClubFld.dwClubID = pCLUB->m_dwID`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1092) **assignment_expression** `NetMsgClubFld.dwCharID = m_dwCharID`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1093) **call_expression** `StringCchCopy ( NetMsgClubFld.szName, CHAR_SZNAME, pNetMsg->szNewName )`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1094) **call_expression** `GLAgentServer::GetInstance()`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1094) **call_expression** `GLAgentServer::GetInstance().SENDTOALLCHANNEL ( &NetMsgClubFld )`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1097) **call_expression** `GLAgentServer::GetInstance()`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1097) **call_expression** `GLAgentServer::GetInstance().ChangeNameMap ( this, m_szName, pNetMsg->szNewName )`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1099) **return_statement** `return S_OK;`


### GLCharAG::MsgPhoneNumberBrd — [L1102–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1102-L1141)

`HRESULT GLCharAG::MsgPhoneNumberBrd( NET_MSG_GENERIC* nmg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1104) **cast_expression** `(GLMSG::SNETPC_PHONE_NUMBER_AGTBRD *) nmg`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1104) **init_declarator** `*pNetMsg = (GLMSG::SNETPC_PHONE_NUMBER_AGTBRD *) nmg`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1108) **assignment_expression** `NetMsgFriendClt.dwGaeaID = m_dwGaeaID`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1109) **call_expression** `StringCchCopy ( NetMsgFriendClt.szName, CHAR_SZNAME, pNetMsg->szName )`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1110) **call_expression** `StringCchCopy ( NetMsgFriendClt.szNewPhoneNumber, SMS_RECEIVER, pNetMsg->szNewPhoneNumber )`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1112) **init_declarator** `pFriend = NULL`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.cpp#L1113) **call_expression** `m_mapFriend.begin()`
