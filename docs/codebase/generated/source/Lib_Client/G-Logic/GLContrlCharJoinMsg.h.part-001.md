# RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h — part 1

[Back to file index](GLContrlCharJoinMsg.h.md)

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L2) `map` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L3) `string` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L4) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)


## Types, fields, declarations, enumerators and macros
- [L7–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L7-L17) **enum_specifier** `EMREQ_RECALL_FB`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L9) **enumerator** `EMREQ_RECALL_FB_OK = 0`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L10) **enumerator** `EMREQ_RECALL_FB_FAIL = 1`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L11) **enumerator** `EMREQ_RECALL_FB_ITEM = 2`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L12) **enumerator** `EMREQ_RECALL_FB_CONDITION = 3`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L13) **enumerator** `EMREQ_RECALL_FB_NOTLASTCALL = 4`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L14) **enumerator** `EMREQ_RECALL_FB_PK_LEVEL = 5`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L15) **enumerator** `EMREQ_RECALL_FB_JOINCON = 6`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L16) **enumerator** `EMREQ_RECALL_FB_IMMOVABLE = 7`
- [L19–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L19-L28) **enum_specifier** `EMREQ_TELEPORT_FB`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L21) **enumerator** `EMREQ_TELEPORT_FB_OK = 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L22) **enumerator** `EMREQ_TELEPORT_FB_FAIL = 1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L23) **enumerator** `EMREQ_TELEPORT_FB_ITEM = 2`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L24) **enumerator** `EMREQ_TELEPORT_FB_CONDITION = 3`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L25) **enumerator** `EMREQ_TELEPORT_FB_PK_LEVEL = 4`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L26) **enumerator** `EMREQ_TELEPORT_FB_JOINCON = 5`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L27) **enumerator** `EMREQ_TELEPORT_FB_IMMOVABLE = 6`
- [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L30-L34) **enum_specifier** `EMREQ_MUST_LEAVE_MAP_FB`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L32) **enumerator** `EMREQ_MUST_LEAVE_MAP_FB_OK = 0`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L33) **enumerator** `EMREQ_MUST_LEAVE_MAP_FB_FAIL = 1`
- [L36–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L36-L42) **enum_specifier** `EMFRIEND_FLAGS`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L38) **enumerator** `EMFRIEND_BLOCK = -1`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L39) **enumerator** `EMFRIEND_OFF = 0`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L40) **enumerator** `EMFRIEND_VALID = 1`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L41) **enumerator** `EMFRIEND_BETRAY = 2`
- [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L44-L48) **enum_specifier** `EMSAVECHARPOS_FB`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L46) **enumerator** `EMSAVECHARPOS_FB_FAIL = 0`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L47) **enumerator** `EMSAVECHARPOS_FB_OK = 1`
- [L50–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L50-L76) **struct_specifier** `SFRIEND`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L52) **field_declaration** `int nCharID;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L53) **field_declaration** `int nCharFlag;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L54) **field_declaration** `TCHAR szCharName[CHR_ID_LENGTH+1];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L55) **field_declaration** `TCHAR szPhoneNumber[SMS_RECEIVER];`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L57) **field_declaration** `bool bONLINE;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L58) **field_declaration** `int nCHANNEL;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L75) **field_declaration** `SFRIEND& operator= ( const SFRIEND &cData );`
- [L78–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L78-L172) **struct_specifier** `GLCHARAG_DATA`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L80) **type_definition** `typedef std::map<std::string,SFRIEND> MAPFRIEND;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L81) **type_definition** `typedef MAPFRIEND::iterator MAPFRIEND_ITER;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L82) **type_definition** `typedef std::vector<USER_ATTEND_INFO> VECATTEND;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L84) **field_declaration** `DWORD m_dwUserID;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L85) **field_declaration** `DWORD m_dwUserLvl;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L86) **field_declaration** `__time64_t m_tPREMIUM;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L87) **field_declaration** `__time64_t m_tCHATBLOCK;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L90) **field_declaration** `DWORD m_dwServerID;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L91) **field_declaration** `DWORD m_dwCharID;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L92) **field_declaration** `char m_szName[CHAR_SZNAME];`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L93) **field_declaration** `TCHAR m_szPhoneNumber[SMS_RECEIVER];`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L94) **field_declaration** `char m_szUserName[USR_ID_LENGTH+1];`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L95) **field_declaration** `TCHAR m_szIp[MAX_IP_LENGTH+1];`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L97) **field_declaration** `int m_dwThaiCCafeClass;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L98) **field_declaration** `int m_nMyCCafeClass;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L100) **field_declaration** `EMCHARCLASS m_emClass;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L101) **field_declaration** `WORD m_wSchool;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L103) **field_declaration** `DWORD m_dwGuild;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L104) **field_declaration** `__time64_t m_tSECEDE;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L106) **field_declaration** `int m_nBright;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L107) **field_declaration** `BOOL m_bUseArmSub;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L111) **field_declaration** `SNATIVEID m_sStartMapID;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L112) **field_declaration** `DWORD m_dwStartGate;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L113) **field_declaration** `D3DXVECTOR3 m_vStartPos;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L115) **field_declaration** `SChinaTime m_sChinaTime;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L116) **field_declaration** `SVietnamGainSystem m_sVietnamSystem;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L118) **field_declaration** `SEventTime m_sEventTime;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L120) **field_declaration** `SNATIVEID m_sSaveMapID;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L121) **field_declaration** `D3DXVECTOR3 m_vSavePos;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L123) **field_declaration** `MAPFRIEND m_mapFriend;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L124) **field_declaration** `VECATTEND m_vecAttend;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L126) **field_declaration** `bool m_bTracingUser;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L129) **field_declaration** `WORD m_wCaptureTheFlagTeam;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L171) **field_declaration** `GLCHARAG_DATA& operator= ( const GLCHARAG_DATA &cData );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L174) **struct_specifier** `SCHARDATA2`
- [L181–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L181-L199) **struct_specifier** `SNETJOIN2AGENTSERVER`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L183) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L185) **field_declaration** `DWORD m_dwClientID;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L186) **field_declaration** `GLCHARAG_DATA* m_pCharAgData;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L188) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(GLCHARAG_DATA*)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L189) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L202–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L202-L236) **struct_specifier** `SNETJOIN2FIELDSERVER`
- [L204–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L204-L217) **struct_specifier** `SINFO`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L206) **field_declaration** `EMGAME_JOINTYPE m_emType;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L207) **field_declaration** `SNATIVEID m_sStartMap;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L208) **field_declaration** `DWORD m_dwStartGate;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L209) **field_declaration** `D3DXVECTOR3 m_vStartPos;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L210) **field_declaration** `DWORD m_dwActState;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L211) **field_declaration** `BOOL m_bUseArmSub;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L212) **field_declaration** `INT m_dwThaiCCafeClass;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L213) **field_declaration** `INT m_nMyCCafeClass;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L214) **field_declaration** `SChinaTime m_sChinaTime;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L215) **field_declaration** `SVietnamGainSystem m_sVietnamSystem;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L216) **field_declaration** `SEventTime m_sEventTime;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L219) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L221) **field_declaration** `DWORD m_dwClientID;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L222) **field_declaration** `SCHARDATA2* m_pCharData;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L223) **field_declaration** `SINFO m_sINFO;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L225) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(SCHARDATA2*)+sizeof(SINFO)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L226) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L238–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L238-L248) **struct_specifier** `SNETLOBBY_REQ_GAME_JOIN`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L240) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L251–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L251-L263) **struct_specifier** `SNETLOBBY_CHARINFO`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L253) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L255) **field_declaration** `SCHARINFO_LOBBY Data;`
- [L266–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L266-L347) **struct_specifier** `SNETLOBBY_CHARJOIN`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L268) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L270) **field_declaration** `char szUserID[USR_ID_LENGTH+1];`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L272) **field_declaration** `DWORD dwClientID;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L273) **field_declaration** `DWORD dwGaeaID;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L275) **field_declaration** `SNATIVEID sMapID;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L276) **field_declaration** `D3DXVECTOR3 vPos;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L278) **field_declaration** `SCHARDATA Data;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L280) **field_declaration** `WORD wSKILLQUICK_ACT;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L281) **field_declaration** `SNATIVEID sSKILLQUICK[EMSKILLQUICK_SIZE];`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L282) **field_declaration** `SACTION_SLOT sACTIONQUICK[EMACTIONQUICK_SIZE];`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L284) **field_declaration** `DWORD dwNumInvenItems;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L285) **field_declaration** `DWORD dwNumVNInvenItems;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L286) **field_declaration** `DWORD dwNumSkill;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L287) **field_declaration** `DWORD dwNumQuestProc;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L288) **field_declaration** `DWORD dwNumQuestEnd;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L289) **field_declaration** `DWORD dwChargeItem;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L290) **field_declaration** `DWORD dwItemCoolTime;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L293) **field_declaration** `DWORD dwNumActivityProg;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L294) **field_declaration** `DWORD dwNumActivityDone;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L296) **field_declaration** `bool bBIGHEAD;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L297) **field_declaration** `bool bBIGHAND;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L299) **field_declaration** `SNATIVEID sStartMapID;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L300) **field_declaration** `DWORD dwStartGate;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L302) **field_declaration** `SNATIVEID sLastCallMapID;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L303) **field_declaration** `D3DXVECTOR3 vLastCallPos;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L305) **field_declaration** `bool bTracingChar;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L307) **field_declaration** `DWORD dwThaiCCafeClass;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L308) **field_declaration** `INT nMyCCafeClass;`
- [L350–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L350-L362) **struct_specifier** `SNETLOBBY_CHARPUTON`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L352) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L354) **field_declaration** `SITEMCUSTOM PutOnItems[SLOT_TSIZE];`
- [L365–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L365-L375) **struct_specifier** `SNETENTRY_FAILED`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L367) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L377–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L377-L389) **struct_specifier** `SNETLIMITTIME_OVER`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L379) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L380) **field_declaration** `int nRemainTime;`
- [L392–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L392-L406) **struct_specifier** `SNETLOBBY_CHARPUTON_EX`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L394) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L396) **field_declaration** `int nSlot;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L397) **field_declaration** `SITEMCUSTOM PutOnItem;`
- [L408–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L408-L433) **struct_specifier** `SNETLOBBY_CHARSKILL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L410) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L412) **field_declaration** `DWORD wNum;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L413) **field_declaration** `SCHARSKILL sSKILL[EMGLMSG_SKILLMAX];`
- [L436–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L436-L447) **struct_specifier** `SNETLOBBY_INVENITEM`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L438) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L439) **field_declaration** `SINVENITEM Data;`
- [L450–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L450-L461) **struct_specifier** `SNETLOBBY_VIETNAM_INVENITEM`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L452) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L453) **field_declaration** `SINVENITEM Data;`
- [L464–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L464-L493) **struct_specifier** `SNETLOBBY_QUEST_PROG`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L466) **enumerator** `EMSIZE_MAX = NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)-sizeof(DWORD)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L468) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L470) **field_declaration** `DWORD dwLengthStream;`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L471) **field_declaration** `BYTE arraySTREAM[EMSIZE_MAX];`
- [L496–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L496-L525) **struct_specifier** `SNETLOBBY_QUEST_END`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L498) **enumerator** `EMSIZE_MAX = NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)-sizeof(DWORD)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L500) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L502) **field_declaration** `DWORD dwLengthStream;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L503) **field_declaration** `BYTE arraySTREAM[EMSIZE_MAX];`
- [L527–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L527-L542) **struct_specifier** `SNETLOBBY_CHARGE_ITEM`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L529) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L531) **field_declaration** `char szPurKey[PURKEY_LENGTH+1];`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L532) **field_declaration** `SNATIVEID nidITEM;`
- [L544–571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L544-L571) **struct_specifier** `SNETLOBBY_ITEM_COOLTIME`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L546) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L548) **field_declaration** `DWORD dwNum;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L549) **field_declaration** `EMCOOL_TYPE emCoolType;`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L550) **field_declaration** `ITEM_COOLTIME sItemCoolTime[EMGLMSG_COOLTIMEMAX];`
- [L573–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L573-L585) **struct_specifier** `SNETLOBBY_CHARJOIN_FB`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L575) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L576) **field_declaration** `EMCHAR_JOIN_FB emCharJoinFB;`
- [L587–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L587-L597) **struct_specifier** `SNETLOBBY_CHARJOIN_CHINA_ERROR`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L589) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L600–622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L600-L622) **struct_specifier** `SNETPC_FIELDSVR_CHARCHK`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L602) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L603) **field_declaration** `DWORD dwGaeaID;`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L604) **field_declaration** `DWORD dwClientID;`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L606) **field_declaration** `DWORD dwUserID;`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L607) **field_declaration** `DWORD dwCharID;`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L608) **field_declaration** `CHAR szName[CHR_ID_LENGTH+1];`
- [L625–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L625-L647) **struct_specifier** `SNETPC_FIELDSVR_CHARCHK_FB`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L627) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L628) **field_declaration** `DWORD dwGaeaID;`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L629) **field_declaration** `CHAR szName[CHR_ID_LENGTH+1];`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L631) **field_declaration** `int nChannel;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L632) **field_declaration** `DWORD dwFIELDID;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L633) **field_declaration** `bool bExist;`
- [L650–660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L650-L660) **struct_specifier** `SNETPC_FIELDSVR_OUT`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L652) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L663–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L663-L673) **struct_specifier** `SNETPC_FIELDSVR_OUT_FB`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L665) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L676–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L676-L686) **struct_specifier** `SNETPC_REBIRTH_OUT`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L678) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L689–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L689-L699) **struct_specifier** `SNETPC_REBIRTH_OUT_FB`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L691) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L702–714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L702-L714) **struct_specifier** `SNETREQ_GATEOUT_REQ`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L704) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L705) **field_declaration** `DWORD dwGateID;`
- [L716–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L716-L730) **struct_specifier** `SNETREQ_GATEOUT`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L718) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L719) **field_declaration** `DWORD dwGateID;`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L720) **field_declaration** `DWORD dwGaeaID;`
- [L732–750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L732-L750) **struct_specifier** `SNETREQ_GATEOUT_FB`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L734) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L736) **field_declaration** `EMCHAR_GATEOUT_FB emFB;`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L738) **field_declaration** `SNATIVEID sMapID;`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L739) **field_declaration** `D3DXVECTOR3 vPos;`
- [L752–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L752-L762) **struct_specifier** `SNETREQ_LANDIN`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L754) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L764–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L764-L774) **struct_specifier** `SNETREQ_READY`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L766) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L777–791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L777-L791) **struct_specifier** `SNETPC_REQ_REBIRTH`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L779) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L782) **field_declaration** `bool bRegenEntryFailed;`
- [L793–817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L793-L817) **struct_specifier** `SNETPC_REQ_REBIRTH_FB`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L795) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L797) **field_declaration** `SNATIVEID sMapID;`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L798) **field_declaration** `D3DXVECTOR3 vPos;`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L800) **field_declaration** `WORD wNowHP;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L801) **field_declaration** `WORD wNowMP;`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L802) **field_declaration** `WORD wNowSP;`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L804) **field_declaration** `bool bRegenEntryFailed;`
- [L819–836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L819-L836) **struct_specifier** `SNETPC_REQ_RECALL_AG`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L821) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L823) **field_declaration** `SNATIVEID sMAPID;`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L824) **field_declaration** `DWORD dwGATEID;`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L825) **field_declaration** `D3DXVECTOR3 vPOS;`
- [L838–855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L838-L855) **struct_specifier** `SNETPC_REQ_RECALL_FB`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L840) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L842) **field_declaration** `EMREQ_RECALL_FB emFB;`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L843) **field_declaration** `SNATIVEID sMAPID;`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L844) **field_declaration** `D3DXVECTOR3 vPOS;`
- [L857–874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L857-L874) **struct_specifier** `SNETPC_REQ_MUST_LEAVE_MAP_AG`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L859) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L861) **field_declaration** `SNATIVEID sMAPID;`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L862) **field_declaration** `DWORD dwGATEID;`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L863) **field_declaration** `D3DXVECTOR3 vPOS;`
- [L876–893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L876-L893) **struct_specifier** `SNETPC_REQ_MUST_LEAVE_MAP_FB`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L878) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L880) **field_declaration** `EMREQ_MUST_LEAVE_MAP_FB emFB;`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L881) **field_declaration** `SNATIVEID sMAPID;`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L882) **field_declaration** `D3DXVECTOR3 vPOS;`
- [L895–909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L895-L909) **struct_specifier** `SNETPC_REQ_MUST_LEAVE_MAP`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L897) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L898) **field_declaration** `SNATIVEID sMAPID;`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L899) **field_declaration** `DWORD dwGATEID;`
- [L912–926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L912-L926) **struct_specifier** `SNETPC_REQ_TELEPORT_AG`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L914) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L915) **field_declaration** `SNATIVEID sMAPID;`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L916) **field_declaration** `D3DXVECTOR3 vPOS;`
- [L928–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L928-L945) **struct_specifier** `SNETPC_REQ_TELEPORT_FB`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L930) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L932) **field_declaration** `EMREQ_TELEPORT_FB emFB;`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L933) **field_declaration** `SNATIVEID sMAPID;`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L934) **field_declaration** `D3DXVECTOR3 vPOS;`
- [L947–984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L947-L984) **struct_specifier** `SNETPC_LAND_INFO`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L949) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L951) **field_declaration** `SNATIVEID nidMAP;`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L952) **field_declaration** `bool bClubBattle;`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L953) **field_declaration** `bool bClubBattleHall;`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L954) **field_declaration** `bool bClubDeathMatch;`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L955) **field_declaration** `bool bClubDeathMatchHall;`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L956) **field_declaration** `bool bPK;`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L958) **field_declaration** `DWORD dwGuidClub;`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L959) **field_declaration** `DWORD dwGuidClubMarkVer;`
- [L960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L960) **field_declaration** `char szGuidClubName[CHAR_SZNAME];`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L961) **field_declaration** `float fCommission;`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L962) **field_declaration** `bool bPVPTyranny;`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L963) **field_declaration** `bool bPVPSchoolWars;`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L964) **field_declaration** `bool bPVPCaptureTheFlag;`
- [L986–998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L986-L998) **struct_specifier** `SNETPC_SERVER_INFO`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L988) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L989) **field_declaration** `bool bSCHOOL_FREEPK;`
- [L1000–1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1000-L1012) **struct_specifier** `SNETPC_SERVER_BRIGHTEVENT_INFO`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1002) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1003) **field_declaration** `bool bBRIGHTEVENT;`
- [L1014–1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1014-L1026) **struct_specifier** `SNETPC_SERVER_CLUB_BATTLE_INFO`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1016) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1017) **field_declaration** `bool bClubBattle;`
- [L1028–1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1028-L1040) **struct_specifier** `SNETPC_SERVER_CLUB_BATTLE_REMAIN_AG`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1030) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1031) **field_declaration** `DWORD dwGaeaID;`
- [L1043–1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1043-L1055) **struct_specifier** `SNETPC_SERVER_CLUB_DEATHMATCH_INFO`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1045) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1046) **field_declaration** `bool bClubDeathMatch;`
- [L1057–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1057-L1069) **struct_specifier** `SNETPC_SERVER_CLUB_DEATHMATCH_REMAIN_AG`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1059) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1060) **field_declaration** `DWORD dwGaeaID;`
- [L1071–1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1071-L1083) **struct_specifier** `SNETPC_SCHOOLFREEPK_FLD`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1073) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1074) **field_declaration** `bool bSCHOOL_FREEPK;`
- [L1085–1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1085-L1105) **struct_specifier** `SNETPC_SAVECHARPOSRST_FROMDB`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1087) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1089) **field_declaration** `DWORD dwCharID;`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1090) **field_declaration** `DWORD dwFieldServer;`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1091) **field_declaration** `EMSAVECHARPOS_FB emFB;`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1093) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)*3`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1094) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L1107–1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1107-L1119) **struct_specifier** `SNETPC_MARKETCHECK`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1109) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1110) **field_declaration** `DWORD dwGaeaID;`
- [L1122–1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1122-L1133) **struct_specifier** `SNETLOBBY_ITEMFOOD`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1124) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1125) **field_declaration** `SFITEMFACT sFITEMFACT[FITEMFACT_SIZE];`
- [L1136–1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1136-L1161) **struct_specifier** `SNETLOBBY_ACTIVITY_PROG`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1138) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1140) **field_declaration** `DWORD dwNum;`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1141) **field_declaration** `SACTIVITY_CHAR_DATA sActivity[EMGLMSG_ACTIVITY_MAX];`
- [L1164–1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1164-L1189) **struct_specifier** `SNETLOBBY_ACTIVITY_DONE`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1166) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1168) **field_declaration** `DWORD dwNum;`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1169) **field_declaration** `SACTIVITY_CHAR_DATA sActivity[EMGLMSG_ACTIVITY_MAX];`
- [L1191–1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1191-L1200) **struct_specifier** `SNETPC_REQ_DEATHTIMER_AG`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1193) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1202–1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1202-L1211) **struct_specifier** `SNETPC_REQ_DEATHTIMER_FB_AG`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1204) **field_declaration** `NET_MSG_GENERIC nmg;`


## Function list
- [L60–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L60-L68) `SFRIEND () : nCharID(0) , nCharFlag(EMFRIEND_OFF) , bONLINE(false) , nCHANNEL(0)` → [`SFRIEND`](../../../symbols/9a.md#sym-9ae03866c3c9f3d3dfce385f6f13a0b81b62f2f8)
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L70) `bool IsVALID()` → [`IsVALID`](../../../symbols/f5.md#sym-f51a9c000988874e891ac314e53828fb53865df7)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L71) `bool IsBLOCK()` → [`IsBLOCK`](../../../symbols/97.md#sym-971e86352554b65bf1652d941e950244f7fe355e)
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L72) `bool IsOFF()` → [`IsOFF`](../../../symbols/ff.md#sym-ff25599adc3ace329d731b9206ae6392205f24fc)
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L73) `bool IsBETRAY()` → [`IsBETRAY`](../../../symbols/af.md#sym-afb1d22a3cd708292bcc06cccba137d5d34b96ac)
- [L132–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L132-L169) `GLCHARAG_DATA () : m_dwUserID(0), m_dwUserLvl(0), m_tPREMIUM(0), m_tCHATBLOCK(0), m_dwServerID(0), m_dwCharID(0), m_emClass(GLCC_BRAWLER_M), m_wSchool(0), m_dwGuild(CLUB_NULL), m_tSECEDE(0), m_nBright(0), m_bUseArmSub(FALSE), m_dwStartGate(0), m_vStartPos(0,0,0), m_sSaveMapID(NATIVEID_NULL()), m_vSavePos(0,0,0), m_dwThaiCCafeClass(0), m_nMyCCafeClass(0), m_bTracingUser(FALSE), /*pvp capture the flag, Juver, 2018/01/29 */ m_wCaptureTheFlagTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`GLCHARAG_DATA`](../../../symbols/37.md#sym-37d8d294f62958125a5f64c670f93df54fc2870a)
- [L191–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L191-L198) `SNETJOIN2AGENTSERVER () : m_dwClientID(0), m_pCharAgData(0)` → [`SNETJOIN2AGENTSERVER`](../../../symbols/2e.md#sym-2e52549742e315fd252ff2be282ea7ca45c2d93a)
- [L228–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L228-L235) `SNETJOIN2FIELDSERVER () : m_dwClientID(0), m_pCharData(0)` → [`SNETJOIN2FIELDSERVER`](../../../symbols/9e.md#sym-9e8bc5507b97f623189165f043693e88cdda5c33)
- [L242–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L242-L247) `SNETLOBBY_REQ_GAME_JOIN ()` → [`SNETLOBBY_REQ_GAME_JOIN`](../../../symbols/b0.md#sym-b0e4028a9575efc648c6dc1ff5d0b4a014f18fed)
- [L257–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L257-L262) `SNETLOBBY_CHARINFO ()` → [`SNETLOBBY_CHARINFO`](../../../symbols/37.md#sym-37d63e654094316b119dad76d8a0227cb7fcd71e)
- [L311–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L311-L346) `SNETLOBBY_CHARJOIN () : dwClientID(0), dwGaeaID(0), wSKILLQUICK_ACT(0), dwNumInvenItems(0), dwNumVNInvenItems(0), dwNumSkill(0), dwNumQuestProc(0), dwNumQuestEnd(0), dwChargeItem(0), dwItemCoolTime(0), /*activity system, Juver, 2017/10/30 */ dwNumActivityProg(0), dwNumActivityDone(0), bBIGHEAD(false), bBIGHAND(false), sStartMapID(false), dwStartGate(0), sLastCallMapID(false), vLastCallPos(0,0,0), bTracingChar(FALSE), dwThaiCCafeClass(0), nMyCCafeClass(0)` → [`SNETLOBBY_CHARJOIN`](../../../symbols/71.md#sym-718aacfd75645dd411ef16d42e89c4bedcef585a)
- [L356–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L356-L361) `SNETLOBBY_CHARPUTON ()` → [`SNETLOBBY_CHARPUTON`](../../../symbols/72.md#sym-72d80ab06eb689475437278e39907f1e1e4c8022)
- [L369–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L369-L374) `SNETENTRY_FAILED ()` → [`SNETENTRY_FAILED`](../../../symbols/88.md#sym-88463afe85ace9195a10dabc35eef4c146f1154c)
- [L382–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L382-L388) `SNETLIMITTIME_OVER () : nRemainTime( 0 )` → [`SNETLIMITTIME_OVER`](../../../symbols/8c.md#sym-8c1a05a04c7114c6d7719902debbf806306a87a0)
- [L399–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L399-L405) `SNETLOBBY_CHARPUTON_EX () : nSlot ( 0 )` → [`SNETLOBBY_CHARPUTON_EX`](../../../symbols/57.md#sym-57bb0abbbd0fdf90b4e31c4723880d83383f9470)
- [L415–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L415-L421) `SNETLOBBY_CHARSKILL () : wNum(0)` → [`SNETLOBBY_CHARSKILL`](../../../symbols/f8.md#sym-f8f213b6e790e7c35326d5d7b6f6743269734783)
- [L423–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L423-L432) `BOOL ADD ( const SCHARSKILL &sSkill )` → [`ADD`](../../../symbols/f9.md#sym-f9460492306d4b99cd31848c3a99a26a7e978d96)
- [L441–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L441-L446) `SNETLOBBY_INVENITEM ()` → [`SNETLOBBY_INVENITEM`](../../../symbols/db.md#sym-db5835e16ec623d1930b34a9a8801fca236a7c05)
- [L455–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L455-L460) `SNETLOBBY_VIETNAM_INVENITEM ()` → [`SNETLOBBY_VIETNAM_INVENITEM`](../../../symbols/b7.md#sym-b7e2fc3a39bb97d344ace69d2774265af0f39a0f)
- [L473–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L473-L479) `SNETLOBBY_QUEST_PROG () : dwLengthStream(0)` → [`SNETLOBBY_QUEST_PROG`](../../../symbols/eb.md#sym-eb3bbe813aeab95eda6613fa6b23ba2f646fa34a)
- [L481–492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L481-L492) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )` → [`SETSTREAM`](../../../symbols/0e.md#sym-0eb4a86df91cb3980d15fe65aeca3552f108f7f0)
- [L505–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L505-L511) `SNETLOBBY_QUEST_END () : dwLengthStream(0)` → [`SNETLOBBY_QUEST_END`](../../../symbols/47.md#sym-47e84119ef8b3be139825a875d0c6e9c585f33e0)
- [L513–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L513-L524) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )` → [`SETSTREAM`](../../../symbols/0e.md#sym-0eb4a86df91cb3980d15fe65aeca3552f108f7f0)
- [L534–541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L534-L541) `SNETLOBBY_CHARGE_ITEM () : nidITEM(false)` → [`SNETLOBBY_CHARGE_ITEM`](../../../symbols/12.md#sym-121ef46ce94eaaf61b6d68b41aa848787e5d9a50)
- [L552–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L552-L559) `SNETLOBBY_ITEM_COOLTIME () : dwNum(0) , emCoolType( EMCOOL_ITEMID )` → [`SNETLOBBY_ITEM_COOLTIME`](../../../symbols/99.md#sym-99031700bd5ef2b5b3d75fcbe455c73389ece858)
- [L561–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L561-L570) `BOOL ADD ( const ITEM_COOLTIME &sCoolTime )` → [`ADD`](../../../symbols/f9.md#sym-f9460492306d4b99cd31848c3a99a26a7e978d96)
- [L578–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L578-L584) `SNETLOBBY_CHARJOIN_FB () : emCharJoinFB(EMCJOIN_FB_NOWLOGIN)` → [`SNETLOBBY_CHARJOIN_FB`](../../../symbols/30.md#sym-30cedbe69267f0d75ea7f2c372e2d25439a5f77c)
- [L591–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L591-L596) `SNETLOBBY_CHARJOIN_CHINA_ERROR ()` → [`SNETLOBBY_CHARJOIN_CHINA_ERROR`](../../../symbols/e6.md#sym-e625ab0188c823a12ec7b998ea52ce0169df93f3)
- [L610–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L610-L621) `SNETPC_FIELDSVR_CHARCHK () : dwGaeaID(0) , dwClientID(0) , dwUserID(0) , dwCharID(0)` → [`SNETPC_FIELDSVR_CHARCHK`](../../../symbols/c9.md#sym-c97957db55289e2284419a7443962f00819bb079)
- [L636–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L636-L646) `SNETPC_FIELDSVR_CHARCHK_FB () : dwGaeaID(0) , nChannel(0) , dwFIELDID(0) , bExist(false)` → [`SNETPC_FIELDSVR_CHARCHK_FB`](../../../symbols/80.md#sym-80b25dc4475e5a0190a0a5b7d5b34684440cc9c6)
- [L654–659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L654-L659) `SNETPC_FIELDSVR_OUT ()` → [`SNETPC_FIELDSVR_OUT`](../../../symbols/59.md#sym-59d7d1aa25480d7ac7ddb8f2d7749a2889d7cfca)
- [L667–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L667-L672) `SNETPC_FIELDSVR_OUT_FB ()` → [`SNETPC_FIELDSVR_OUT_FB`](../../../symbols/5d.md#sym-5da08dac65150fc6af081508498aad089e5c8546)
- [L680–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L680-L685) `SNETPC_REBIRTH_OUT ()` → [`SNETPC_REBIRTH_OUT`](../../../symbols/36.md#sym-360f5ae67505f2381a523f9510d24cdbb0740263)
- [L693–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L693-L698) `SNETPC_REBIRTH_OUT_FB ()` → [`SNETPC_REBIRTH_OUT_FB`](../../../symbols/31.md#sym-310ee820ee6f58fb71e9f009e555a1ec921645b1)
- [L707–713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L707-L713) `SNETREQ_GATEOUT_REQ () : dwGateID(0)` → [`SNETREQ_GATEOUT_REQ`](../../../symbols/00.md#sym-00b4246dc1d921a944880499297301254d5cf567)
- [L722–729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L722-L729) `SNETREQ_GATEOUT () : dwGateID(0) , dwGaeaID(0)` → [`SNETREQ_GATEOUT`](../../../symbols/c1.md#sym-c1f080f3eec73b607ee7f5c703d677e528799350)
- [L741–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L741-L749) `SNETREQ_GATEOUT_FB () : emFB(EMCHAR_GATEOUT_OK) , sMapID(0,0) , vPos(0,0,0)` → [`SNETREQ_GATEOUT_FB`](../../../symbols/52.md#sym-52ed96d0286a1a5b28a02b2d0d5033ad68bc1e5c)
- [L756–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L756-L761) `SNETREQ_LANDIN ()` → [`SNETREQ_LANDIN`](../../../symbols/16.md#sym-16f3881a314a608a377014c368f9b2362534a373)
- [L768–773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L768-L773) `SNETREQ_READY ()` → [`SNETREQ_READY`](../../../symbols/f5.md#sym-f563a9756a952e56916fd0464a24e516f94f4f7d)
- [L784–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L784-L790) `SNETPC_REQ_REBIRTH () : bRegenEntryFailed(false)` → [`SNETPC_REQ_REBIRTH`](../../../symbols/94.md#sym-94d21be93f92d2395cfc854e1fa0ce1e7faa1791)
- [L806–816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L806-L816) `SNETPC_REQ_REBIRTH_FB () : vPos(0,0,0), wNowHP(0), wNowMP(0), wNowSP(0), bRegenEntryFailed(FALSE)` → [`SNETPC_REQ_REBIRTH_FB`](../../../symbols/60.md#sym-607d445a00bce68b13d48ce0ce1977ceaa309910)
- [L827–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L827-L835) `SNETPC_REQ_RECALL_AG () : sMAPID(false), dwGATEID(UINT_MAX), vPOS(0,0,0)` → [`SNETPC_REQ_RECALL_AG`](../../../symbols/36.md#sym-3681847dee6ed8dc1b0c4d8f09e96dbc59d7d084)
- [L846–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L846-L854) `SNETPC_REQ_RECALL_FB () : emFB(EMREQ_RECALL_FB_OK), sMAPID(false), vPOS(0,0,0)` → [`SNETPC_REQ_RECALL_FB`](../../../symbols/81.md#sym-816f1c5df37d3997c2358e6a43c85730f963ead8)
- [L865–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L865-L873) `SNETPC_REQ_MUST_LEAVE_MAP_AG () : sMAPID(false), dwGATEID(UINT_MAX), vPOS(0,0,0)` → [`SNETPC_REQ_MUST_LEAVE_MAP_AG`](../../../symbols/1a.md#sym-1aae2778f0059e8499686bf5aaab8f02cbaf8946)
- [L884–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L884-L892) `SNETPC_REQ_MUST_LEAVE_MAP_FB () : emFB(EMREQ_MUST_LEAVE_MAP_FB_FAIL), sMAPID(false), vPOS(0,0,0)` → [`SNETPC_REQ_MUST_LEAVE_MAP_FB`](../../../symbols/39.md#sym-392cbcdd097e46e07d01bf98331f2b9a0874d27a)
- [L901–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L901-L908) `SNETPC_REQ_MUST_LEAVE_MAP () : sMAPID(false), dwGATEID(0)` → [`SNETPC_REQ_MUST_LEAVE_MAP`](../../../symbols/4a.md#sym-4af6611603b52ae51f73c2c216eec45c456f8f72)
- [L918–925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L918-L925) `SNETPC_REQ_TELEPORT_AG () : sMAPID(false), vPOS(0,0,0)` → [`SNETPC_REQ_TELEPORT_AG`](../../../symbols/25.md#sym-25f2036505727e4772516c932798b458b2f35110)
- [L936–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L936-L944) `SNETPC_REQ_TELEPORT_FB () : emFB(EMREQ_TELEPORT_FB_OK), sMAPID(false), vPOS(0,0,0)` → [`SNETPC_REQ_TELEPORT_FB`](../../../symbols/eb.md#sym-eb8c81cf68dd47b48901fee6c3aab3adb45f4b54)
- [L966–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L966-L983) `SNETPC_LAND_INFO () : bClubBattle(false) , bClubBattleHall(false) , bPK(false) , bClubDeathMatch(false) , bClubDeathMatchHall(false) , dwGuidClub(CLUB_NULL) , dwGuidClubMarkVer(0) , fCommission(0.0f) , bPVPTyranny(false) /*pvp tyranny, Juver, 2017/08/25 */ , bPVPSchoolWars(false) /*school wars, Juver, 2018/01/19 */ , bPVPCaptureTheFlag(false) /*pvp capture the flag, Juver, 2018/01/31 */` → [`SNETPC_LAND_INFO`](../../../symbols/b2.md#sym-b229c9a8fb4054b211ec647d67531990af805345)
- [L991–997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L991-L997) `SNETPC_SERVER_INFO () : bSCHOOL_FREEPK(false)` → [`SNETPC_SERVER_INFO`](../../../symbols/e9.md#sym-e9b8c3a0b061c543324225af420008030086d814)
- [L1005–1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1005-L1011) `SNETPC_SERVER_BRIGHTEVENT_INFO () : bBRIGHTEVENT(false)` → [`SNETPC_SERVER_BRIGHTEVENT_INFO`](../../../symbols/f6.md#sym-f6eccab2a2a36deb0fbe1557ca4e2a5a01e60ad6)
- [L1019–1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1019-L1025) `SNETPC_SERVER_CLUB_BATTLE_INFO () : bClubBattle(false)` → [`SNETPC_SERVER_CLUB_BATTLE_INFO`](../../../symbols/b6.md#sym-b649f917d37afe3e889d62105474db0f4622103f)
- [L1033–1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1033-L1039) `SNETPC_SERVER_CLUB_BATTLE_REMAIN_AG () : dwGaeaID(0)` → [`SNETPC_SERVER_CLUB_BATTLE_REMAIN_AG`](../../../symbols/b0.md#sym-b0343c4bb6863fe3ea97f198c4acf56ccf0ea1c6)
- [L1048–1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1048-L1054) `SNETPC_SERVER_CLUB_DEATHMATCH_INFO () : bClubDeathMatch(false)` → [`SNETPC_SERVER_CLUB_DEATHMATCH_INFO`](../../../symbols/4f.md#sym-4f10eb8742448dd98e8ec295aea0536d39454586)
- [L1062–1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1062-L1068) `SNETPC_SERVER_CLUB_DEATHMATCH_REMAIN_AG () : dwGaeaID(0)` → [`SNETPC_SERVER_CLUB_DEATHMATCH_REMAIN_AG`](../../../symbols/e5.md#sym-e5bf955685c6a66a28d432b8949dcf4e7633e674)
- [L1076–1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1076-L1082) `SNETPC_SCHOOLFREEPK_FLD () : bSCHOOL_FREEPK(false)` → [`SNETPC_SCHOOLFREEPK_FLD`](../../../symbols/e8.md#sym-e8f195eecef0c55d481e15bb024269db0410ec3d)
- [L1096–1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1096-L1104) `SNETPC_SAVECHARPOSRST_FROMDB () : emFB(EMSAVECHARPOS_FB_FAIL) , dwCharID(0) , dwFieldServer(0)` → [`SNETPC_SAVECHARPOSRST_FROMDB`](../../../symbols/57.md#sym-574bf8690a0ab3e700a86eee4d5a11c31dcaceee)
- [L1112–1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1112-L1118) `SNETPC_MARKETCHECK () : dwGaeaID(0)` → [`SNETPC_MARKETCHECK`](../../../symbols/e0.md#sym-e03a14fc8fd2a136cb008e37ae6dfb59c1b7014c)
- [L1127–1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1127-L1132) `SNETLOBBY_ITEMFOOD ()` → [`SNETLOBBY_ITEMFOOD`](../../../symbols/3c.md#sym-3c743b1de8eaa607d72a6d97ed9451704d5a10fc)
- [L1143–1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1143-L1149) `SNETLOBBY_ACTIVITY_PROG () : dwNum(0)` → [`SNETLOBBY_ACTIVITY_PROG`](../../../symbols/e3.md#sym-e31c2c70a82ddbbaec10f85896a04f3be07ce3b9)
- [L1151–1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1151-L1160) `BOOL ADD ( const SACTIVITY_CHAR_DATA &sActivity_Data )` → [`ADD`](../../../symbols/f9.md#sym-f9460492306d4b99cd31848c3a99a26a7e978d96)
- [L1171–1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1171-L1177) `SNETLOBBY_ACTIVITY_DONE () : dwNum(0)` → [`SNETLOBBY_ACTIVITY_DONE`](../../../symbols/f9.md#sym-f9ddb851ed62f4b77ed6f78e963f98f54a29ce85)
- [L1179–1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1179-L1188) `BOOL ADD ( const SACTIVITY_CHAR_DATA &sActivity_Data )` → [`ADD`](../../../symbols/f9.md#sym-f9460492306d4b99cd31848c3a99a26a7e978d96)
- [L1194–1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1194-L1199) `SNETPC_REQ_DEATHTIMER_AG ()` → [`SNETPC_REQ_DEATHTIMER_AG`](../../../symbols/cb.md#sym-cb752f5a2b253aed106a8a16bd7b2bd0a99ee028)
- [L1205–1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1205-L1210) `SNETPC_REQ_DEATHTIMER_FB_AG ()` → [`SNETPC_REQ_DEATHTIMER_FB_AG`](../../../symbols/1c.md#sym-1cefdc55ea8f1b4ebc18ac06366525bba469ce4b)


### SFRIEND — [L60–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L60-L68)

`SFRIEND () : nCharID(0) , nCharFlag(EMFRIEND_OFF) , bONLINE(false) , nCHANNEL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L66) **call_expression** `memset(szCharName, 0, sizeof(szCharName))`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L66) **sizeof_expression** `sizeof(szCharName)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L67) **call_expression** `memset(szPhoneNumber, 0, sizeof(szPhoneNumber))`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L67) **sizeof_expression** `sizeof(szPhoneNumber)`


### IsVALID — [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L70)

`bool IsVALID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L70) **binary_expression** `nCharFlag==EMFRIEND_VALID`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L70) **return_statement** `return nCharFlag==EMFRIEND_VALID;`


### IsBLOCK — [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L71)

`bool IsBLOCK()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L71) **binary_expression** `nCharFlag==EMFRIEND_BLOCK`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L71) **return_statement** `return nCharFlag==EMFRIEND_BLOCK;`


### IsOFF — [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L72)

`bool IsOFF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L72) **binary_expression** `nCharFlag==EMFRIEND_OFF`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L72) **return_statement** `return nCharFlag==EMFRIEND_OFF;`


### IsBETRAY — [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L73)

`bool IsBETRAY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L73) **binary_expression** `nCharFlag==EMFRIEND_BETRAY`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L73) **return_statement** `return nCharFlag==EMFRIEND_BETRAY;`


### GLCHARAG_DATA — [L132–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L132-L169)

`GLCHARAG_DATA () : m_dwUserID(0), m_dwUserLvl(0), m_tPREMIUM(0), m_tCHATBLOCK(0), m_dwServerID(0), m_dwCharID(0), m_emClass(GLCC_BRAWLER_M), m_wSchool(0), m_dwGuild(CLUB_NULL), m_tSECEDE(0), m_nBright(0), m_bUseArmSub(FALSE), m_dwStartGate(0), m_vStartPos(0,0,0), m_sSaveMapID(NATIVEID_NULL()), m_vSavePos(0,0,0), m_dwThaiCCafeClass(0), m_nMyCCafeClass(0), m_bTracingUser(FALSE), /*pvp capture the flag, Juver, 2018/01/29 */ m_wCaptureTheFlagTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L153) **call_expression** `NATIVEID_NULL()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L165) **call_expression** `memset(m_szName, 0, sizeof(m_szName))`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L165) **sizeof_expression** `sizeof(m_szName)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L166) **call_expression** `memset(m_szPhoneNumber, 0, sizeof(m_szPhoneNumber))`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L166) **sizeof_expression** `sizeof(m_szPhoneNumber)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L167) **call_expression** `memset(m_szUserName, 0, sizeof(m_szUserName))`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L167) **sizeof_expression** `sizeof(m_szUserName)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L168) **call_expression** `memset(m_szIp, 0, sizeof(m_szIp))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L168) **sizeof_expression** `sizeof(m_szIp)`


### SNETJOIN2AGENTSERVER — [L191–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L191-L198)

`SNETJOIN2AGENTSERVER () : m_dwClientID(0), m_pCharAgData(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L195) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L195) **sizeof_expression** `sizeof(*this)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L196) **assignment_expression** `nmg.nType = NET_MSG_AGENT_REQ_JOIN`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L197) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L197) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETJOIN2FIELDSERVER — [L228–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L228-L235)

`SNETJOIN2FIELDSERVER () : m_dwClientID(0), m_pCharData(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L232) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L232) **sizeof_expression** `sizeof(*this)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L233) **assignment_expression** `nmg.nType = NET_MSG_FIELD_REQ_JOIN`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L234) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L234) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_REQ_GAME_JOIN — [L242–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L242-L247)

`SNETLOBBY_REQ_GAME_JOIN ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L244) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L244) **sizeof_expression** `sizeof(*this)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L245) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_REQ_GAME_JOIN`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L246) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L246) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_CHARINFO — [L257–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L257-L262)

`SNETLOBBY_CHARINFO ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L259) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L259) **sizeof_expression** `sizeof(*this)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L260) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_SEL`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L261) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L261) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_CHARJOIN — [L311–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L311-L346)

`SNETLOBBY_CHARJOIN () : dwClientID(0), dwGaeaID(0), wSKILLQUICK_ACT(0), dwNumInvenItems(0), dwNumVNInvenItems(0), dwNumSkill(0), dwNumQuestProc(0), dwNumQuestEnd(0), dwChargeItem(0), dwItemCoolTime(0), /*activity system, Juver, 2017/10/30 */ dwNumActivityProg(0), dwNumActivityDone(0), bBIGHEAD(false), bBIGHAND(false), sStartMapID(false), dwStartGate(0), sLastCallMapID(false), vLastCallPos(0,0,0), bTracingChar(FALSE), dwThaiCCafeClass(0), nMyCCafeClass(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L342) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L342) **sizeof_expression** `sizeof(*this)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L343) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_JOIN`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L344) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L344) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L345) **binary_expression** `USR_ID_LENGTH+1`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L345) **binary_expression** `sizeof( char ) * ( USR_ID_LENGTH+1)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L345) **call_expression** `memset ( szUserID, 0, sizeof( char ) * ( USR_ID_LENGTH+1) )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L345) **sizeof_expression** `sizeof( char )`


### SNETLOBBY_CHARPUTON — [L356–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L356-L361)

`SNETLOBBY_CHARPUTON ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L358) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L358) **sizeof_expression** `sizeof(*this)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L359) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_PUTON`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L360) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L360) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETENTRY_FAILED — [L369–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L369-L374)

`SNETENTRY_FAILED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L371) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L371) **sizeof_expression** `sizeof(*this)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L372) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ETNRY_FAILED`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L373) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L373) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLIMITTIME_OVER — [L382–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L382-L388)

`SNETLIMITTIME_OVER () : nRemainTime( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L385) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L385) **sizeof_expression** `sizeof(*this)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L386) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_LIMITTIME_OVER`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L387) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L387) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_CHARPUTON_EX — [L399–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L399-L405)

`SNETLOBBY_CHARPUTON_EX () : nSlot ( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L402) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L402) **sizeof_expression** `sizeof(*this)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L403) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_PUTON_EX`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L404) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L404) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_CHARSKILL — [L415–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L415-L421)

`SNETLOBBY_CHARSKILL () : wNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L418) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L418) **sizeof_expression** `sizeof(*this)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L419) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_SKILL`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L420) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L420) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### ADD — [L423–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L423-L432)

`BOOL ADD ( const SCHARSKILL &sSkill )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L425) **binary_expression** `wNum == EMGLMSG_SKILLMAX`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L425) **if_statement** `if ( wNum == EMGLMSG_SKILLMAX )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L425) **return_statement** `return FALSE;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L427) **assignment_expression** `sSKILL[wNum] = sSkill`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L428) **update_expression** `wNum++`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L430) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(SCHARSKILL) * ( EMGLMSG_SKILLMAX - wNum )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L430) **binary_expression** `EMGLMSG_SKILLMAX - wNum`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L430) **binary_expression** `sizeof(*this) - sizeof(SCHARSKILL) * ( EMGLMSG_SKILLMAX - wNum )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L430) **binary_expression** `sizeof(SCHARSKILL) * ( EMGLMSG_SKILLMAX - wNum )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L430) **sizeof_expression** `sizeof(*this)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L430) **sizeof_expression** `sizeof(SCHARSKILL)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L431) **return_statement** `return TRUE;`


### SNETLOBBY_INVENITEM — [L441–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L441-L446)

`SNETLOBBY_INVENITEM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L443) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L443) **sizeof_expression** `sizeof(*this)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L444) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_ITEM`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L445) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L445) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_VIETNAM_INVENITEM — [L455–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L455-L460)

`SNETLOBBY_VIETNAM_INVENITEM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L457) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L457) **sizeof_expression** `sizeof(*this)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L458) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_VIETNAM_ITEM`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L459) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L459) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_QUEST_PROG — [L473–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L473-L479)

`SNETLOBBY_QUEST_PROG () : dwLengthStream(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L476) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L476) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L476) **sizeof_expression** `sizeof(DWORD)`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L476) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L477) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_QUEST_PROG`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L478) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L478) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SETSTREAM — [L481–492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L481-L492)

`bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L483) **binary_expression** `EMSIZE_MAX <= dwLength`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L483) **if_statement** `if ( EMSIZE_MAX <= dwLength )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L483) **return_statement** `return false;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L485) **assignment_expression** `dwLengthStream = dwLength`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L486) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L486) **call_expression** `memcpy ( arraySTREAM, pSTream, sizeof(BYTE)*dwLengthStream )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L486) **sizeof_expression** `sizeof(BYTE)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L488) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L488) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L488) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L488) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L488) **sizeof_expression** `sizeof(BYTE)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L488) **sizeof_expression** `sizeof(DWORD)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L488) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L489) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L489) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L491) **return_statement** `return true;`


