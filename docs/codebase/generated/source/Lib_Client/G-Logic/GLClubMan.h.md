# RanSource/Lib_Client/G-Logic/GLClubMan.h

Source: [RanSource/Lib_Client/G-Logic/GLClubMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h)

- Encoding: `cp949`; lines: 507
- Parsed function definitions: 23; syntax errors: 7
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L2) `map` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L4) `set` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L5) `./GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L7) `./GLogicData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)

## Types, fields, declarations, enumerators and macros
- [L9–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L9-L37) **struct_specifier** `GLCLUBMEMBER`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L11) **field_declaration** `DWORD dwID;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L12) **field_declaration** `bool bONLINE;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L13) **field_declaration** `int nCHANNEL;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L14) **field_declaration** `SNATIVEID nidMAP;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L15) **field_declaration** `D3DXVECTOR3 vecPOS;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L16) **field_declaration** `TCHAR m_szName[CHAR_SZNAME];`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L17) **field_declaration** `DWORD m_dwFlags;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L36) **field_declaration** `GLCLUBMEMBER& operator = ( const GLCLUBMEMBER& value );`
- [L39–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L39-L55) **struct_specifier** `GLCLUBALLIANCE`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L41) **field_declaration** `DWORD m_dwID;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L42) **field_declaration** `char m_szName[CHAR_SZNAME];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L62) **type_definition** `typedef std::map<DWORD,GLCLUBMEMBER> CLUBMEMBERS;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L63) **type_definition** `typedef CLUBMEMBERS::iterator CLUBMEMBERS_ITER;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L65) **type_definition** `typedef std::list<DWORD> CLUB_CDM_MEM;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L66) **type_definition** `typedef CLUB_CDM_MEM::iterator CLUB_CDM_MEM_ITER;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L68) **type_definition** `typedef std::set<DWORD> CLUBCONFT;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L69) **type_definition** `typedef CLUBCONFT::iterator CLUBCONFT_ITER;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L71) **type_definition** `typedef std::set<GLCLUBALLIANCE> CLUB_ALLIANCE;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L72) **type_definition** `typedef CLUB_ALLIANCE::iterator CLUB_ALLIANCE_ITER;`
- [L75–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L75-L147) **struct_specifier** `GLCLUBINFO`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L77) **field_declaration** `DWORD m_dwID;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L78) **field_declaration** `TCHAR m_szName[CHAR_SZNAME];`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L80) **field_declaration** `DWORD m_dwMasterID;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L81) **field_declaration** `TCHAR m_szMasterName[CHAR_SZNAME];`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L82) **field_declaration** `DWORD m_dwCDCertifior;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L84) **field_declaration** `DWORD m_dwRank;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L86) **field_declaration** `DWORD m_dwMarkVER;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L87) **field_declaration** `DWORD m_aryMark[EMCLUB_MARK_SX*EMCLUB_MARK_SY];`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L89) **field_declaration** `__time64_t m_tOrganize;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L90) **field_declaration** `__time64_t m_tDissolution;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L91) **field_declaration** `__time64_t m_tAuthority;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L93) **field_declaration** `__time64_t m_tAllianceSec;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L94) **field_declaration** `__time64_t m_tAllianceDis;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L96) **field_declaration** `LONGLONG m_lnIncomeMoney;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L97) **field_declaration** `LONGLONG m_lnStorageMoney;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L99) **field_declaration** `DWORD m_dwBattleWin;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L100) **field_declaration** `DWORD m_dwBattleLose;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L101) **field_declaration** `DWORD m_dwBattleDraw;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L102) **field_declaration** `__time64_t m_tLastBattle;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L104) **field_declaration** `DWORD m_dwAllianceBattleWin;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L105) **field_declaration** `DWORD m_dwAllianceBattleLose;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L106) **field_declaration** `DWORD m_dwAllianceBattleDraw;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L108) **field_declaration** `TCHAR m_szNotice[EMCLUB_NOTICE_LEN+1];`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L146) **field_declaration** `GLCLUBINFO& operator = ( const GLCLUBINFO& value );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L149) **struct_specifier** `GLCLUBBATTLE_LOBY`
- [L151–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L151-L210) **struct_specifier** `GLCLUBBATTLE`
- [L153–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L153-L162) **enum_specifier** `CLUB_BATTLE_ENUM`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L155) **enumerator** `CLUB_BATTLE_NOW = 0`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L156) **enumerator** `CLUB_BATTLE_DRAW = 1`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L157) **enumerator** `CLUB_BATTLE_ARMISTICE = 2`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L158) **enumerator** `CLUB_BATTLE_SUBMISSION = 3`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L159) **enumerator** `CLUB_BATTLE_SUBMISSION_WIN = 4`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L160) **enumerator** `CLUB_BATTLE_LOSE = 5`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L161) **enumerator** `CLUB_BATTLE_WIN = 6`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L164) **field_declaration** `DWORD m_dwCLUBID;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L165) **field_declaration** `__time64_t m_tStartTime;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L166) **field_declaration** `__time64_t m_tEndTime;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L167) **field_declaration** `WORD m_wKillPointDB;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L168) **field_declaration** `WORD m_wDeathPointDB;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L169) **field_declaration** `WORD m_wKillPoint;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L170) **field_declaration** `WORD m_wDeathPoint;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L171) **field_declaration** `WORD m_wKillPointTemp;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L172) **field_declaration** `WORD m_wDeathPointTemp;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L173) **field_declaration** `char m_szClubName[CHAR_SZNAME];`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L174) **field_declaration** `bool m_bKillUpdate;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L175) **field_declaration** `CLUB_BATTLE_ENUM m_nBattleFlag;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L176) **field_declaration** `bool m_bAlliance;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L208) **field_declaration** `GLCLUBBATTLE& operator = ( const GLCLUBBATTLE& value );`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L209) **field_declaration** `GLCLUBBATTLE& operator = ( const GLCLUBBATTLE_LOBY& value );`
- [L213–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L213-L224) **struct_specifier** `GLCLUBBATTLE_DEL`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L215) **field_declaration** `GLCLUBBATTLE m_sClubBattle;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L216) **field_declaration** `DWORD m_dwField;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L217) **field_declaration** `bool m_bIsComplated;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L226) **type_definition** `typedef std::map<DWORD,GLCLUBBATTLE> CLUB_BATTLE;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L227) **type_definition** `typedef std::map<DWORD,GLCLUBBATTLE_DEL> CLUB_BATTLE_DEL;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L228) **type_definition** `typedef CLUB_BATTLE::iterator CLUB_BATTLE_ITER;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L229) **type_definition** `typedef CLUB_BATTLE_DEL::iterator CLUB_BATTLE_DEL_ITER;`
- [L232–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L232-L265) **struct_specifier** `GLCLUBBATTLE_LOBY`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L234) **field_declaration** `DWORD m_dwCLUBID;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L235) **field_declaration** `__time64_t m_tStartTime;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L236) **field_declaration** `__time64_t m_tEndTime;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L237) **field_declaration** `WORD m_wKillPoint;`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L238) **field_declaration** `WORD m_wDeathPoint;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L239) **field_declaration** `bool m_bAlliance;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L240) **field_declaration** `char m_szClubName[CHAR_SZNAME];`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L262) **field_declaration** `GLCLUBBATTLE_LOBY& operator = ( const GLCLUBBATTLE_LOBY& value );`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L263) **field_declaration** `GLCLUBBATTLE_LOBY& operator = ( const GLCLUBBATTLE& value );`
- [L267–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L267-L454) **class_specifier** `GLCLUB`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L270) **field_declaration** `DWORD m_dwID;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L271) **field_declaration** `char m_szName[CHAR_SZNAME];`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L273) **field_declaration** `DWORD m_dwMasterID;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L274) **field_declaration** `char m_szMasterName[CHAR_SZNAME];`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L275) **field_declaration** `DWORD m_dwCDCertifior;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L277) **field_declaration** `DWORD m_dwRank;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L279) **field_declaration** `DWORD m_dwMarkVER;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L280) **field_declaration** `DWORD m_aryMark[EMCLUB_MARK_SX*EMCLUB_MARK_SY];`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L282) **field_declaration** `__time64_t m_tOrganize;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L283) **field_declaration** `__time64_t m_tDissolution;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L284) **field_declaration** `__time64_t m_tAuthority;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L286) **field_declaration** `__time64_t m_tAllianceSec;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L287) **field_declaration** `__time64_t m_tAllianceDis;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L289) **field_declaration** `char m_szNotice[EMCLUB_NOTICE_LEN+1];`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L291) **field_declaration** `CLUBMEMBERS m_mapMembers;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L292) **field_declaration** `CLUB_CDM_MEM m_listCDMMembers;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L294) **field_declaration** `DWORD m_dwAlliance;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L295) **field_declaration** `CLUB_ALLIANCE m_setAlliance;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L297) **field_declaration** `CLUBCONFT m_setConftSTART;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L298) **field_declaration** `CLUBCONFT m_setConftCURRENT;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L299) **field_declaration** `SCONFT_OPTION m_conftOPT;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L300) **field_declaration** `DWORD m_dwconftCLUB;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L301) **field_declaration** `float m_fconftTIMER;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L303) **field_declaration** `float m_fTIMER_POS;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L304) **field_declaration** `float m_fTIMER_MONEY;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L305) **field_declaration** `float m_fTIMER_BATTLE;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L307) **field_declaration** `BOOL m_bVALID_STORAGE;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L308) **field_declaration** `LONGLONG m_lnIncomeMoney;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L309) **field_declaration** `LONGLONG m_lnStorageMoney;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L310) **field_declaration** `GLInventory m_cStorage[MAX_CLUBSTORAGE];`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L312) **field_declaration** `DWORD m_dwBattleWin;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L313) **field_declaration** `DWORD m_dwBattleLose;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L314) **field_declaration** `DWORD m_dwBattleDraw;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L315) **field_declaration** `__time64_t m_tLastBattle;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L317) **field_declaration** `DWORD m_dwAllianceBattleWin;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L318) **field_declaration** `DWORD m_dwAllianceBattleLose;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L319) **field_declaration** `DWORD m_dwAllianceBattleDraw;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L321) **field_declaration** `CLUB_BATTLE m_mapBattleReady;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L322) **field_declaration** `CLUB_BATTLE m_mapBattle;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L323) **field_declaration** `CLUB_BATTLE_DEL m_mapBattleDel;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L325) **field_declaration** `DWORD m_dwBattleTime;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L326) **field_declaration** `DWORD m_dwBattleArmisticeReq;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L328) **field_declaration** `DWORD m_dwReqClubID;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L331) **declaration** `GLCLUB ();`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L332) **declaration** `~GLCLUB ();`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L340) **field_declaration** `GLCLUB& operator = ( const GLCLUB& value );`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L341) **field_declaration** `void SetInfo ( GLCLUBINFO& sINFO );`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L343) **field_declaration** `BOOL SETSTORAGE_BYBUF ( CByteStream &ByteStream );`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L344) **field_declaration** `BOOL GETSTORAGE_BYBUF ( CByteStream &ByteStream ) const;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L347) **field_declaration** `bool DoDissolution ( __time64_t tDISSOLUTION );`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L348) **field_declaration** `bool DoDissolutionCancel ();`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L351) **field_declaration** `bool IsRegDissolution ();`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L352) **field_declaration** `bool CheckDissolution ();`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L355) **field_declaration** `bool AddMember ( DWORD dwCharID, const char *szCharName, DWORD dwFlags );`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L356) **field_declaration** `bool DelMember ( DWORD dwCharID );`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L359) **field_declaration** `bool AddAlliance ( DWORD dwAlliance, const char *szClubName );`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L360) **field_declaration** `bool DelAlliance ( DWORD dwAlliance );`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L361) **field_declaration** `bool ClearAlliance ();`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L363) **field_declaration** `void SetAuthority();`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L364) **field_declaration** `void SetAllianceDis ();`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L365) **field_declaration** `void SetAllianceSec ();`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L368) **field_declaration** `GLCLUBMEMBER* GetMember ( DWORD dwCharID );`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L371) **field_declaration** `void SetMemberState ( DWORD dwCharID, bool bONLINE, int nCHANNEL, SNATIVEID nidMAP );`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L372) **field_declaration** `void SetMemberPos ( DWORD dwCharID, D3DXVECTOR3 vecPOS );`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L375) **field_declaration** `bool SetMemberFlag ( DWORD dwCharID, DWORD dwFlags );`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L376) **field_declaration** `DWORD GetMemberFlag ( DWORD dwCharID );`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L377) **field_declaration** `bool SetMemberCDMFlag ( DWORD dwCharID, BOOL bSet );`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L378) **field_declaration** `bool SetAuthorityMaster( DWORD dwCharID );`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L381) **field_declaration** `bool IsMaster ( DWORD dwCharID );`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L382) **field_declaration** `bool IsSubMaster ( DWORD dwCharID );`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L384) **field_declaration** `bool IsAlliance();`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L385) **field_declaration** `bool IsAllianceGuild ( DWORD dwGuildID );`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L386) **field_declaration** `bool IsChief ();`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L389) **field_declaration** `bool IsAuthority();`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L390) **field_declaration** `bool IsAllianceDis ();`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L391) **field_declaration** `bool IsAllianceSec ();`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L394) **field_declaration** `bool IsMemberFlgJoin ( DWORD dwCharID );`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L395) **field_declaration** `bool IsMemberFlgKick ( DWORD dwCharID );`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L396) **field_declaration** `bool IsMemberFlgNotice (DWORD dwCharID );`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L397) **field_declaration** `bool IsMemberFlgCDCertify ( DWORD dwCharID );`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L398) **field_declaration** `bool IsMemberFlgMarkChange ( DWORD dwCharID );`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L399) **field_declaration** `bool IsMemberFlgCDM( DWORD dwCharID );`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L402) **field_declaration** `bool EnableCDMFlag( DWORD dwCharID );`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L405) **field_declaration** `bool IsMember ( DWORD dwCharID );`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L410) **field_declaration** `void CLEARCONFT ();`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L411) **field_declaration** `void SETCONFT_MEMBER ();`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L412) **field_declaration** `DWORD GETCONFT_NUM ();`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L414) **field_declaration** `void ADDCONFT_MEMBER ( DWORD dwID );`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L415) **field_declaration** `void DELCONFT_MEMBER ( DWORD dwID );`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L416) **field_declaration** `bool ISCONFT_MEMBER ( DWORD dwID );`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L418) **field_declaration** `bool ISCONFTING ();`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L419) **field_declaration** `bool ISCONFT_LOSS ();`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L422) **field_declaration** `void RESET ();`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L423) **field_declaration** `void RESET_STORAGE ();`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L426) **field_declaration** `void SAVESTORAGE2DB ();`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L429) **field_declaration** `void ADDBATTLECLUB( const GLCLUBBATTLE& sBattleClub );`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L430) **field_declaration** `void DELBATTLECLUB( DWORD dwClubID );`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L431) **field_declaration** `void ADDBATTLE_READY_CLUB( const GLCLUBBATTLE& sBattleClub );`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L432) **field_declaration** `void DELBATTLE_READY_CLUB( DWORD dwClubID );`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L434) **field_declaration** `bool IsBattle( DWORD dwClubID );`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L435) **field_declaration** `bool IsBattleAlliance( DWORD dwClubID );`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L436) **field_declaration** `bool IsBattleReady( DWORD dwClubID );`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L437) **field_declaration** `bool IsBattleStop( DWORD dwClubID );`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L438) **field_declaration** `bool IsGuidBattle();`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L440) **field_declaration** `void KillBattleClubMem( DWORD dwClubID, WORD nKill = 1 );`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L441) **field_declaration** `void DeathBattleClubMem( DWORD dwClubID, WORD nDeath = 1 );`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L446) **field_declaration** `GLCLUBBATTLE* GetClubBattle( DWORD dwClubID );`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L447) **field_declaration** `GLCLUBBATTLE* GetClubBattleReady( DWORD dwClubID );`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L448) **field_declaration** `GLCLUBBATTLE_DEL* GetClubBattleDel( DWORD dwClubID );`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L452) **field_declaration** `void SetLastBattlePoint( DWORD dwClubID, WORD dwKillPoint, WORD dwDeathPoint );`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L453) **field_declaration** `void ReSetAllianceBattle();`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L456) **type_definition** `typedef std::map<DWORD,GLCLUB> CLUBS;`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L457) **type_definition** `typedef CLUBS::iterator CLUBS_ITER;`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L458) **type_definition** `typedef CLUBS::reverse_iterator CLUBS_RITER;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L460) **type_definition** `typedef std::map<std::string,DWORD> CLUBSNAME;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L461) **type_definition** `typedef CLUBSNAME::iterator CLUBSNAME_ITER;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L463) **class_specifier** `GLDBMan`
- [L465–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L465-L507) **class_specifier** `GLClubMan`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L468) **field_declaration** `CLUBS m_mapCLUB;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L469) **field_declaration** `CLUBSNAME m_mapCLUBNAME;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L472) **field_declaration** `DWORD FindClub ( std::string strName );`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L473) **field_declaration** `GLCLUB* GetClub ( DWORD dwID );`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L476) **field_declaration** `void AddClub ( GLCLUB &cCLUB );`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L477) **field_declaration** `bool DelClub ( DWORD dwID );`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L480) **field_declaration** `bool LoadFromDB( GLDBMan *pDBMan, bool bFieldServer );`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L482) **field_declaration** `void Update();`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L483) **field_declaration** `HRESULT FrameMoveAgent( float fTime, float fElapsedTime );`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L484) **field_declaration** `HRESULT FrameMoveField( float fTime, float fElapsedTime );`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L487) **field_declaration** `HRESULT EndClubBattle( DWORD dwClubID_P, DWORD dwClubID_S );`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L488) **field_declaration** `HRESULT EndAllianceBattle ( DWORD dwClubID_P, DWORD dwClubID_S );`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L491) **field_declaration** `HRESULT EndClubBattleAgent( DWORD dwClubID_P, DWORD dwClubID_S );`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L492) **field_declaration** `HRESULT EndClubBattleField( DWORD dwClubID_P, DWORD dwClubID_S );`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L494) **field_declaration** `bool InitClubBattle( bool bFieldServer );`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L495) **field_declaration** `void InitAllianceBattle ();`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L496) **field_declaration** `void DelAllianceBattle( DWORD dwClub_P, DWORD dwClub_S );`

