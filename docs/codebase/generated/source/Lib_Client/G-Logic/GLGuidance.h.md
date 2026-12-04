# RanSource/Lib_Client/G-Logic/GLGuidance.h

Source: [RanSource/Lib_Client/G-Logic/GLGuidance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h)

- Encoding: `cp949`; lines: 260
- Parsed function definitions: 10; syntax errors: 1
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L2) `vector` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L4) `GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)

## Types, fields, declarations, enumerators and macros
- [L7–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L7-L20) **struct_specifier** `GLGUID_DB`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L9) **field_declaration** `DWORD m_dwID;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L10) **field_declaration** `DWORD m_dwCLUBID;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L11) **field_declaration** `float m_fCommissionPer;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L22) **type_definition** `typedef std::vector<GLGUID_DB> VECGUID_DB;`
- [L24–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L24-L34) **struct_specifier** `SBATTLE_TIME`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L26) **field_declaration** `DWORD dwWeekDay;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L27) **field_declaration** `DWORD dwStartTime;`
- [L36–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L36-L48) **struct_specifier** `SAWARD_MOB`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L38) **field_declaration** `SNATIVEID nidGenMob;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L39) **field_declaration** `WORD wGenPosX;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L40) **field_declaration** `WORD wGenPosY;`
- [L50–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L50-L154) **class_specifier** `GLGuidance`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L55) **enumerator** `MAX_TIME = 4`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L56) **enumerator** `MAX_MAP_LOCK = 4`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L60) **field_declaration** `DWORD m_dwID;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L61) **field_declaration** `std::string m_strName;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L62) **field_declaration** `std::vector<DWORD> m_vecMaps;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L64) **field_declaration** `DWORD m_dwClubMap;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L65) **field_declaration** `DWORD m_dwCLubMapGate;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L66) **field_declaration** `DWORD m_dwClubHallMap;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L68) **field_declaration** `float m_fItemDropRate;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L69) **field_declaration** `float m_fDefaultCommissionPer;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L71) **field_declaration** `DWORD m_dwGuidanceClub;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L72) **field_declaration** `float m_fCommissionPercent;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L74) **field_declaration** `DWORD m_dwBattleTime;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L75) **field_declaration** `SBATTLE_TIME m_sTIME[MAX_TIME];`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L77) **field_declaration** `DWORD m_dwMapLock[MAX_MAP_LOCK];`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L79) **field_declaration** `std::vector<SAWARD_MOB> m_vecAwardMob;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L81) **field_declaration** `bool m_bNewCommission;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L82) **field_declaration** `float m_fCommissionTimer;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L83) **field_declaration** `float m_fNewCommissionPercent;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L85) **field_declaration** `bool m_bNotifyOneHour;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L86) **field_declaration** `bool m_bNotifyHalfHour;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L87) **field_declaration** `bool m_bNotify10MinHour;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L89) **field_declaration** `bool m_bBattle;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L90) **field_declaration** `DWORD m_dwBattleOrder;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L91) **field_declaration** `DWORD m_dwLastBattleDay;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L92) **field_declaration** `float m_fBattleTimer;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L94) **field_declaration** `DWORD m_dwCERTIFY_CHARID;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L95) **field_declaration** `DWORD m_dwCERTIFY_NPCID;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L96) **field_declaration** `float m_fCERTIFY_TIMER;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L97) **field_declaration** `D3DXVECTOR3 m_vCERTIFY_POS;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L99) **field_declaration** `bool m_bBattleEndCheck;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L100) **field_declaration** `float m_fCHECK_TIMER;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L101) **field_declaration** `float m_fCHECK_TIME;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L104) **declaration** `GLGuidance ();`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L111) **field_declaration** `GLGuidance& operator= ( const GLGuidance& value );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L119) **field_declaration** `bool Load ( std::string strFile );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L125) **field_declaration** `bool IsNewCommission ();`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L126) **field_declaration** `bool IsGuidClub ( DWORD dwClubID );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L129) **field_declaration** `bool IsBattle ();`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L130) **field_declaration** `DWORD IsBattleWeekDay ( int nDayOfWeek, int nDay );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L133) **field_declaration** `bool IsBattleHour ( DWORD dwORDER, int nHour );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L137) **field_declaration** `void UpdateBattleDay ( int nDay );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L139) **field_declaration** `void UpdateNotifyBattle ( DWORD dwORDER, int nHour, int nMinute );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L140) **field_declaration** `void UpdateCommission ( float fElaps );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L142) **field_declaration** `void CheckExtraGuild ( float fElaps );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L146) **field_declaration** `void DoBattleStart ( DWORD dwORDER, int nDay );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L147) **field_declaration** `void DoBattleEnd();`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L149) **field_declaration** `void DoCertifyEnd();`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L152) **field_declaration** `bool ChangeGuidClub ( DWORD dwClubID );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L153) **field_declaration** `bool ChangeCommission ( float fRate );`
- [L156–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L156-L182) **class_specifier** `GLGuidanceMan`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L159) **type_definition** `typedef std::vector<GLGuidance> GUIDANCE_VEC;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L160) **type_definition** `typedef GUIDANCE_VEC::iterator GUIDANCE_VEC_ITER;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L161) **type_definition** `typedef std::pair<GUIDANCE_VEC_ITER,GUIDANCE_VEC_ITER> GUIDANCE_VEC_PAIR;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L164) **field_declaration** `std::vector<GLGuidance> m_vecGuidance;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L167) **field_declaration** `bool Load ( std::vector<std::string> &vecFiles );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L168) **field_declaration** `bool SetState ( VECGUID_DB &vecGUID );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L171) **field_declaration** `GLGuidance* Find ( DWORD dwID );`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L172) **field_declaration** `bool IsBattle ();`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L173) **field_declaration** `bool IsCheckExtraGuild ();`
- [L184–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L184-L215) **class_specifier** `GLGuidanceAgentMan`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L187) **field_declaration** `float m_fRemainTimer, m_fTimer;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L190) **field_declaration** `bool ChangeGuidClub ( DWORD dwID, DWORD dwClubID );`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L191) **field_declaration** `bool ChangeCommission ( DWORD dwID, float fRate );`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L194) **field_declaration** `GLGuidance* FindByClubID ( DWORD dwClubID );`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L197) **field_declaration** `bool SetMapState ();`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L200) **field_declaration** `DWORD GetGuidID ( DWORD dwClubID );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L204) **field_declaration** `bool FrameMove ( float fElapsedAppTime );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L214) **field_declaration** `static GLGuidanceAgentMan& GetInstance();`
- [L217–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L217-L224) **enum_specifier** `EMCHECKCERTIFY`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L219) **enumerator** `EMCHECKCERTIFY_FAIL = 0`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L220) **enumerator** `EMCHECKCERTIFY_OK = 1`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L221) **enumerator** `EMCHECKCERTIFY_DOING = 2`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L222) **enumerator** `EMCHECKCERTIFY_OTHERDOING = 3`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L223) **enumerator** `EMCHECKCERTIFY_NOTBATTLE = 4`
- [L226–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L226-L260) **class_specifier** `GLGuidanceFieldMan`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L231) **field_declaration** `bool SetMapState ();`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L234) **field_declaration** `bool BeginBattle ( DWORD dwID );`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L235) **field_declaration** `bool EndBattle ( DWORD dwID );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L238) **field_declaration** `bool ChangeGuidClub ( DWORD dwID, DWORD dwClubID );`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L239) **field_declaration** `bool ChangeCommission ( DWORD dwID, float fRate );`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L241) **field_declaration** `bool DoCertify ( DWORD dwID, DWORD dwCHARID, DWORD dwNPCID, const D3DXVECTOR3 &vPOS );`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L244) **field_declaration** `DWORD GetGuidID ( DWORD dwClubID );`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L245) **field_declaration** `EMCHECKCERTIFY CheckCertify ( DWORD dwID, DWORD dwCHARID );`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L246) **field_declaration** `const std::string GetName ( DWORD dwID );`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L248) **field_declaration** `void CheckExtraGuild ( float fElaps );`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L251) **field_declaration** `bool FrameMove ( float fElaps );`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L259) **field_declaration** `static GLGuidanceFieldMan& GetInstance();`

## Function list
- [L13–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L13-L19) `GLGUID_DB () : m_dwID(UINT_MAX), m_dwCLUBID(CLUB_NULL), m_fCommissionPer(0)` → [`GLGUID_DB`](../../../symbols/57.md#sym-57d6f1ef7663b0af823c55c54f6e9258eb34fc1c)
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L29-L33) `SBATTLE_TIME () : dwWeekDay(0), dwStartTime(0)` → [`SBATTLE_TIME`](../../../symbols/d5.md#sym-d52751d2f0113b2aac4c684de82dbfbb1aed60b0)
- [L42–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L42-L47) `SAWARD_MOB() : nidGenMob(0,0), wGenPosX(0), wGenPosY(0)` → [`SAWARD_MOB`](../../../symbols/d4.md#sym-d473282fd124f738cdcef1ecffe4f7a6e808bd8e)
- [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L106-L109) `GLGuidance ( const GLGuidance &value )` → [`GLGuidance`](../../../symbols/91.md#sym-9105a88f52e6a5bf3cc3098c6218f7f88e68c012)
- [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L113-L116) `bool operator < ( const GLGuidance& sGuidance )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L122) `bool IsCertify()` → [`IsCertify`](../../../symbols/01.md#sym-01b64eb3667a084187640637e7dbd81ea52e7ee1)
- [L176–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L176-L178) `GLGuidanceMan ()` → [`GLGuidanceMan`](../../../symbols/8c.md#sym-8cf6e9e229a9a500fcdeda432b3d37711338829d)
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L201) `DWORD GetRemainTime ()` → [`GetRemainTime`](../../../symbols/d6.md#sym-d67a60addd741b2d9a4555be23ce88b5a4d99fb9)
- [L207–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L207-L211) `GLGuidanceAgentMan () : m_fRemainTimer(0) , m_fTimer(0)` → [`GLGuidanceAgentMan`](../../../symbols/07.md#sym-07ef9c5297ea341e8635d3fdf48cba8e3e73c048)
- [L254–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L254-L256) `GLGuidanceFieldMan ()` → [`GLGuidanceFieldMan`](../../../symbols/14.md#sym-145977710e74d42c2c916412eb952178621bf510)

### GLGUID_DB — [L13–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L13-L19)

`GLGUID_DB () : m_dwID(UINT_MAX), m_dwCLUBID(CLUB_NULL), m_fCommissionPer(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SBATTLE_TIME — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L29-L33)

`SBATTLE_TIME () : dwWeekDay(0), dwStartTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SAWARD_MOB — [L42–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L42-L47)

`SAWARD_MOB() : nidGenMob(0,0), wGenPosX(0), wGenPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLGuidance — [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L106-L109)

`GLGuidance ( const GLGuidance &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L113-L116)

`bool operator < ( const GLGuidance& sGuidance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L115) **binary_expression** `m_dwID < sGuidance.m_dwID`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L115) **return_statement** `return m_dwID < sGuidance.m_dwID;`

### IsCertify — [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L122)

`bool IsCertify()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L122) **binary_expression** `m_dwCERTIFY_CHARID!=0`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L122) **return_statement** `return m_dwCERTIFY_CHARID!=0;`

### GLGuidanceMan — [L176–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L176-L178)

`GLGuidanceMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetRemainTime — [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L201)

`DWORD GetRemainTime ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L201) **cast_expression** `(DWORD)m_fRemainTimer`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L201) **return_statement** `return (DWORD)m_fRemainTimer;`

### GLGuidanceAgentMan — [L207–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L207-L211)

`GLGuidanceAgentMan () : m_fRemainTimer(0) , m_fTimer(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLGuidanceFieldMan — [L254–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L254-L256)

`GLGuidanceFieldMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Lexical fallback (review macro or parser coverage)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L55) `MAX_TIME = 4,`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L56) `MAX_MAP_LOCK = 4,`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L171) `GLGuidance* Find ( DWORD dwID );`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L194) `GLGuidance* FindByClubID ( DWORD dwClubID );`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L219) `EMCHECKCERTIFY_FAIL = 0,`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L220) `EMCHECKCERTIFY_OK = 1,`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L221) `EMCHECKCERTIFY_DOING = 2,`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L222) `EMCHECKCERTIFY_OTHERDOING = 3,`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L223) `EMCHECKCERTIFY_NOTBATTLE = 4,`

## Parser issue locations
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h#L108) ERROR