### SNETLOBBY_QUEST_END — [L505–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L505-L511)

`SNETLOBBY_QUEST_END () : dwLengthStream(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L508) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L508) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L508) **sizeof_expression** `sizeof(DWORD)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L508) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L509) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_QUEST_END`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L510) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L510) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SETSTREAM — [L513–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L513-L524)

`bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L515) **binary_expression** `EMSIZE_MAX <= dwLength`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L515) **if_statement** `if ( EMSIZE_MAX <= dwLength )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L515) **return_statement** `return false;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L517) **assignment_expression** `dwLengthStream = dwLength`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L518) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L518) **call_expression** `memcpy ( arraySTREAM, pSTream, sizeof(BYTE)*dwLengthStream )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L518) **sizeof_expression** `sizeof(BYTE)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L520) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L520) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L520) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L520) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L520) **sizeof_expression** `sizeof(BYTE)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L520) **sizeof_expression** `sizeof(DWORD)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L520) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L521) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L521) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L523) **return_statement** `return true;`


### SNETLOBBY_CHARGE_ITEM — [L534–541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L534-L541)

`SNETLOBBY_CHARGE_ITEM () : nidITEM(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L537) **assignment_expression** `nmg.dwSize = sizeof(SNETLOBBY_CHARGE_ITEM)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L537) **sizeof_expression** `sizeof(SNETLOBBY_CHARGE_ITEM)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L538) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHARGE_ITEM`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L539) **binary_expression** `PURKEY_LENGTH+1`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L539) **binary_expression** `sizeof(char) * (PURKEY_LENGTH+1)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L539) **call_expression** `memset(szPurKey, 0, sizeof(char) * (PURKEY_LENGTH+1))`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L539) **sizeof_expression** `sizeof(char)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L540) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L540) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_ITEM_COOLTIME — [L552–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L552-L559)