## Function list
- [L19–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L19-L28) `GLCLUBMEMBER () : dwID(0) , bONLINE(false) , nCHANNEL(0) , nidMAP(false) , vecPOS(0,0,0) , m_dwFlags(0)` → [`GLCLUBMEMBER`](../../../symbols/94.md#sym-948c8c01ab84f27f284322649c45eaf3f4ae284d)
- [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L30-L33) `GLCLUBMEMBER ( const GLCLUBMEMBER& value )` → [`GLCLUBMEMBER`](../../../symbols/94.md#sym-948c8c01ab84f27f284322649c45eaf3f4ae284d)
- [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L44-L48) `GLCLUBALLIANCE() : m_dwID(CLUB_NULL)` → [`GLCLUBALLIANCE`](../../../symbols/3f.md#sym-3ff8c4734e03d5eeaa4d4b2df85744f576fbb927)
- [L50–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L50-L54) `GLCLUBALLIANCE ( DWORD dwID, const char *szName )` → [`GLCLUBALLIANCE`](../../../symbols/3f.md#sym-3ff8c4734e03d5eeaa4d4b2df85744f576fbb927)
- [L57–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L57-L60) `inline bool operator < ( const GLCLUBALLIANCE &lvalue, const GLCLUBALLIANCE &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L110–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L110-L138) `GLCLUBINFO () : m_dwID(0) , m_dwMasterID(0) , m_dwCDCertifior(0) , m_dwRank(0) , m_dwMarkVER(0) , m_lnIncomeMoney(0) , m_lnStorageMoney(0) , m_dwBattleWin(0) , m_dwBattleLose(0) , m_dwBattleDraw(0) , m_dwAllianceBattleWin(0) , m_dwAllianceBattleLose(0) , m_dwAllianceBattleDraw(0)` → [`GLCLUBINFO`](../../../symbols/e8.md#sym-e8fed2920a33de83d80c8b07957ae1fb20adbc83)
- [L140–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L140-L143) `GLCLUBINFO ( const GLCLUBINFO& value )` → [`GLCLUBINFO`](../../../symbols/e8.md#sym-e8fed2920a33de83d80c8b07957ae1fb20adbc83)
- [L178–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L178-L195) `GLCLUBBATTLE() : m_dwCLUBID ( 0 ) , m_wKillPointDB ( 0 ) , m_wDeathPointDB ( 0 ) , m_wKillPoint ( 0 ) , m_wDeathPoint ( 0 ) , m_wKillPointTemp( 0 ) , m_wDeathPointTemp( 0 ) , m_bKillUpdate ( false ) , m_bAlliance( false ) , m_nBattleFlag ( CLUB_BATTLE_NOW )` → [`GLCLUBBATTLE`](../../../symbols/3d.md#sym-3d5626f7be0387001e8406277ae3dbcdacd9dfeb)
- [L197–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L197-L200) `GLCLUBBATTLE ( const GLCLUBBATTLE& value )` → [`GLCLUBBATTLE`](../../../symbols/3d.md#sym-3d5626f7be0387001e8406277ae3dbcdacd9dfeb)
- [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L202-L205) `GLCLUBBATTLE ( const GLCLUBBATTLE_LOBY& value )` → [`GLCLUBBATTLE`](../../../symbols/3d.md#sym-3d5626f7be0387001e8406277ae3dbcdacd9dfeb)
- [L219–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L219-L223) `GLCLUBBATTLE_DEL() : m_dwField ( 0 ) , m_bIsComplated ( false )` → [`GLCLUBBATTLE_DEL`](../../../symbols/dc.md#sym-dc1e0d3183c7032ca7d22af6a1f87f20c65c1aef)
- [L242–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L242-L250) `GLCLUBBATTLE_LOBY() : m_dwCLUBID(0) , m_tStartTime(0) , m_tEndTime(0) , m_wKillPoint(0) , m_wDeathPoint(0)` → [`GLCLUBBATTLE_LOBY`](../../../symbols/d2.md#sym-d27535b22bf3a50441b2eae64147de93910472c1)
- [L252–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L252-L255) `GLCLUBBATTLE_LOBY ( const GLCLUBBATTLE_LOBY& value )` → [`GLCLUBBATTLE_LOBY`](../../../symbols/d2.md#sym-d27535b22bf3a50441b2eae64147de93910472c1)
- [L257–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L257-L260) `GLCLUBBATTLE_LOBY ( const GLCLUBBATTLE& value )` → [`GLCLUBBATTLE_LOBY`](../../../symbols/d2.md#sym-d27535b22bf3a50441b2eae64147de93910472c1)
- [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L334-L337) `GLCLUB ( const GLCLUB& value )` → [`GLCLUB`](../../../symbols/fa.md#sym-fad6bf2c627e4b8fabc0d4bcd3b1eed5e81c2e83)
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L406) `DWORD GetNemberNum ()` → [`GetNemberNum`](../../../symbols/be.md#sym-be276092d51574542f73645964116fed9c74b5ca)
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L407) `DWORD GetAllianceNum ()` → [`GetAllianceNum`](../../../symbols/7b.md#sym-7b4f320d38503aadd694dd05d75fa35b8d53510f)
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L443) `DWORD GetBattleNum()` → [`GetBattleNum`](../../../symbols/82.md#sym-82e188f5149bf99c6b20a2ea9276546412acdcb8)
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L444) `DWORD GetBattleReadyNum()` → [`GetBattleReadyNum`](../../../symbols/0b.md#sym-0b4131969c24f1b1c6b05aea605e941afbcfb36a)
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445) `DWORD GetAllBattleNum()` → [`GetAllBattleNum`](../../../symbols/1d.md#sym-1db89353b75ae3749e2b319e6705f2f0fd52d207)
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L451) `DWORD GetBattleDelNum()` → [`GetBattleDelNum`](../../../symbols/06.md#sym-06b0d51498c9f7b69a4b51724ac8be753f9c1b60)
- [L500–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L500-L502) `GLClubMan ()` → [`GLClubMan`](../../../symbols/af.md#sym-af8c2222d8d2ce22909080ae232190557da56549)
- [L504–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L504-L506) `~GLClubMan ()` → [`~GLClubMan`](../../../symbols/d0.md#sym-d055ffcdd2715a4992a09f827229e0690fc981f4)

### GLCLUBMEMBER — [L19–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L19-L28)

`GLCLUBMEMBER () : dwID(0) , bONLINE(false) , nCHANNEL(0) , nidMAP(false) , vecPOS(0,0,0) , m_dwFlags(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L27) **call_expression** `SecureZeroMemory( m_szName, sizeof(m_szName) )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L27) **sizeof_expression** `sizeof(m_szName)`

### GLCLUBMEMBER — [L30–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L30-L33)

`GLCLUBMEMBER ( const GLCLUBMEMBER& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUBALLIANCE — [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L44-L48)

`GLCLUBALLIANCE() : m_dwID(CLUB_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L47) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L47) **call_expression** `memset (m_szName, 0, sizeof(char) * CHAR_SZNAME)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L47) **sizeof_expression** `sizeof(char)`

### GLCLUBALLIANCE — [L50–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L50-L54)

`GLCLUBALLIANCE ( DWORD dwID, const char *szName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L52) **assignment_expression** `m_dwID = dwID`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L53) **call_expression** `StringCchCopy ( m_szName, CHAR_SZNAME, szName )`

### operator < — [L57–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L57-L60)

`inline bool operator < ( const GLCLUBALLIANCE &lvalue, const GLCLUBALLIANCE &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L59) **binary_expression** `lvalue.m_dwID < rvalue.m_dwID`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L59) **return_statement** `return lvalue.m_dwID < rvalue.m_dwID;`

### GLCLUBINFO — [L110–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L110-L138)

`GLCLUBINFO () : m_dwID(0) , m_dwMasterID(0) , m_dwCDCertifior(0) , m_dwRank(0) , m_dwMarkVER(0) , m_lnIncomeMoney(0) , m_lnStorageMoney(0) , m_dwBattleWin(0) , m_dwBattleLose(0) , m_dwBattleDraw(0) , m_dwAllianceBattleWin(0) , m_dwAllianceBattleLose(0) , m_dwAllianceBattleDraw(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L125) **call_expression** `SecureZeroMemory( m_szName, sizeof(m_szName) )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L125) **sizeof_expression** `sizeof(m_szName)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L126) **call_expression** `SecureZeroMemory( m_szMasterName, sizeof(m_szMasterName) )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L126) **sizeof_expression** `sizeof(m_szMasterName)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L127) **call_expression** `SecureZeroMemory( m_aryMark, sizeof(m_aryMark) )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L127) **sizeof_expression** `sizeof(m_aryMark)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L128) **call_expression** `SecureZeroMemory( m_szNotice, sizeof(m_szNotice) )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L128) **sizeof_expression** `sizeof(m_szNotice)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L130) **init_declarator** `tDisTime(1970,2,1,1,1,1)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L132) **assignment_expression** `m_tOrganize = tDisTime.GetTime()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L132) **call_expression** `tDisTime.GetTime()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L133) **assignment_expression** `m_tDissolution = tDisTime.GetTime()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L133) **call_expression** `tDisTime.GetTime()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L134) **assignment_expression** `m_tAuthority = tDisTime.GetTime()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L134) **call_expression** `tDisTime.GetTime()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L135) **assignment_expression** `m_tAllianceSec = tDisTime.GetTime()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L135) **call_expression** `tDisTime.GetTime()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L136) **assignment_expression** `m_tAllianceDis = tDisTime.GetTime()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L136) **call_expression** `tDisTime.GetTime()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L137) **assignment_expression** `m_tLastBattle = tDisTime.GetTime()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L137) **call_expression** `tDisTime.GetTime()`

### GLCLUBINFO — [L140–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L140-L143)

`GLCLUBINFO ( const GLCLUBINFO& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUBBATTLE — [L178–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L178-L195)

`GLCLUBBATTLE() : m_dwCLUBID ( 0 ) , m_wKillPointDB ( 0 ) , m_wDeathPointDB ( 0 ) , m_wKillPoint ( 0 ) , m_wDeathPoint ( 0 ) , m_wKillPointTemp( 0 ) , m_wDeathPointTemp( 0 ) , m_bKillUpdate ( false ) , m_bAlliance( false ) , m_nBattleFlag ( CLUB_BATTLE_NOW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L190) **init_declarator** `tDisTime(1970,2,1,1,1,1)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L191) **assignment_expression** `m_tStartTime = tDisTime.GetTime()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L191) **call_expression** `tDisTime.GetTime()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L192) **assignment_expression** `m_tEndTime = tDisTime.GetTime()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L192) **call_expression** `tDisTime.GetTime()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L194) **binary_expression** `sizeof(char)* CHAR_SZNAME`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L194) **call_expression** `memset( m_szClubName, 0, sizeof(char)* CHAR_SZNAME )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L194) **sizeof_expression** `sizeof(char)`

### GLCLUBBATTLE — [L197–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L197-L200)

`GLCLUBBATTLE ( const GLCLUBBATTLE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUBBATTLE — [L202–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L202-L205)

`GLCLUBBATTLE ( const GLCLUBBATTLE_LOBY& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUBBATTLE_DEL — [L219–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L219-L223)

`GLCLUBBATTLE_DEL() : m_dwField ( 0 ) , m_bIsComplated ( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUBBATTLE_LOBY — [L242–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L242-L250)

`GLCLUBBATTLE_LOBY() : m_dwCLUBID(0) , m_tStartTime(0) , m_tEndTime(0) , m_wKillPoint(0) , m_wDeathPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L249) **binary_expression** `sizeof( char ) * CHAR_SZNAME`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L249) **call_expression** `memset( m_szClubName, 0, sizeof( char ) * CHAR_SZNAME )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L249) **sizeof_expression** `sizeof( char )`

### GLCLUBBATTLE_LOBY — [L252–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L252-L255)

`GLCLUBBATTLE_LOBY ( const GLCLUBBATTLE_LOBY& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUBBATTLE_LOBY — [L257–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L257-L260)

`GLCLUBBATTLE_LOBY ( const GLCLUBBATTLE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUB — [L334–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L334-L337)

`GLCLUB ( const GLCLUB& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetNemberNum — [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L406)

`DWORD GetNemberNum ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L406) **call_expression** `m_mapMembers.size()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L406) **cast_expression** `(DWORD) m_mapMembers.size()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L406) **return_statement** `return (DWORD) m_mapMembers.size();`

