# RanSource/Lib_Client/G-Logic/GLCharAG.h

Source: [RanSource/Lib_Client/G-Logic/GLCharAG.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h)

- Encoding: `cp949`; lines: 195
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L2) `./GLContrlCharJoinMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h)

## Types, fields, declarations, enumerators and macros
- [L5–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L5-L190) **class_specifier** `GLCharAG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L8) **type_definition** `typedef std::map<DWORD,SCONFT_LOG> CONFT_MAP;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L9) **type_definition** `typedef CONFT_MAP::iterator CONFT_MAP_ITER;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L12) **type_definition** `typedef std::map<DWORD,DWORD> MAPPARTY_REQ;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L13) **type_definition** `typedef MAPPARTY_REQ::iterator MAPPARTY_REQ_ITER;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L16) **field_declaration** `DWORD m_dwClientID;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L17) **field_declaration** `int m_nChannel;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L20) **field_declaration** `DWORD m_dwGaeaID;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L21) **field_declaration** `DWORD m_dwPartyID;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L23) **field_declaration** `DWORD m_dwActState;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L25) **field_declaration** `SNATIVEID m_sCurMapID;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L26) **field_declaration** `DWORD m_dwCurFieldSvr;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L28) **field_declaration** `SNATIVEID m_sNextMapID;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L29) **field_declaration** `DWORD m_dwNextGateID;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L30) **field_declaration** `D3DXVECTOR3 m_vNextPos;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L31) **field_declaration** `DWORD m_dwNextFieldSvr;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L33) **field_declaration** `SGLNODE<GLCharAG*>* m_pPCNode;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L35) **field_declaration** `vector<SGETWHISPERLIST> m_vecGetWhisperList;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L37) **field_declaration** `SGETWHISPERLIST m_GmWhisperList;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L38) **field_declaration** `bool m_bViewWhisperMSG;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L41) **field_declaration** `bool m_bFIELDCK_OK;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L42) **field_declaration** `DWORD m_dwFIELDCK_NUM;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L43) **field_declaration** `DWORD m_dwFIELDCK_BEING;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L44) **field_declaration** `bool m_bFIELD_CK[MAX_CHANNEL_NUMBER][FIELDSERVER_MAX];`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L46) **field_declaration** `SPARTY_OPT m_sReqPartyOpt;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L49) **field_declaration** `CONFT_MAP m_mapCONFT;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L50) **field_declaration** `SCONFTING m_sCONFTING;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L51) **field_declaration** `SCONFTING m_sREQCONFTING;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L53) **field_declaration** `float m_fFRIEND_TIMER;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L55) **field_declaration** `bool m_bReciveEventTime;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L56) **field_declaration** `bool m_bTracingUser;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L58) **field_declaration** `DWORD m_dwComboAttend;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L60) **field_declaration** `float m_fCyberClassCheck;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L62) **field_declaration** `__time64_t m_tLoginTime;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L64) **field_declaration** `MAPPARTY_REQ m_mapPartyReq;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L68) **field_declaration** `BOOL m_bDeathTimer;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L69) **field_declaration** `float m_fDeathTimer;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L72) **field_declaration** `bool m_bFriendWindowOpen;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L73) **field_declaration** `bool m_bClubWindowOpen;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L88) **field_declaration** `HRESULT CreateChar ( GLCHARAG_DATA *pchar_data );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L93) **field_declaration** `bool IsFieldCheckComplete ( bool *pFieldSvr );`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L97) **field_declaration** `bool IsDoneFieldCheck ();`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L100) **field_declaration** `bool IsCHATBLOCK ();`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L103) **field_declaration** `void SetCurrentField ( DWORD dwSvr, SNATIVEID &sNID );`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L105) **field_declaration** `void ResetNextFieldSvr ();`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L106) **field_declaration** `void SetNextFieldSvr ( SNATIVEID sMID, DWORD dwGateID, D3DXVECTOR3 vPos, DWORD dwFieldSvr );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L110) **field_declaration** `const SCONFT_LOG* GETCONFRONT_LOG ( DWORD dwCHARID );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L113) **field_declaration** `void SaveLogConfront ();`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L115) **field_declaration** `void StartConfront ( EMCONFT_TYPE emType, DWORD dwTAR_ID, const SCONFT_OPTION &sOption );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L116) **field_declaration** `void ResetConfront ( EMCONFRONT_END emEND );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L117) **field_declaration** `void ResetConfrontOk ();`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L120) **field_declaration** `void AddFriend ( char *szFriend );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L121) **field_declaration** `bool DelFriend ( char* szFriend );`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L122) **field_declaration** `bool BlockFriend ( char* szFriend, bool bBLOCK );`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L123) **field_declaration** `void SetStateFriend ( char *szFriend, DWORD dwFlag );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L124) **field_declaration** `int GetStateFriend ( char *szFriend );`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L127) **field_declaration** `void CarcAttendCombo();`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L130) **field_declaration** `HRESULT MsgActState ( NET_MSG_GENERIC* nmg );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L131) **field_declaration** `HRESULT MsgReqFriendList ( NET_MSG_GENERIC* nmg );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L132) **field_declaration** `HRESULT MsgReqFriendAdd ( NET_MSG_GENERIC* nmg );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L133) **field_declaration** `HRESULT MsgReqFriendAddAns ( NET_MSG_GENERIC* nmg );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L134) **field_declaration** `HRESULT MsgReqFriendDel ( NET_MSG_GENERIC* nmg );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L135) **field_declaration** `HRESULT MsgReqFriendBlock ( NET_MSG_GENERIC* nmg );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L137) **field_declaration** `HRESULT MsgClubMemberReqAgt ( NET_MSG_GENERIC* nmg );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L138) **field_declaration** `HRESULT MsgClubMemberDel ( NET_MSG_GENERIC* nmg );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L139) **field_declaration** `HRESULT MsgClubMemberSecede ( NET_MSG_GENERIC* nmg );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L140) **field_declaration** `HRESULT MsgClubAuthorityReq ( NET_MSG_GENERIC* nmg );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L141) **field_declaration** `HRESULT MsgClubAuthorityReqAns ( NET_MSG_GENERIC* nmg );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L142) **field_declaration** `HRESULT MsgClubMarkInfo ( NET_MSG_GENERIC* nmg );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L143) **field_declaration** `HRESULT MsgClubMarkChange ( NET_MSG_GENERIC* nmg );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L144) **field_declaration** `HRESULT MsgClubRank2Agt ( NET_MSG_GENERIC* nmg );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L145) **field_declaration** `HRESULT MsgClubGuidCommission ( NET_MSG_GENERIC* nmg );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L146) **field_declaration** `HRESULT MsgClubNoticeReq ( NET_MSG_GENERIC* nmg );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L147) **field_declaration** `HRESULT MsgClubSubMaster ( NET_MSG_GENERIC* nmg );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L148) **field_declaration** `HRESULT MsgClubAllianceReq ( NET_MSG_GENERIC* nmg );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L149) **field_declaration** `HRESULT MsgClubAllianceReqAns ( NET_MSG_GENERIC* nmg );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L150) **field_declaration** `HRESULT MsgClubAllianceDelReq ( NET_MSG_GENERIC* nmg );`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L151) **field_declaration** `HRESULT MsgClubAllianceSecReq ( NET_MSG_GENERIC* nmg );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L152) **field_declaration** `HRESULT MsgClubAllianceDisReq ( NET_MSG_GENERIC* nmg );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L154) **field_declaration** `HRESULT MsgClubBattleReq ( NET_MSG_GENERIC* nmg );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L155) **field_declaration** `HRESULT MsgClubBattleReqAns ( NET_MSG_GENERIC* nmg );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L156) **field_declaration** `HRESULT MsgClubBattleReqAnsAlliance ( NET_MSG_GENERIC* nmg );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L157) **field_declaration** `HRESULT MsgClubBattleArmisticeReq ( NET_MSG_GENERIC* nmg );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L158) **field_declaration** `HRESULT MsgClubBattleArmisticeReqAns ( NET_MSG_GENERIC* nmg );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L159) **field_declaration** `HRESULT MsgClubBattleSubmissionReq ( NET_MSG_GENERIC* nmg );`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L161) **field_declaration** `HRESULT MsgAllianceBattleReq ( NET_MSG_GENERIC* nmg );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L162) **field_declaration** `HRESULT MsgAllianceBattleReqAns ( NET_MSG_GENERIC* nmg );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L163) **field_declaration** `HRESULT MsgAllianceBattleArmisticeReq ( NET_MSG_GENERIC* nmg );`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L164) **field_declaration** `HRESULT MsgAllianceBattleArmisticeReqAns ( NET_MSG_GENERIC* nmg );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L165) **field_declaration** `HRESULT MsgAllianceBattleSubmissionReq ( NET_MSG_GENERIC* nmg );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L168) **field_declaration** `HRESULT MsgRenameBrd ( NET_MSG_GENERIC* nmg );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L169) **field_declaration** `HRESULT MsgPhoneNumberBrd ( NET_MSG_GENERIC* nmg );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L170) **field_declaration** `HRESULT MsgUpdateStartMap ( NET_MSG_GENERIC* nmg );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L173) **field_declaration** `HRESULT MsgChangeArm( NET_MSG_GENERIC* nmg );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L175) **field_declaration** `HRESULT MsgFriendClubWindowOpen( NET_MSG_GENERIC* nmg );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L177) **field_declaration** `HRESULT MsgReqQboxOption( NET_MSG_GENERIC* nmg );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L179) **field_declaration** `HRESULT MsgReqAttendList( NET_MSG_GENERIC* nmg );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L181) **field_declaration** `HRESULT MsgReqAttendance( NET_MSG_GENERIC* nmg );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L184) **field_declaration** `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L185) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L188) **declaration** `GLCharAG(void);`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L189) **declaration** `~GLCharAG(void);`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L192) **type_definition** `typedef GLCharAG* PGLCHARAG;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L193) **type_definition** `typedef CGLLIST<PGLCHARAG> AGCHARLIST;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L194) **type_definition** `typedef SGLNODE<PGLCHARAG> AGCHARNODE;`

## Function list
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L76) `BOOL IsSTATE ( DWORD dwState )` → [`IsSTATE`](../../../symbols/1e.md#sym-1e2248d0617cd90a0b6d036ec6f55d373028787a)
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L79) `void SetSTATE ( DWORD dwState )` → [`SetSTATE`](../../../symbols/54.md#sym-5472ba9b41bd6c7727fd0996d2605797a06c6868)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L80) `void ReSetSTATE ( DWORD dwState )` → [`ReSetSTATE`](../../../symbols/1f.md#sym-1f4f1f4e00ca13a1f1f86f31405ec3a3bac0117a)
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L83) `void SetPartyID ( DWORD dwPartyID )` → [`SetPartyID`](../../../symbols/8a.md#sym-8ad62af5ef2a31cb91e1caf82e1a8e863d31ac41)
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L84) `void ReSetPartyID ()` → [`ReSetPartyID`](../../../symbols/a0.md#sym-a09c4108e2510c9c733e01f43fdf45ffbdff787a)
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L85) `DWORD GetPartyID ()` → [`GetPartyID`](../../../symbols/d3.md#sym-d34935ae788b4ced6dbfd2885d98ce55b5626425)
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L111) `const SCONFTING& GETCONFRONTING ()` → [`GETCONFRONTING`](../../../symbols/38.md#sym-389815db5af724593c770907a1d5049d4ff3db1c)

### IsSTATE — [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L76)

`BOOL IsSTATE ( DWORD dwState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L76) **binary_expression** `m_dwActState&dwState`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L76) **return_statement** `return m_dwActState&dwState;`