`SNETLOBBY_ITEM_COOLTIME () : dwNum(0) , emCoolType( EMCOOL_ITEMID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L556) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L556) **sizeof_expression** `sizeof(*this)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L557) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_ITEM_COOLTIME`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L558) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L558) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### ADD — [L561–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L561-L570)

`BOOL ADD ( const ITEM_COOLTIME &sCoolTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L563) **binary_expression** `dwNum == EMGLMSG_COOLTIMEMAX`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L563) **if_statement** `if ( dwNum == EMGLMSG_COOLTIMEMAX )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L563) **return_statement** `return FALSE;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L565) **assignment_expression** `sItemCoolTime[dwNum] = sCoolTime`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L566) **update_expression** `dwNum++`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L568) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(ITEM_COOLTIME) * ( EMGLMSG_COOLTIMEMAX - dwNum )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L568) **binary_expression** `EMGLMSG_COOLTIMEMAX - dwNum`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L568) **binary_expression** `sizeof(*this) - sizeof(ITEM_COOLTIME) * ( EMGLMSG_COOLTIMEMAX - dwNum )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L568) **binary_expression** `sizeof(ITEM_COOLTIME) * ( EMGLMSG_COOLTIMEMAX - dwNum )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L568) **sizeof_expression** `sizeof(*this)`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L568) **sizeof_expression** `sizeof(ITEM_COOLTIME)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L569) **return_statement** `return TRUE;`


### SNETLOBBY_CHARJOIN_FB — [L578–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L578-L584)

`SNETLOBBY_CHARJOIN_FB () : emCharJoinFB(EMCJOIN_FB_NOWLOGIN)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L581) **assignment_expression** `nmg.dwSize = sizeof(SNETLOBBY_CHARJOIN_FB)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L581) **sizeof_expression** `sizeof(SNETLOBBY_CHARJOIN_FB)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L582) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHAR_JOIN_FB`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L583) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L583) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETLOBBY_CHARJOIN_CHINA_ERROR — [L591–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L591-L596)

`SNETLOBBY_CHARJOIN_CHINA_ERROR ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L593) **assignment_expression** `nmg.dwSize = sizeof(SNETLOBBY_CHARJOIN_CHINA_ERROR)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L593) **sizeof_expression** `sizeof(SNETLOBBY_CHARJOIN_CHINA_ERROR)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L594) **assignment_expression** `nmg.nType = NET_MSG_LOBBY_CHINA_ERROR`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L595) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L595) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_FIELDSVR_CHARCHK — [L610–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L610-L621)