### GetAllianceNum — [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L407)

`DWORD GetAllianceNum ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L407) **call_expression** `m_setAlliance.size()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L407) **cast_expression** `(DWORD) m_setAlliance.size()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L407) **return_statement** `return (DWORD) m_setAlliance.size();`

### GetBattleNum — [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L443)

`DWORD GetBattleNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L443) **call_expression** `m_mapBattle.size()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L443) **cast_expression** `(DWORD)m_mapBattle.size()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L443) **return_statement** `return (DWORD)m_mapBattle.size();`

### GetBattleReadyNum — [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L444)

`DWORD GetBattleReadyNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L444) **call_expression** `m_mapBattleReady.size()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L444) **cast_expression** `(DWORD)m_mapBattleReady.size()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L444) **return_statement** `return (DWORD)m_mapBattleReady.size();`

### GetAllBattleNum — [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445)

`DWORD GetAllBattleNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445) **binary_expression** `GetBattleNum() + GetBattleReadyNum()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445) **call_expression** `GetBattleNum()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445) **call_expression** `GetBattleReadyNum()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445) **return_statement** `return GetBattleNum() + GetBattleReadyNum();`

### GetBattleDelNum — [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L451)

`DWORD GetBattleDelNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L451) **call_expression** `m_mapBattleDel.size()`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L451) **cast_expression** `(DWORD)m_mapBattleDel.size()`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L451) **return_statement** `return (DWORD)m_mapBattleDel.size();`