### SetSTATE — [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L79)

`void SetSTATE ( DWORD dwState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L79) **assignment_expression** `m_dwActState \|= dwState`

### ReSetSTATE — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L80)

`void ReSetSTATE ( DWORD dwState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L80) **assignment_expression** `m_dwActState &= ~dwState`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L80) **unary_expression** `~dwState`

### SetPartyID — [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L83)

`void SetPartyID ( DWORD dwPartyID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L83) **assignment_expression** `m_dwPartyID = dwPartyID`

### ReSetPartyID — [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L84)

`void ReSetPartyID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L84) **assignment_expression** `m_dwPartyID = (DWORD) PARTY_NULL`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L84) **cast_expression** `(DWORD) PARTY_NULL`

### GetPartyID — [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L85)

`DWORD GetPartyID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L85) **return_statement** `return m_dwPartyID;`

### GETCONFRONTING — [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L111)

`const SCONFTING& GETCONFRONTING ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L111) **return_statement** `return m_sCONFTING;`

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L33) `SGLNODE<GLCharAG*>* m_pPCNode;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L88) `HRESULT CreateChar ( GLCHARAG_DATA *pchar_data );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L93) `bool IsFieldCheckComplete ( bool *pFieldSvr );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L110) `const SCONFT_LOG* GETCONFRONT_LOG ( DWORD dwCHARID );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L120) `void AddFriend ( char *szFriend );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L121) `bool DelFriend ( char* szFriend );`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L122) `bool BlockFriend ( char* szFriend, bool bBLOCK );`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L123) `void SetStateFriend ( char *szFriend, DWORD dwFlag );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L124) `int GetStateFriend ( char *szFriend );`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L130) `HRESULT MsgActState ( NET_MSG_GENERIC* nmg );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L131) `HRESULT MsgReqFriendList ( NET_MSG_GENERIC* nmg );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L132) `HRESULT MsgReqFriendAdd ( NET_MSG_GENERIC* nmg );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L133) `HRESULT MsgReqFriendAddAns ( NET_MSG_GENERIC* nmg );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L134) `HRESULT MsgReqFriendDel ( NET_MSG_GENERIC* nmg );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L135) `HRESULT MsgReqFriendBlock ( NET_MSG_GENERIC* nmg );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L137) `HRESULT MsgClubMemberReqAgt ( NET_MSG_GENERIC* nmg );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L138) `HRESULT MsgClubMemberDel ( NET_MSG_GENERIC* nmg );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L139) `HRESULT MsgClubMemberSecede ( NET_MSG_GENERIC* nmg );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L140) `HRESULT MsgClubAuthorityReq ( NET_MSG_GENERIC* nmg );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L141) `HRESULT MsgClubAuthorityReqAns ( NET_MSG_GENERIC* nmg );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L142) `HRESULT MsgClubMarkInfo ( NET_MSG_GENERIC* nmg );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L143) `HRESULT MsgClubMarkChange ( NET_MSG_GENERIC* nmg );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L144) `HRESULT MsgClubRank2Agt ( NET_MSG_GENERIC* nmg );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L145) `HRESULT MsgClubGuidCommission ( NET_MSG_GENERIC* nmg );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L146) `HRESULT MsgClubNoticeReq ( NET_MSG_GENERIC* nmg );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L147) `HRESULT MsgClubSubMaster ( NET_MSG_GENERIC* nmg );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L148) `HRESULT MsgClubAllianceReq ( NET_MSG_GENERIC* nmg );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L149) `HRESULT MsgClubAllianceReqAns ( NET_MSG_GENERIC* nmg );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L150) `HRESULT MsgClubAllianceDelReq ( NET_MSG_GENERIC* nmg );`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L151) `HRESULT MsgClubAllianceSecReq ( NET_MSG_GENERIC* nmg );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L152) `HRESULT MsgClubAllianceDisReq ( NET_MSG_GENERIC* nmg );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L154) `HRESULT MsgClubBattleReq ( NET_MSG_GENERIC* nmg );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L155) `HRESULT MsgClubBattleReqAns ( NET_MSG_GENERIC* nmg );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L156) `HRESULT MsgClubBattleReqAnsAlliance ( NET_MSG_GENERIC* nmg );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L157) `HRESULT MsgClubBattleArmisticeReq ( NET_MSG_GENERIC* nmg );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L158) `HRESULT MsgClubBattleArmisticeReqAns ( NET_MSG_GENERIC* nmg );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L159) `HRESULT MsgClubBattleSubmissionReq ( NET_MSG_GENERIC* nmg );`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L161) `HRESULT MsgAllianceBattleReq ( NET_MSG_GENERIC* nmg );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L162) `HRESULT MsgAllianceBattleReqAns ( NET_MSG_GENERIC* nmg );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L163) `HRESULT MsgAllianceBattleArmisticeReq ( NET_MSG_GENERIC* nmg );`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L164) `HRESULT MsgAllianceBattleArmisticeReqAns ( NET_MSG_GENERIC* nmg );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L165) `HRESULT MsgAllianceBattleSubmissionReq ( NET_MSG_GENERIC* nmg );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L168) `HRESULT MsgRenameBrd ( NET_MSG_GENERIC* nmg );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L169) `HRESULT MsgPhoneNumberBrd ( NET_MSG_GENERIC* nmg );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L170) `HRESULT MsgUpdateStartMap ( NET_MSG_GENERIC* nmg );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L173) `HRESULT MsgChangeArm( NET_MSG_GENERIC* nmg );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L175) `HRESULT MsgFriendClubWindowOpen( NET_MSG_GENERIC* nmg );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L177) `HRESULT MsgReqQboxOption( NET_MSG_GENERIC* nmg );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L179) `HRESULT MsgReqAttendList( NET_MSG_GENERIC* nmg );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L181) `HRESULT MsgReqAttendance( NET_MSG_GENERIC* nmg );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L184) `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharAG.h#L192) `typedef GLCharAG* PGLCHARAG;`