`SNETPC_FIELDSVR_CHARCHK () : dwGaeaID(0) , dwClientID(0) , dwUserID(0) , dwCharID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L617) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_FIELDSVR_CHARCHK)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L617) **sizeof_expression** `sizeof(SNETPC_FIELDSVR_CHARCHK)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L618) **assignment_expression** `nmg.nType = NET_MSG_FIELDSVR_CHARCHK`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L619) **binary_expression** `CHR_ID_LENGTH+1`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L619) **binary_expression** `sizeof(CHAR) * (CHR_ID_LENGTH+1)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L619) **call_expression** `memset(szName, 0, sizeof(CHAR) * (CHR_ID_LENGTH+1))`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L619) **sizeof_expression** `sizeof(CHAR)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L620) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L620) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_FIELDSVR_CHARCHK_FB — [L636–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L636-L646)

`SNETPC_FIELDSVR_CHARCHK_FB () : dwGaeaID(0) , nChannel(0) , dwFIELDID(0) , bExist(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L642) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_FIELDSVR_CHARCHK_FB)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L642) **sizeof_expression** `sizeof(SNETPC_FIELDSVR_CHARCHK_FB)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L643) **assignment_expression** `nmg.nType = NET_MSG_FIELDSVR_CHARCHK_FB`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L644) **binary_expression** `CHR_ID_LENGTH+1`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L644) **binary_expression** `sizeof(CHAR) * (CHR_ID_LENGTH+1)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L644) **call_expression** `memset(szName, 0, sizeof(CHAR) * (CHR_ID_LENGTH+1))`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L644) **sizeof_expression** `sizeof(CHAR)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L645) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L645) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_FIELDSVR_OUT — [L654–659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L654-L659)