### GLClubMan — [L500–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L500-L502)

`GLClubMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~GLClubMan — [L504–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L504-L506)

`~GLClubMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L87) **binary_expression** `EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L108) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L280) **binary_expression** `EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L289) **binary_expression** `EMCLUB_NOTICE_LEN+1`

## Call-name cross-reference candidates
- [`GetBattleNum`](../../../symbols/82.md#sym-82e188f5149bf99c6b20a2ea9276546412acdcb8): [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445)
- [`GetBattleReadyNum`](../../../symbols/0b.md#sym-0b4131969c24f1b1c6b05aea605e941afbcfb36a): [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L445)
- [`GetTime`](../../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L132), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L133), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L134), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L135), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L136), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L137), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L191), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L192)
- [`SecureZeroMemory`](../../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L27), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L126), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L127), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L128)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L53)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L47), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L194), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L249)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L406), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L407), [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L443), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L444), [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L451)

## Lexical fallback (review macro or parser coverage)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L36) `GLCLUBMEMBER& operator = ( const GLCLUBMEMBER& value );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L50) `GLCLUBALLIANCE ( DWORD dwID, const char *szName )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L146) `GLCLUBINFO& operator = ( const GLCLUBINFO& value );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L155) `CLUB_BATTLE_NOW = 0,`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L156) `CLUB_BATTLE_DRAW = 1,`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L157) `CLUB_BATTLE_ARMISTICE = 2,`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L158) `CLUB_BATTLE_SUBMISSION = 3,`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L159) `CLUB_BATTLE_SUBMISSION_WIN = 4,`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L160) `CLUB_BATTLE_LOSE = 5,`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L161) `CLUB_BATTLE_WIN = 6`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L208) `GLCLUBBATTLE& operator = ( const GLCLUBBATTLE& value );`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L209) `GLCLUBBATTLE& operator = ( const GLCLUBBATTLE_LOBY& value );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L262) `GLCLUBBATTLE_LOBY& operator = ( const GLCLUBBATTLE_LOBY& value );`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L263) `GLCLUBBATTLE_LOBY& operator = ( const GLCLUBBATTLE& value );`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L340) `GLCLUB& operator = ( const GLCLUB& value );`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L355) `bool AddMember ( DWORD dwCharID, const char *szCharName, DWORD dwFlags );`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L359) `bool AddAlliance ( DWORD dwAlliance, const char *szClubName );`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L368) `GLCLUBMEMBER* GetMember ( DWORD dwCharID );`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L440) `void KillBattleClubMem( DWORD dwClubID, WORD nKill = 1 );`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L441) `void DeathBattleClubMem( DWORD dwClubID, WORD nDeath = 1 );`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L446) `GLCLUBBATTLE* GetClubBattle( DWORD dwClubID );`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L447) `GLCLUBBATTLE* GetClubBattleReady( DWORD dwClubID );`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L448) `GLCLUBBATTLE_DEL* GetClubBattleDel( DWORD dwClubID );`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L473) `GLCLUB* GetClub ( DWORD dwID );`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L480) `bool LoadFromDB( GLDBMan *pDBMan, bool bFieldServer );`

## Parser issue locations
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L32) ERROR
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L142) ERROR
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L199) ERROR
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L204) ERROR
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L254) ERROR
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L259) ERROR
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h#L336) ERROR