`SNETPC_FIELDSVR_OUT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L656) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_FIELDSVR_OUT)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L656) **sizeof_expression** `sizeof(SNETPC_FIELDSVR_OUT)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L657) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FIELDSVR_OUT`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L658) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L658) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_FIELDSVR_OUT_FB — [L667–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L667-L672)

`SNETPC_FIELDSVR_OUT_FB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L669) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_FIELDSVR_OUT_FB)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L669) **sizeof_expression** `sizeof(SNETPC_FIELDSVR_OUT_FB)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L670) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FIELDSVR_OUT_FB`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L671) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L671) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REBIRTH_OUT — [L680–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L680-L685)

`SNETPC_REBIRTH_OUT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L682) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REBIRTH_OUT)`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L682) **sizeof_expression** `sizeof(SNETPC_REBIRTH_OUT)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L683) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REBIRTH_OUT`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L684) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L684) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REBIRTH_OUT_FB — [L693–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L693-L698)

`SNETPC_REBIRTH_OUT_FB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L695) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REBIRTH_OUT_FB)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L695) **sizeof_expression** `sizeof(SNETPC_REBIRTH_OUT_FB)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L696) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REBIRTH_OUT_FB`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L697) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L697) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETREQ_GATEOUT_REQ — [L707–713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L707-L713)

`SNETREQ_GATEOUT_REQ () : dwGateID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L710) **assignment_expression** `nmg.dwSize = sizeof(SNETREQ_GATEOUT_REQ)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L710) **sizeof_expression** `sizeof(SNETREQ_GATEOUT_REQ)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L711) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_GATEOUT_REQ`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L712) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L712) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETREQ_GATEOUT — [L722–729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L722-L729)

`SNETREQ_GATEOUT () : dwGateID(0) , dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L726) **assignment_expression** `nmg.dwSize = sizeof(SNETREQ_GATEOUT)`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L726) **sizeof_expression** `sizeof(SNETREQ_GATEOUT)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L727) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_GATEOUT`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L728) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L728) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETREQ_GATEOUT_FB — [L741–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L741-L749)

`SNETREQ_GATEOUT_FB () : emFB(EMCHAR_GATEOUT_OK) , sMapID(0,0) , vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L746) **assignment_expression** `nmg.dwSize = sizeof(SNETREQ_GATEOUT_FB)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L746) **sizeof_expression** `sizeof(SNETREQ_GATEOUT_FB)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L747) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_GATEOUT_FB`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L748) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L748) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETREQ_LANDIN — [L756–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L756-L761)

`SNETREQ_LANDIN ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L758) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L758) **sizeof_expression** `sizeof(*this)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L759) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_LANDIN`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L760) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L760) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETREQ_READY — [L768–773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L768-L773)

`SNETREQ_READY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L770) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L770) **sizeof_expression** `sizeof(*this)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L771) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_READY`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L772) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L772) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_REBIRTH — [L784–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L784-L790)

`SNETPC_REQ_REBIRTH () : bRegenEntryFailed(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L787) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L787) **sizeof_expression** `sizeof(*this)`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L788) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_REBIRTH`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L789) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L789) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_REBIRTH_FB — [L806–816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L806-L816)

`SNETPC_REQ_REBIRTH_FB () : vPos(0,0,0), wNowHP(0), wNowMP(0), wNowSP(0), bRegenEntryFailed(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L813) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L813) **sizeof_expression** `sizeof(*this)`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L814) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_REBIRTH_FB`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L815) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L815) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_RECALL_AG — [L827–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L827-L835)

`SNETPC_REQ_RECALL_AG () : sMAPID(false), dwGATEID(UINT_MAX), vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L832) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L832) **sizeof_expression** `sizeof(*this)`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L833) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_RECALL_AG`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L834) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L834) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_RECALL_FB — [L846–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L846-L854)

`SNETPC_REQ_RECALL_FB () : emFB(EMREQ_RECALL_FB_OK), sMAPID(false), vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L851) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L851) **sizeof_expression** `sizeof(*this)`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L852) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_RECALL_FB`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L853) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L853) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_MUST_LEAVE_MAP_AG — [L865–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L865-L873)

`SNETPC_REQ_MUST_LEAVE_MAP_AG () : sMAPID(false), dwGATEID(UINT_MAX), vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L870) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L870) **sizeof_expression** `sizeof(*this)`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L871) **assignment_expression** `nmg.nType = NET_MSG_REQ_MUST_LEAVE_MAP_AG`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L872) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L872) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_MUST_LEAVE_MAP_FB — [L884–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L884-L892)

`SNETPC_REQ_MUST_LEAVE_MAP_FB () : emFB(EMREQ_MUST_LEAVE_MAP_FB_FAIL), sMAPID(false), vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L889) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L889) **sizeof_expression** `sizeof(*this)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L890) **assignment_expression** `nmg.nType = NET_MSG_REQ_MUST_LEAVE_MAP_FB`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L891) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L891) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_MUST_LEAVE_MAP — [L901–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L901-L908)

`SNETPC_REQ_MUST_LEAVE_MAP () : sMAPID(false), dwGATEID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L905) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L905) **sizeof_expression** `sizeof(*this)`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L906) **assignment_expression** `nmg.nType = NET_MSG_REQ_MUST_LEAVE_MAP`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L907) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L907) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_TELEPORT_AG — [L918–925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L918-L925)

`SNETPC_REQ_TELEPORT_AG () : sMAPID(false), vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L922) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L922) **sizeof_expression** `sizeof(*this)`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L923) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_TELEPORT_AG`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L924) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L924) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_REQ_TELEPORT_FB — [L936–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L936-L944)

`SNETPC_REQ_TELEPORT_FB () : emFB(EMREQ_TELEPORT_FB_OK), sMAPID(false), vPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L941) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L941) **sizeof_expression** `sizeof(*this)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L942) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_TELEPORT_FB`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L943) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L943) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_LAND_INFO — [L966–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L966-L983)

`SNETPC_LAND_INFO () : bClubBattle(false) , bClubBattleHall(false) , bPK(false) , bClubDeathMatch(false) , bClubDeathMatchHall(false) , dwGuidClub(CLUB_NULL) , dwGuidClubMarkVer(0) , fCommission(0.0f) , bPVPTyranny(false) /*pvp tyranny, Juver, 2017/08/25 */ , bPVPSchoolWars(false) /*school wars, Juver, 2018/01/19 */ , bPVPCaptureTheFlag(false) /*pvp capture the flag, Juver, 2018/01/31 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L979) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_LAND_INFO)`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L979) **sizeof_expression** `sizeof(SNETPC_LAND_INFO)`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L980) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_LAND_INFO`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L981) **binary_expression** `sizeof(char) * (CHAR_SZNAME)`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L981) **call_expression** `memset(szGuidClubName, 0, sizeof(char) * (CHAR_SZNAME))`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L981) **sizeof_expression** `sizeof(char)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L982) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L982) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_SERVER_INFO — [L991–997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L991-L997)

`SNETPC_SERVER_INFO () : bSCHOOL_FREEPK(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L994) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_SERVER_INFO)`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L994) **sizeof_expression** `sizeof(SNETPC_SERVER_INFO)`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L995) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SERVER_INFO`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L996) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L996) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_SERVER_BRIGHTEVENT_INFO — [L1005–1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1005-L1011)

`SNETPC_SERVER_BRIGHTEVENT_INFO () : bBRIGHTEVENT(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1008) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1008) **sizeof_expression** `sizeof(*this)`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1009) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SERVER_BRIGHTEVENT_INFO`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1010) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1010) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_SERVER_CLUB_BATTLE_INFO — [L1019–1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1019-L1025)

`SNETPC_SERVER_CLUB_BATTLE_INFO () : bClubBattle(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1022) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1022) **sizeof_expression** `sizeof(*this)`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1023) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SERVER_CLUB_BATTLE_INFO`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1024) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1024) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_SERVER_CLUB_BATTLE_REMAIN_AG — [L1033–1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1033-L1039)

`SNETPC_SERVER_CLUB_BATTLE_REMAIN_AG () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1036) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1036) **sizeof_expression** `sizeof(*this)`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1037) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SERVER_CLUB_BATTLE_REMAIN_AG`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1038) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1038) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_SERVER_CLUB_DEATHMATCH_INFO — [L1048–1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1048-L1054)

`SNETPC_SERVER_CLUB_DEATHMATCH_INFO () : bClubDeathMatch(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1051) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1051) **sizeof_expression** `sizeof(*this)`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1052) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SERVER_CLUB_DEATHMATCH_INFO`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1053) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1053) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPC_SERVER_CLUB_DEATHMATCH_REMAIN_AG — [L1062–1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1062-L1068)

`SNETPC_SERVER_CLUB_DEATHMATCH_REMAIN_AG () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1065) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1065) **sizeof_expression** `sizeof(*this)`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1066) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SERVER_CLUB_DEATHMATCH_REMAIN_AG`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCharJoinMsg.h#L1067) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
