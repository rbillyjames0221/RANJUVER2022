# RanSource/Lib_Client/G-Logic/GLogicEx.h — part 1

[Back to file index](GLogicEx.h.md)

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L7) `map` — external/unresolved
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L11) `./GLSKILL.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L13) `./GLCharData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L14) `./GLCrowData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L15) `./GLogicData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L16) `./GLContrlMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L17) `./GLPVPTyrannyDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L18) `./GLActivityData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLActivityData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityData.h)


## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L2-L3) **preproc_def** `#define GLOGIXEX_H_`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L23) **struct_specifier** `GLSKILL`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L26) **type_definition** `typedef std::map<DWORD,float> DELAY_MAP;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L27) **type_definition** `typedef DELAY_MAP::iterator DELAY_MAP_ITER;`
- [L29–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L29-L48) **class_specifier** `STARDIST`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L32) **field_declaration** `float m_fDIST;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L33) **field_declaration** `STARGETID m_sTARGETID;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L50) **type_definition** `typedef std::vector<STARDIST> TARGETMAP;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L51) **type_definition** `typedef TARGETMAP::iterator TARGETMAP_ITER;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L53) **type_definition** `typedef std::vector<STARGETID> DETECTMAP;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L54) **type_definition** `typedef DETECTMAP::iterator DETECTMAP_ITER;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L55) **type_definition** `typedef std::pair<DETECTMAP_ITER,DETECTMAP_ITER> DETECTMAP_RANGE;`
- [L57–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L57-L74) **class_specifier** `STAR_ORDER`
- [L77–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L77-L87) **struct_specifier** `SPLAYHOSTILE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L79) **field_declaration** `BOOL bBAD;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L80) **field_declaration** `float fTIME;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L89) **type_definition** `typedef std::map<DWORD,SPLAYHOSTILE*> MAPPLAYHOSTILE;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L90) **type_definition** `typedef MAPPLAYHOSTILE::iterator MAPPLAYHOSTILE_ITER;`
- [L92–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L92-L177) **struct_specifier** `SSUM_ITEM`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L94) **field_declaration** `GLPADATA gdDamage;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L95) **field_declaration** `int nDefense;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L97) **field_declaration** `int nAvoidRate;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L98) **field_declaration** `int nHitRate;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L100) **field_declaration** `int nHP;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L101) **field_declaration** `int nMP;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L102) **field_declaration** `int nSP;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L104) **field_declaration** `float fIncR_HP;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L105) **field_declaration** `float fIncR_MP;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L106) **field_declaration** `float fIncR_SP;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L108) **field_declaration** `float fInc_HP;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L109) **field_declaration** `float fInc_MP;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L110) **field_declaration** `float fInc_SP;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L112) **field_declaration** `SCHARSTATS sStats;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L113) **field_declaration** `SRESIST sResist;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L115) **field_declaration** `int nPA;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L116) **field_declaration** `int nSA;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L117) **field_declaration** `int nMA;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L119) **field_declaration** `float fIncR_MoveSpeed;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L120) **field_declaration** `float fIncR_AtkSpeed;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L121) **field_declaration** `float fIncR_Critical;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L122) **field_declaration** `float fIncR_CrushingBlow;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L124) **field_declaration** `float fInc_MoveSpeed;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L125) **field_declaration** `float fInc_AtkSpeed;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L126) **field_declaration** `float fInc_Critical;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L127) **field_declaration** `float fInc_CrushingBlow;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L129) **field_declaration** `int nHP_Potion_Rate;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L130) **field_declaration** `int nMP_Potion_Rate;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L131) **field_declaration** `int nSP_Potion_Rate;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L134) **field_declaration** `float fRateHit_Per;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L135) **field_declaration** `float fRateAvoid_Per;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L181) **declaration** `EM_BRIGHT_FB GLSPACEGAP ( const EMBRIGHT emACTOR, const EMBRIGHT emRECEP, const EMBRIGHT emSPACE );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L184) **declaration** `int GLHITRATE ( const int nHit, const int nAvoid, const EM_BRIGHT_FB bFB );`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L187) **declaration** `BOOL CHECKSHOCK ( const int AttackerLev, const int DefenserLev, const int nDamage, const bool bCritical );`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L190) **declaration** `int GLDEFENSE ( const int nDEFENSE, const EMBRIGHT emACTOR, const EMBRIGHT emRecep, const EMBRIGHT emSPACE );`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L193) **declaration** `int GLATTACKEXP ( int AttackerLev, int DefenserLev, DWORD dwDamage, DWORD wMaxHP, DWORD dwBonusExp=0 );`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L196) **declaration** `int GLKILLEXP ( int AttackerLev, int DefenserLev, DWORD dwBonusExp=0 );`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L199) **declaration** `int CALCATTACKEXP ( WORD wMYLEVEL, const STARGETID &cTargetID, const GLLandMan* pLandMan, DWORD dwDamage );`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L202) **declaration** `int CALCKILLEXP ( WORD wMYLEVEL, const STARGETID &cTargetID, const GLLandMan* pLandMan );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L205) **declaration** `float GLDIE_DECEXP ( WORD wACTLEV );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L208) **declaration** `float GLDIE_RECOVERYEXP ( WORD wACTLEV );`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L211) **declaration** `float GLDIE_EXPMONEY ( WORD wACTLEV );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L214) **declaration** `LONGLONG GLNEEDEXP ( WORD wLev );`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L215) **declaration** `LONGLONG GLNEEDEXP2 ( WORD wLev );`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L218) **declaration** `BOOL CHECKSTATEBLOW ( float fACTRATE, WORD wACTLEVEL, WORD wLEVEL, WORD wRESIST );`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L221) **declaration** `float SKILLDELAY ( DWORD dwSKILL_GRADE, WORD wSKILL_LEV, WORD wCHAR_LEVEL, float fDelay );`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L263) **declaration** `float WEATHER_ELEMENT_POW ( EMELEMENT emElement, DWORD dwWeather, BOOL bWeatherActive );`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L265) **declaration** `float WEATHER_BLOW_POW ( EMSTATE_BLOW emBlow, DWORD dwWeather, BOOL bWeatherActive );`
- [L320–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L320-L326) **enum_specifier** `EMBEGINATTACK_FB`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L322) **enumerator** `EMBEGINA_OK = 0`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L323) **enumerator** `EMBEGINA_SP = 1`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L324) **enumerator** `EMBEGINA_ARROW = 2`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L325) **enumerator** `EMBEGINA_BULLET = 3`
- [L331–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L331-L854) **struct_specifier** `GLCHARLOGIC`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L333) **field_declaration** `EMCHARINDEX m_CHARINDEX;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L334) **field_declaration** `DELAY_MAP m_SKILLDELAY;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L336) **field_declaration** `SSKILLFACT m_sSKILLFACT[SKILLFACT_SIZE];`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L339) **field_declaration** `SSKILLFACT m_sPETSKILLFACT_A;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L340) **field_declaration** `SSKILLFACT m_sPETSKILLFACT_B;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L342) **field_declaration** `SLANDEFFECT m_sLandEffect[EMLANDEFFECT_MULTI];`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L344) **field_declaration** `DWORD m_dwTransfromSkill;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L347) **field_declaration** `float m_fHP_RATE;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L348) **field_declaration** `float m_fMP_RATE;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L349) **field_declaration** `float m_fSP_RATE;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L351) **field_declaration** `DWORD m_dwHOLDBLOW;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L352) **field_declaration** `BOOL m_bSTATEBLOW;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L353) **field_declaration** `SSTATEBLOW m_sSTATEBLOWS[EMBLOW_MULTI];`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L354) **field_declaration** `float m_fSTATE_MOVE;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L355) **field_declaration** `float m_fSTATE_DELAY;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L356) **field_declaration** `float m_fSTATE_DAMAGE;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L358) **field_declaration** `SQITEM_FACT m_sQITEMFACT;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L359) **field_declaration** `SEVENT_FACT m_sEVENTFACT;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L362) **field_declaration** `SPKCOMBO_COUNT m_sPKCOMBOCOUNT;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L365) **field_declaration** `bool m_bSTATE_PANT;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L366) **field_declaration** `bool m_bSTATE_STUN;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L367) **field_declaration** `bool m_bINVISIBLE;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L368) **field_declaration** `bool m_bRECVISIBLE;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L370) **field_declaration** `float m_fSKILL_MOVE;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L371) **field_declaration** `float m_fOPTION_MOVE;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L374) **field_declaration** `DEFENSE_SKILL m_sDefenseSkill;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L375) **field_declaration** `SCHARSTATS m_sSUMSTATS;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L377) **field_declaration** `WORD m_wSUM_AP;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L378) **field_declaration** `WORD m_wSUM_DP;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L380) **field_declaration** `WORD m_wSUM_PA;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L381) **field_declaration** `WORD m_wSUM_SA;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L382) **field_declaration** `WORD m_wSUM_MA;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L384) **field_declaration** `SRESIST m_sSUMRESIST;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L385) **field_declaration** `SRESIST m_sSUMRESIST_SKILL;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L386) **field_declaration** `SSUM_ITEM m_sSUMITEM;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L387) **field_declaration** `SPASSIVE_SKILL_DATA m_sSUM_PASSIVE;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L389) **field_declaration** `int m_nSUM_PIERCE;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L390) **field_declaration** `float m_fSUM_TARRANGE;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L393) **field_declaration** `float m_fSUM_SKILL_ATTACKRANGE;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L394) **field_declaration** `float m_fSUM_SKILL_APPLYRANGE;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L396) **field_declaration** `WORD m_wACCEPTP;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L397) **field_declaration** `WORD m_wSUM_DisSP;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L399) **field_declaration** `int m_nHIT;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L400) **field_declaration** `int m_nSUM_HIT;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L401) **field_declaration** `int m_nAVOID;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L402) **field_declaration** `int m_nSUM_AVOID;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L404) **field_declaration** `int m_nDEFENSE_BODY;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L405) **field_declaration** `int m_nDEFENSE;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L406) **field_declaration** `int m_nDEFENSE_SKILL;`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L408) **field_declaration** `GLPADATA m_gdDAMAGE;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L409) **field_declaration** `GLPADATA m_gdDAMAGE_SKILL;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L410) **field_declaration** `GLPADATA m_gdDAMAGE_PHYSIC;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L412) **field_declaration** `float m_fDamageRate;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L413) **field_declaration** `float m_fDefenseRate;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L415) **field_declaration** `DAMAGE_SPEC m_sDamageSpec;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L417) **field_declaration** `float m_fINCR_HP;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L418) **field_declaration** `float m_fINCR_MP;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L419) **field_declaration** `float m_fINCR_SP;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L421) **field_declaration** `float m_fATTVELO;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L422) **field_declaration** `WORD m_wATTRANGE;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L423) **field_declaration** `WORD m_wSUM_ATTRANGE;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L424) **field_declaration** `GLITEM_ATT m_emITEM_ATT;`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L426) **field_declaration** `float m_fSKILLDELAY;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L428) **field_declaration** `float m_fEXP_RATE;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L429) **field_declaration** `float m_fGEN_RATE;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L431) **field_declaration** `EMANI_SUBTYPE m_emANISUBTYPE;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L433) **field_declaration** `SNATIVEID m_idACTIVESKILL;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L434) **field_declaration** `EMANI_MAINTYPE m_emANIMAINSKILL;`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L435) **field_declaration** `EMANI_SUBTYPE m_emANISUBSKILL;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L437) **field_declaration** `SITEM* m_pITEMS[SLOT_TSIZE];`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L439) **field_declaration** `BOOL m_bUseArmSub;`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L442) **field_declaration** `float m_fIncHP;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L443) **field_declaration** `float m_fIncMP;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L444) **field_declaration** `float m_fIncSP;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L446) **field_declaration** `MAPPLAYHOSTILE m_mapPlayHostile;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L449) **field_declaration** `BOOL m_bVehicle;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L450) **field_declaration** `float m_fVehicleSpeedRate;`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L451) **field_declaration** `float m_fVehicleSpeedVol;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L453) **field_declaration** `bool m_bSafeZone;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L455) **field_declaration** `bool m_bProhibitPotion;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L456) **field_declaration** `bool m_bProhibitSkill;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L459) **field_declaration** `CONTINUOUS_DAMAGE_DATA_MAP m_mapContinuousDamage;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L462) **field_declaration** `bool m_bCurse;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L463) **field_declaration** `float m_fCurseDamage;`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L466) **field_declaration** `bool m_bBoosterCharge;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L467) **field_declaration** `bool m_bBoosterStart;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L468) **field_declaration** `float m_fBoosterTimer;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L470) **field_declaration** `int m_nSummonTime;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L472) **field_declaration** `bool m_bIgnoreDamage;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L475) **field_declaration** `float m_fBlockBackDamageTime;`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L476) **field_declaration** `bool m_bBlockBackDamage;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L478) **field_declaration** `WORD m_wAutoPotsAttemptCount;`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L479) **field_declaration** `float m_fAutoPotsAttemptTimer;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L480) **field_declaration** `BOOL m_bPassenger;`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L624) **field_declaration** `const SCHARSTATS& GETSTATS_ADD () const;`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L625) **field_declaration** `const SCHARSTATS& GETSTATS_ITEM () const;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L627) **field_declaration** `void OptionMoveUp();`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L628) **field_declaration** `void OptionMoveDown();`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L633) **field_declaration** `EMSLOT GetCurRHand();`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L634) **field_declaration** `EMSLOT GetCurLHand();`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L636) **field_declaration** `BOOL IsCurUseArm( EMSLOT emSlot );`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L642) **field_declaration** `void SLOT_ITEM ( const SITEMCUSTOM &sItemCustom, EMSLOT _slot );`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L643) **field_declaration** `void RELEASE_SLOT_ITEM ( EMSLOT _slot );`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L648) **field_declaration** `BOOL VALID_SLOT_ITEM ( EMSLOT _slot );`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L650) **field_declaration** `void HOLD_ITEM ( const SITEMCUSTOM &sItemCustom );`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L651) **field_declaration** `void RELEASE_HOLD_ITEM ();`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L655) **field_declaration** `void HOLD_ARRAY( const SITEMCUSTOM &sItemCustom, int nIndex );`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L658) **field_declaration** `void RELEASE_HOLDARRAY_ITEM (int nIndex);`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L660) **field_declaration** `BOOL ISLONGRANGE_ARMS ();`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L662) **field_declaration** `BOOL ISHAVEITEM ( SNATIVEID &sNID, DWORD *pNum=NULL );`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L663) **field_declaration** `BOOL ISREVIVE ();`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L665) **field_declaration** `SITEM* GET_ELMT_ITEM ();`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L667) **field_declaration** `WORD GETSKILLRANGE_TAR ( const GLSKILL &sSKILL ) const;`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L668) **field_declaration** `WORD GETSKILLRANGE_APPLY ( const GLSKILL &sSKILL, const WORD dwLEVEL ) const;`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L671) **field_declaration** `EMBEGINATTACK_FB BEGIN_ATTACK ( WORD wStrikeNum );`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L672) **field_declaration** `BOOL VALID_LEVELUP () const;`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L673) **field_declaration** `LONGLONG GET_LEVELUP_EXP () const;`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L674) **field_declaration** `void LEVLEUP ( bool bInitNowExp = TRUE );`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L675) **field_declaration** `void STATSUP ( EMSTATS emStats );`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L676) **field_declaration** `void STATSUP ( SCHARSTATS sStats );`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L678) **field_declaration** `bool RESET_STATS_SKILL ( const WORD wDIS_STAT=USHRT_MAX );`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L679) **field_declaration** `bool RESET_SKILL ();`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L680) **field_declaration** `bool RESET_STATS ( const WORD wDIS=USHRT_MAX );`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L683) **field_declaration** `void SUM_ITEM ();`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L684) **field_declaration** `void SUM_PASSIVE ();`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L685) **field_declaration** `void SUM_ADDITION ( float fCONFT_POINT_RATE );`
- [L688–689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L688-L689) **field_declaration** `void INIT_NEW_CHAR ( const EMCHARINDEX _emCIndex, const DWORD dwUserID, const DWORD dwServerID, const char* szCharName, const WORD _wSchool=0, const WORD wHair=0, const WORD wFace=0, const WORD _wHairColor=0, const WORD _wSex=0, const float _fScaleRange=1.0f );`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L691) **field_declaration** `BOOL INIT_DATA ( BOOL bNEW, BOOL bReGen, float fCONFT_POINT_RATE = 1.0f, bool bInitNowExp = TRUE );`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L693) **field_declaration** `void INIT_RECOVER ( int nRECOVER=30 );`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L695) **field_declaration** `void RESET_DATA ();`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L698) **field_declaration** `void UPDATE_DATA ( float fTime, float fElapsedTime, BOOL bClient=FALSE, float fCONFT_POINT_RATE=1.0f );`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L699) **field_declaration** `void UPDATE_MAX_POINT ( float fCONFT_POINT_RATE );`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L700) **field_declaration** `bool UPDATE_QITEMFACT ( float fElapsedTime );`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L701) **field_declaration** `bool UPDATE_PKCOMBO ( float fElapsedTime );`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L704) **field_declaration** `BOOL CHECKSLOT_ITEM ( SNATIVEID sNativeID, EMSLOT emSlot );`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L705) **field_declaration** `BOOL ACCEPT_ITEM ( SNATIVEID sNativeID );`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L706) **field_declaration** `BOOL ACCEPT_ITEM ( SNATIVEID sNativeID, SNATIVEID sDisguiseID );`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L707) **field_declaration** `BOOL ISEMPTY_SLOT ( SNATIVEID sNativeID, EMSLOT emSlot );`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L708) **field_declaration** `WORD CALC_ACCEPTP ( SNATIVEID sNativeID );`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L709) **field_declaration** `BOOL SIMPLE_CHECK_ITEM ( SNATIVEID sNativeID );`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L710) **field_declaration** `BOOL SIMPLE_CHECK_ITEM ( SNATIVEID sNativeID, SNATIVEID sDisguiseID );`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L713) **field_declaration** `BOOL CHECKHIT ( const STARGETID &cTargetID, const GLLandMan* pLandMan, const BOOL bLowSP );`
- [L718–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L718-L726) **field_declaration** `DWORD CALCDAMAGE( int &rResultDAMAGE, const DWORD dwGaeaID, const STARGETID &cTargetID, const GLLandMan* pLandMan, const GLSKILL* pSkill=NULL, const DWORD dwskill_lev=0, const DWORD dwWeatherFlag=NULL, const int dwDivCount=0);`
- [L728–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L728-L736) **field_declaration** `DWORD CALCDAMAGE_20060328( int &rResultDAMAGE, const DWORD dwGaeaID, const STARGETID &cTargetID, const GLLandMan* pLandMan, const GLSKILL* pSkill=NULL, const DWORD dwskill_lev=0, const DWORD dwWeatherFlag=NULL, const int dwDivCount=0);`
- [L738–746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L738-L746) **field_declaration** `DWORD CALCDAMAGE_2004( int &rResultDAMAGE, const DWORD dwGaeaID, const STARGETID &cTargetID, const GLLandMan* pLandMan, const GLSKILL* pSkill=NULL, const DWORD dwskill_lev=0, const DWORD dwWeatherFlag=NULL, const int dwDivCount=0);`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L750) **field_declaration** `WORD RECEIVE_DAMAGE ( const WORD wDamage );`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L754) **field_declaration** `BOOL RECEIVE_QITEMFACT ( const SNATIVEID &nidITEM, BOOL bMobGen );`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L756) **field_declaration** `void RECEIVE_EVENTFACT_BEGIN ( const EMGM_EVENT_TYPE emType, const WORD wValue );`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L758) **field_declaration** `void RECEIVE_EVENTFACT_END ( const EMGM_EVENT_TYPE emType );`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L759) **field_declaration** `BOOL RECEIVE_PKCOMBO ( int nCount );`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L762) **field_declaration** `BOOL ISLEARNED_SKILL ( SNATIVEID skill_id, WORD wLEVEL=0 );`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L763) **field_declaration** `BOOL ISMASTER_SKILL ( SNATIVEID skill_id );`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L764) **field_declaration** `SCHARSKILL* GETLEARNED_SKILL ( SNATIVEID skill_id );`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L766) **field_declaration** `EMSKILL_LEARNCHECK CHECKLEARNABLE_SKILL ( SNATIVEID skill_id );`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L767) **field_declaration** `void LEARN_SKILL ( SNATIVEID skill_id );`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L768) **field_declaration** `VOID LVLUP_SKILL ( SNATIVEID skill_id, WORD wToLevel );`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L770) **field_declaration** `bool LEARN_SKILL_QUEST ( SNATIVEID skill_id );`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L773) **field_declaration** `float GETATTVELO ();`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L774) **field_declaration** `float GETMOVEVELO ();`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L775) **field_declaration** `float GETATT_ITEM ();`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L776) **field_declaration** `float GETMOVE_ITEM ();`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L780) **field_declaration** `bool ADD_PLAYHOSTILE ( DWORD dwCHARID, BOOL bBAD );`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L781) **field_declaration** `bool DEL_PLAYHOSTILE ( DWORD dwCHARID );`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L782) **field_declaration** `void DEL_PLAYHOSTILE_ALL ();`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L786) **field_declaration** `bool IS_PLAYHOSTILE ( DWORD dwCHARID );`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L788) **field_declaration** `bool IS_HOSTILE_ACTOR ( DWORD dwCHARID );`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L790) **field_declaration** `bool ISOFFENDER ();`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L792) **field_declaration** `bool ISPLAYKILLING ();`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L796) **field_declaration** `DWORD GET_PK_LEVEL ();`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L799) **field_declaration** `float GET_PK_DECEXP_RATE ();`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L800) **field_declaration** `std::string GET_PK_NAME ();`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L801) **field_declaration** `DWORD GET_PK_COLOR ();`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L802) **field_declaration** `float GET_PK_SHOP2BUY ();`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L803) **field_declaration** `float GET_PK_SHOP2SALE ();`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L805) **field_declaration** `DWORD GET_PK_ITEMDROP_NUM ();`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L806) **field_declaration** `float GET_PK_ITEMDROP_RATE ();`
- [L809–813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L809-L813) **field_declaration** `BOOL DOGRINDING(SITEMCUSTOM &sCusItem, const SITEM *pHold, bool &bRESET, bool &bTERMINATE, EMANTIDISAPPEAR &emANTIDISAPPEAR );`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L816) **field_declaration** `void LEARN_SKILL_NONSCROLL ( SNATIVEID skill_id );`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L827) **field_declaration** `void DISABLEALLLANDEFF();`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L828) **field_declaration** `void ADDLANDEFF( SLANDEFFECT landEffect, int iNum );`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L831) **field_declaration** `void UPDATESKILLDELAY ( float fElapsedTime );`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L833) **field_declaration** `void SETACTIVESKILL ( SNATIVEID skill_id );`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L835) **field_declaration** `EMSKILLCHECK CHECHSKILL ( SNATIVEID skill_id, WORD wStrikeNum, bool bNotLearn = false );`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L836) **field_declaration** `void ACCOUNTSKILL ( SNATIVEID skill_id, WORD wStrikeNum, bool bServer=false );`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L839) **field_declaration** `BOOL CONTINUOUSDAMAGE_EXIST( SNATIVEID _sID );`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L840) **field_declaration** `void CONTINUOUSDAMAGE_INSERT( SCONTINUOUS_DAMAGE_DATA _sDATA );`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L841) **field_declaration** `void CONTINUOUSDAMAGE_DELETE( SNATIVEID _sID );`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L844) **field_declaration** `BOOL ISHAVE_BUFF( SNATIVEID skill_id, WORD wLEVEL=1 );`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L847) **field_declaration** `SACTIVITY_CHAR_DATA* GetActivityProg( DWORD dwActivityID );`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L848) **field_declaration** `SACTIVITY_CHAR_DATA* GetActivityDone( DWORD dwActivityID );`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L849) **field_declaration** `DWORD GetActivityProgNum();`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L850) **field_declaration** `DWORD GetActivityDoneNum();`
- [L858–1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L858-L1116) **struct_specifier** `GLCROWLOGIC`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L860) **field_declaration** `SNATIVEID m_sNativeID;`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L861) **field_declaration** `PCROWDATA m_pCrowData;`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L863) **field_declaration** `float m_fACTIONDELAY[SCROWDATA::EMMAXATTACK];`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L865) **field_declaration** `SSKILLFACT m_sSKILLFACT[SKILLFACT_SIZE];`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L867) **field_declaration** `DWORD m_dwHOLDBLOW;`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L869) **field_declaration** `SSTATEBLOW m_sSTATEBLOWS[EMBLOW_MULTI];`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L870) **field_declaration** `float m_fSTATE_MOVE;`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L871) **field_declaration** `float m_fSTATE_DELAY;`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L872) **field_declaration** `float m_fSTATE_DAMAGE;`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L874) **field_declaration** `bool m_bSTATE_PANT;`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L875) **field_declaration** `bool m_bSTATE_STUN;`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L876) **field_declaration** `bool m_bINVISIBLE;`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L877) **field_declaration** `bool m_bRECVISIBLE;`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L879) **field_declaration** `float m_fATTVELO;`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L880) **field_declaration** `float m_fSKILL_MOVE;`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L883) **field_declaration** `int m_nSUM_HIT;`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L884) **field_declaration** `int m_nSUM_AVOID;`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L886) **field_declaration** `int m_nSUM_DEFENSE;`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L887) **field_declaration** `int m_nDX_DAMAGE;`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L889) **field_declaration** `SRESIST m_sSUMRESIST;`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L891) **field_declaration** `int m_nSUM_PIERCE;`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L892) **field_declaration** `float m_fSUM_TARRANGE;`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L895) **field_declaration** `float m_fSUM_SKILL_ATTACKRANGE;`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L896) **field_declaration** `float m_fSUM_SKILL_APPLYRANGE;`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L898) **field_declaration** `float m_fDamageRate;`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L899) **field_declaration** `float m_fDefenseRate;`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L901) **field_declaration** `DAMAGE_SPEC m_sDamageSpec;`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L902) **field_declaration** `DEFENSE_SKILL m_sDefenseSkill;`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L904) **field_declaration** `DWORD m_dwAType;`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L906) **field_declaration** `DWORD m_dwNowHP;`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L907) **field_declaration** `WORD m_wNowMP;`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L908) **field_declaration** `WORD m_wNowSP;`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L910) **field_declaration** `SNATIVEID m_idACTIVESKILL;`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L911) **field_declaration** `WORD m_wACTIVESKILL_LVL;`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L914) **field_declaration** `float m_fIncHP;`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L915) **field_declaration** `float m_fIncMP;`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L916) **field_declaration** `float m_fIncSP;`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L921) **field_declaration** `bool m_bProhibitPotion;`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L922) **field_declaration** `bool m_bProhibitSkill;`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L925) **field_declaration** `CONTINUOUS_DAMAGE_DATA_MAP m_mapContinuousDamage;`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L928) **field_declaration** `bool m_bCurse;`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L929) **field_declaration** `float m_fCurseDamage;`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L932) **field_declaration** `WORD m_wTyrannyOwner;`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L933) **field_declaration** `float m_fTyrannyDamage[TYRANNY_SCHOOL_SIZE];`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L935) **field_declaration** `bool m_bIgnoreDamage;`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L938) **field_declaration** `float m_fBlockBackDamageTime;`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L939) **field_declaration** `bool m_bBlockBackDamage;`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L942) **field_declaration** `bool m_bCaptureTheFlagCrowHide;`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1017) **field_declaration** `void RESET_DATA ();`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1054) **field_declaration** `const char* GETNAME ();`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1070) **field_declaration** `int GETFORCE_LOW () const;`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1071) **field_declaration** `int GETFORCE_HIGH () const;`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1080) **field_declaration** `WORD GETSKILLRANGE_APPLY ( const GLSKILL &sSKILL, const WORD dwLEVEL ) const;`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1082) **field_declaration** `BOOL INIT_DATA ();`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1084) **field_declaration** `BOOL CHECKHIT ( const STARGETID &cTargetID, const GLLandMan* pLandMan );`
- [L1085–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1085-L1086) **field_declaration** `DWORD CALCDAMAGE ( int& rResultDAMAGE, const DWORD dwGaeaID, const STARGETID &cTargetID, const GLLandMan* pLandMan, const GLSKILL* pSkill=NULL, DWORD dwskill_lev=0, DWORD dwWeatherFlag=NULL, DWORD dwDivCount=0 );`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1088) **field_declaration** `DWORD RECEIVE_DAMAGE ( const WORD wDamage );`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1099) **field_declaration** `void UPDATE_DATA ( float fTime, float fElapsedTime, BOOL bClient=FALSE );`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1101) **field_declaration** `void SETACTIVESKILL ( SNATIVEID skill_id, WORD wLevel );`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1103) **field_declaration** `EMSKILLCHECK CHECHSKILL ( DWORD dwAType, bool bNotLearn = false );`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1104) **field_declaration** `void ACCOUNTSKILL ( WORD wStrikeNum );`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1106) **field_declaration** `float GETATTVELO ();`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1107) **field_declaration** `float GETMOVEVELO ();`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1113) **field_declaration** `BOOL CONTINUOUSDAMAGE_EXIST( SNATIVEID _sID );`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1114) **field_declaration** `void CONTINUOUSDAMAGE_INSERT( SCONTINUOUS_DAMAGE_DATA _sDATA );`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1115) **field_declaration** `void CONTINUOUSDAMAGE_DELETE( SNATIVEID _sID );`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1119) **declaration** `EMANI_SUBTYPE CHECK_ANISUB ( SITEM* pRHAND, SITEM* pLHAND );`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1120) **declaration** `EMANI_SUBTYPE CHECK_ATTACK_ANISUB ( SITEM* pRHAND, SITEM* pLHAND );`
- [L1124–1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1124-L1143) **struct_specifier** `SDAMAGELOG`
- [L1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1126) **field_declaration** `DWORD dwUserID;`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1127) **field_declaration** `DWORD dwGaeaID;`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1128) **field_declaration** `DWORD dwDamage;`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1145) **type_definition** `typedef std::map<DWORD, SDAMAGELOG> DAMAGELOG;`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1146) **type_definition** `typedef DAMAGELOG::iterator DAMAGELOG_ITER;`
- [L1164–1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1164-L1180) **struct_specifier** `SDAMAGELOGPARTY`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1166) **field_declaration** `DWORD m_dwPartyID;`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1167) **field_declaration** `DWORD m_dwDamage;`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1181) **type_definition** `typedef std::map<DWORD, SDAMAGELOGPARTY> DAMAGELOGPARTY;`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1182) **type_definition** `typedef DAMAGELOGPARTY::iterator DAMAGELOGPARTY_ITER;`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1256) **declaration** `EMANI_MAINTYPE CHECK_VEHICLE_MAIN( SNATIVEID sVehicleID );`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1257) **declaration** `EMANI_SUBTYPE CHECK_VEHICLE_SUB( EMANI_MAINTYPE emCharMainAni, bool bPassenger = FALSE );`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1260) **declaration** `D3DXVECTOR3 UpdateSkillDirection ( const D3DXVECTOR3 &vMyPos, const D3DXVECTOR3 vMyDir, const SNATIVEID sSKILLID, const D3DXVECTOR3 vTARPOS, const STARID *pTARID );`


## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1) `#ifndef GLOGIXEX_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L2) `#define GLOGIXEX_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L6) `#endif`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L22) `#ifndef GLSKILL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L24) `#endif`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1262) `#endif`


## Function list
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L36) `STARDIST ()` → [`STARDIST`](../../../symbols/6f.md#sym-6f3d706f1b5dd1464756d5435820e582063d5240)
- [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L38-L42) `STARDIST ( const float fDIST, const STARGETID &sTARID )` → [`STARDIST`](../../../symbols/6f.md#sym-6f3d706f1b5dd1464756d5435820e582063d5240)
- [L44–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L44-L47) `bool operator < ( const STARDIST &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L60–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L60-L63) `bool operator() ( const STARGETID &lvalue, const STARGETID &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L65-L68) `bool operator() ( const STARGETID &lvalue, const EMCROW emCROW )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L70–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L70-L73) `bool operator() ( const EMCROW emCROW, const STARGETID &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L82-L86) `SPLAYHOSTILE ()` → [`SPLAYHOSTILE`](../../../symbols/53.md#sym-5337237647fd8c52fa2708f2cf0dbae3745e88e5)
- [L138–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L138-L171) `SSUM_ITEM () : nDefense(0), nAvoidRate(0), nHitRate(0), nHP(0), nMP(0), nSP(0), fIncR_HP(0.0f), fIncR_MP(0.0f), fIncR_SP(0.0f), fInc_HP(0.0f), fInc_MP(0.0f), fInc_SP(0.0f), nPA(0), nSA(0), nMA(0), fIncR_MoveSpeed(0.0f), fIncR_AtkSpeed(0.0f), fIncR_Critical(0.0f), fIncR_CrushingBlow(0.0f), fInc_MoveSpeed(0.0f), fInc_AtkSpeed(0.0f), fInc_Critical(0.0f), fInc_CrushingBlow(0.0f), nHP_Potion_Rate(0), //add directval nMP_Potion_Rate(0),//add directval nSP_Potion_Rate(0),//add directval fRateHit_Per(0.0f), //add directval fRateAvoid_Per(0.0f)//add directval` → [`SSUM_ITEM`](../../../symbols/82.md#sym-82a8196caffdcb6eeacb46a1941eccc243d43862)
- [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L173-L176) `void RESET ()` → [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L226–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L226-L241) `inline WORD VARIATION ( WORD &wNow, const WORD wMax, const int nValue )` → [`VARIATION`](../../../symbols/9f.md#sym-9f2e3d067d3028776ffeba8d29b7b3fa538331d1)
- [L246–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L246-L260) `inline DWORD VARIATION ( DWORD &dwNow, const DWORD dwMax, const int nValue )` → [`VARIATION`](../../../symbols/9f.md#sym-9f2e3d067d3028776ffeba8d29b7b3fa538331d1)
- [L270–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L270-L284) `inline void UPDATE_POINT ( GLPADATA &sPOINT, float &fELP_VAR, const float fVAR, const WORD wLOW_LMT )` → [`UPDATE_POINT`](../../../symbols/8c.md#sym-8cbbf239689ac0bb029b889bb7aa4fc68ac8e3f4)
- [L289–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L289-L301) `inline void UPDATE_POINT ( DWORD &dwNowP, float &fELP_VAR, const DWORD MaxP, const float fVAR, const DWORD dwLOW_LMT )` → [`UPDATE_POINT`](../../../symbols/8c.md#sym-8cbbf239689ac0bb029b889bb7aa4fc68ac8e3f4)
- [L303–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L303-L317) `inline void UPDATE_POINT ( WORD &wNowP, float &fELP_VAR, const WORD MaxP, const float fVAR, const WORD wLOW_LMT )` → [`UPDATE_POINT`](../../../symbols/8c.md#sym-8cbbf239689ac0bb029b889bb7aa4fc68ac8e3f4)
- [L482–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L482-L583) `GLCHARLOGIC () : m_CHARINDEX(GLCI_BRAWLER_M), m_bPassenger(FALSE), m_dwHOLDBLOW(NULL), m_bSTATEBLOW(FALSE), m_fSTATE_MOVE(1.0f), m_fSTATE_DELAY(1.0f), m_fSTATE_DAMAGE(1.0f), m_bSTATE_PANT(false), m_bSTATE_STUN(false), m_bINVISIBLE(false), m_bRECVISIBLE(false), m_fHP_RATE(0), m_fMP_RATE(0), m_fSP_RATE(0), m_fSKILL_MOVE(0.0f), m_fOPTION_MOVE(0.0f), m_wSUM_AP(0), m_wSUM_DP(0), m_wSUM_PA(0), m_wSUM_SA(0), m_wSUM_MA(0), m_nSUM_PIERCE(0), m_fSUM_TARRANGE(0), /*skill range spec logic, Juver, 2017/06/06 */ m_fSUM_SKILL_ATTACKRANGE(0.0f), m_fSUM_SKILL_APPLYRANGE(0.0f), m_nHIT(0), m_nSUM_HIT(0), m_nAVOID(0), m_nSUM_AVOID(0), m_wACCEPTP(0), m_wSUM_DisSP(0), m_nDEFENSE(0), m_fDamageRate(1.0f), m_fDefenseRate(1.0f), m_fINCR_HP(0.0f), m_fINCR_MP(0.0f), m_fINCR_SP(0.0f), m_fIncHP(0.0f), m_fIncMP(0.0f), m_fIncSP(0.0f), m_fATTVELO(0.0f), m_wATTRANGE(4), m_wSUM_ATTRANGE(4), m_fSKILLDELAY(0.0f), m_fEXP_RATE(1), m_fGEN_RATE(1), m_emITEM_ATT(ITEMATT_NOTHING), m_emANISUBTYPE(AN_SUB_NONE), m_idACTIVESKILL(NATIVEID_NULL()), m_emANIMAINSKILL(AN_NONE), m_emANISUBSKILL(AN_SUB_NONE), m_bUseArmSub(FALSE), m_bVehicle(FALSE), m_fVehicleSpeedRate( 0.0f ), m_fVehicleSpeedVol( 0.0f ), m_bSafeZone(false), m_bProhibitPotion(false), /*prohibit potion skill logic, Juver, 2017/06/06 */ m_bProhibitSkill(false), /*prohibit skill logic, Juver, 2017/06/06 */ /*curse skill logic, Juver, 2017/06/10 */ m_bCurse(false), m_fCurseDamage(0.0f), /*vehicle booster system, Juver, 2017/08/11 */ m_bBoosterCharge(false), m_bBoosterStart(false), m_fBoosterTimer(0.0f), m_nSummonTime(0), /*summon time, Juver, 2017/12/12 */ m_bIgnoreDamage(false), /*ignore damage, Juver, 2017/12/12 */ /*block back damage, Juver, 2017/12/12 */ m_fBlockBackDamageTime(0.0f), m_bBlockBackDamage(false), m_wAutoPotsAttemptCount(0), m_fAutoPotsAttemptTimer(0.0f)` → [`GLCHARLOGIC`](../../../symbols/5b.md#sym-5b8fa22565507720ffbcc92aff029ba59232f7f1)
- [L585–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L585-L588) `~GLCHARLOGIC ()` → [`~GLCHARLOGIC`](../../../symbols/e4.md#sym-e49bb4973adfa7486be1b8c5446a6c37e99846fe)
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L590) `float GetQuestionTime()` → [`GetQuestionTime`](../../../symbols/8c.md#sym-8cd11c88c810807fe48ac3a204ceb33bf5fb4781)
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L591) `float GetPKComboCountTime()` → [`GetPKComboCountTime`](../../../symbols/5d.md#sym-5d42afafa8bb43efca0fa3d4cb8a859221767564)
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L594) `EMCROW GETCROW () const` → [`GETCROW`](../../../symbols/85.md#sym-85025ac0c6cf40f857c0b6226a5aef046746af4b)
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L595) `WORD GETLEVEL () const` → [`GETLEVEL`](../../../symbols/34.md#sym-34567fcb8853fe990374215c3ae8b74a7564c719)
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L597) `DWORD GETHP () const` → [`GETHP`](../../../symbols/9c.md#sym-9c1787d7d7dbfba690918b06f247cff3363f4997)
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L598) `DWORD GETMAXHP () const` → [`GETMAXHP`](../../../symbols/f2.md#sym-f2070a942f6563646b7ead593aaa65e66a8ccf91)
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L600) `int GETMP () const` → [`GETMP`](../../../symbols/0f.md#sym-0ff9a22d42c11803fd74b77dfa6f31b365a74a35)
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L601) `int GETMAXMP () const` → [`GETMAXMP`](../../../symbols/e5.md#sym-e57b4361d882262dfebdeeb196149718c0a6f4e6)
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L603) `int GETSP () const` → [`GETSP`](../../../symbols/e6.md#sym-e6640dac9e12567f61c67474ecdae8fee416f25a)
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L604) `int GETMAXSP () const` → [`GETMAXSP`](../../../symbols/b1.md#sym-b196150588dc37674fae160c77ae56ed48ae1978)
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L607) `int GETCP () const` → [`GETCP`](../../../symbols/ab.md#sym-ab76a6f34cbfc10f1b69d0ab73f93755d2c239ca)
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L608) `int GETMAXCP () const` → [`GETMAXCP`](../../../symbols/ed.md#sym-ed8b040b29dc29be46a7bbaf23ad3a415036c6ba)
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L610) `int GETHIT () const` → [`GETHIT`](../../../symbols/8d.md#sym-8d2b060a17406e7abd1869ee4653d957f353c731)
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L611) `int GETAVOID () const` → [`GETAVOID`](../../../symbols/76.md#sym-7644307d8eb8d3d150c547db839b51db47cf4b4e)
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L612) `EMBRIGHT GETBRIGHT () const` → [`GETBRIGHT`](../../../symbols/b2.md#sym-b2178249c954c8f3fbad30dac652beb6642ca1ea)
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L613) `int GETBRIGHTPER () const` → [`GETBRIGHTPER`](../../../symbols/10.md#sym-105487601af01ea64fc83e09512c94a53f6645e9)
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L614) `int GETFORCE_LOW () const` → [`GETFORCE_LOW`](../../../symbols/40.md#sym-40dff121c8bea5633effcc54e2f64fda17c5021f)
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L615) `int GETFORCE_HIGH () const` → [`GETFORCE_HIGH`](../../../symbols/f8.md#sym-f8d0cc650a1c1dc31d2e8529c779c2f1092e3b73)
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L616) `int GETDEFENSE () const` → [`GETDEFENSE`](../../../symbols/9c.md#sym-9c102334dbde836a28eda731ad8ff8be4a2b1f4f)
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L618) `float GETSUM_TARRANGE () const` → [`GETSUM_TARRANGE`](../../../symbols/cd.md#sym-cdef892a785a54d949d7a13d627d317d229c9028)
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L619) `int GETSUM_PIERCE () const` → [`GETSUM_PIERCE`](../../../symbols/4c.md#sym-4c45ef320aa6161ca6d6f98436a8458de8aede08)
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L621) `WORD GETBODYRADIUS () const` → [`GETBODYRADIUS`](../../../symbols/d7.md#sym-d704dec4514a2b360f5914f1cecc519aa83cbbdb)
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L622) `WORD GETATTACKRANGE () const` → [`GETATTACKRANGE`](../../../symbols/90.md#sym-90ea80cfc20e3a0784184e050eb6c19ac30c8d4e)
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L630) `void SetUseArmSub( BOOL bSub )` → [`SetUseArmSub`](../../../symbols/3a.md#sym-3a5de09714a006b7f7a42483b1711cc3cdeba4ba)
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L631) `BOOL IsUseArmSub() const` → [`IsUseArmSub`](../../../symbols/00.md#sym-000943280a4c272d7328d468e25d9f723ad99ce1)
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L638) `bool IsDefenseSkill()` → [`IsDefenseSkill`](../../../symbols/13.md#sym-13741e89234dca07cc668aef6a068fb647c39d5e)
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L639) `void SetDefenseSkill(bool bDefense)` → [`SetDefenseSkill`](../../../symbols/3b.md#sym-3b9663e18d032032606dcbd5b52acb4cc2dfb027)
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L645) `const SITEMCUSTOM& GET_SLOT_ITEM ( EMSLOT _slot )` → [`GET_SLOT_ITEM`](../../../symbols/48.md#sym-489178eed4259c34111d5516c96168adb22d64ea)
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L646) `const SNATIVEID& GET_SLOT_NID ( EMSLOT _slot )` → [`GET_SLOT_NID`](../../../symbols/e6.md#sym-e6cd3b6588789313504790ec9e48c7baa7760097)
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L647) `SITEM* GET_SLOT_ITEMDATA ( EMSLOT _slot )` → [`GET_SLOT_ITEMDATA`](../../../symbols/23.md#sym-234f89197d60e0b0c1f014bba8531395a6814fb4)
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L652) `const SITEMCUSTOM& GET_HOLD_ITEM ()` → [`GET_HOLD_ITEM`](../../../symbols/31.md#sym-31812b03c2be2816b0cbc9d0e5c1f4ebd3279442)
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L653) `BOOL VALID_HOLD_ITEM ()` → [`VALID_HOLD_ITEM`](../../../symbols/5a.md#sym-5a62fa98748627f035fb25558f8146ddb4e79834)
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L656) `const SITEMCUSTOM& GET_HOLDARRAY_ITEM (int nIndex)` → [`GET_HOLDARRAY_ITEM`](../../../symbols/aa.md#sym-aae5358f7202b5b518ee8ddc6a7161e6dfeaf73c)
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L657) `BOOL VALID_HOLDARRAY_ITEM (int nIndex)` → [`VALID_HOLDARRAY_ITEM`](../../../symbols/ca.md#sym-ca10a548f739e5c7b903a377cfbb1548219bc479)
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L817) `BOOL ISSTATEBLOW ()` → [`ISSTATEBLOW`](../../../symbols/87.md#sym-871830a4858de7ce07ed7a39fedf2497016d48b3)
- [L818–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L818-L822) `void DISABLESKEFF ( int i )` → [`DISABLESKEFF`](../../../symbols/f4.md#sym-f4cac630e1caa98de7f88e7830ed45843a8000c7)
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L823) `void DISABLEBLOW ( int i )` → [`DISABLEBLOW`](../../../symbols/09.md#sym-097c94d4299e79489cf9c273ae9d56c61583e550)
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L824) `void RESETAGESKEFF ( int i )` → [`RESETAGESKEFF`](../../../symbols/9c.md#sym-9c54f2ec981c0dda9c93f05feeebc3faf37e5516)
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L825) `void RESETAGEBLOW ( int i )` → [`RESETAGEBLOW`](../../../symbols/33.md#sym-33db1749041fde4f67c88fefdb6b0334ecd82b9b)
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L834) `SNATIVEID GETACTIVESKILL ()` → [`GETACTIVESKILL`](../../../symbols/31.md#sym-31a91ec0652491c68f2c34efc2b0d952b9baacd3)
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L853) `virtual void ReSelectAnimation ()` → [`ReSelectAnimation`](../../../symbols/0a.md#sym-0a8eae95ec6b2748f0bcebee3823c1e5ad9508f2)
- [L944–1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L944-L1015) `GLCROWLOGIC () : m_sNativeID(0,0), m_pCrowData(NULL), m_dwHOLDBLOW(NULL), m_fSTATE_MOVE(1.0f), m_fSTATE_DELAY(1.0f), m_fSTATE_DAMAGE(1.0f), m_bSTATE_PANT(false), m_bSTATE_STUN(false), m_bINVISIBLE(false), m_bRECVISIBLE(false), m_fATTVELO(0.0f), m_fSKILL_MOVE(0.0f), m_nSUM_HIT(0), m_nSUM_AVOID(0), m_nSUM_DEFENSE(0), m_nDX_DAMAGE(0), m_fSUM_TARRANGE(0), m_nSUM_PIERCE(0), /*skill range spec logic, Juver, 2017/06/06 */ m_fSUM_SKILL_ATTACKRANGE(0.0f), m_fSUM_SKILL_APPLYRANGE(0.0f), m_fDamageRate(1.0f), m_fDefenseRate(1.0f), m_dwAType(0), m_dwNowHP(0), m_wNowMP(0), m_wNowSP(0), m_idACTIVESKILL(false), m_wACTIVESKILL_LVL(0), m_fIncHP(0.0f), m_fIncMP(0.0f), m_fIncSP(0.0f), m_bProhibitPotion(false), /*prohibit potion skill logic, Juver, 2017/06/06 */ m_bProhibitSkill(false), /*prohibit skill logic, Juver, 2017/06/06 */ /*curse skill logic, Juver, 2017/06/10 */ m_bCurse(false), m_fCurseDamage(0.0f), m_bIgnoreDamage(false), /*ignore damage, Juver, 2017/12/12 */ /*block back damage, Juver, 2017/12/12 */ m_fBlockBackDamageTime(0.0f), m_bBlockBackDamage(false), /*pvp tyranny, Juver, 2017/08/25 */ m_wTyrannyOwner(TYRANNY_SCHOOL_SIZE), /*pvp capture the flag, Juver, 2018/02/06 */ m_bCaptureTheFlagCrowHide(false)` → [`GLCROWLOGIC`](../../../symbols/af.md#sym-af0f2fc88c96621219837448471093019cc028b2)
- [L1019–1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1019-L1028) `bool VALIDACTION ()` → [`VALIDACTION`](../../../symbols/39.md#sym-395b0dfc0d05809d4da9366305a5c4b01fcb6ef1)
- [L1030–1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1030-L1039) `bool VALIDSKILL ()` → [`VALIDSKILL`](../../../symbols/33.md#sym-33736d923ee5f093b0b5090ebd01553b940c390e)
- [L1041–1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1041-L1050) `bool VALIDATTACK ()` → [`VALIDATTACK`](../../../symbols/a5.md#sym-a524d826df9abf2e1bdabf41d184fd1feac2838c)
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1052) `EMCROW GETCROW () const` → [`GETCROW`](../../../symbols/85.md#sym-85025ac0c6cf40f857c0b6226a5aef046746af4b)
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1053) `WORD GETLEVEL () const` → [`GETLEVEL`](../../../symbols/34.md#sym-34567fcb8853fe990374215c3ae8b74a7564c719)
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1056) `DWORD GETHP () const` → [`GETHP`](../../../symbols/9c.md#sym-9c1787d7d7dbfba690918b06f247cff3363f4997)
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1057) `DWORD GETMAXHP () const` → [`GETMAXHP`](../../../symbols/f2.md#sym-f2070a942f6563646b7ead593aaa65e66a8ccf91)
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1059) `int GETMP () const` → [`GETMP`](../../../symbols/0f.md#sym-0ff9a22d42c11803fd74b77dfa6f31b365a74a35)
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1060) `int GETMAXMP () const` → [`GETMAXMP`](../../../symbols/e5.md#sym-e57b4361d882262dfebdeeb196149718c0a6f4e6)
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1062) `int GETSP () const` → [`GETSP`](../../../symbols/e6.md#sym-e6640dac9e12567f61c67474ecdae8fee416f25a)
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1063) `int GETMAXSP () const` → [`GETMAXSP`](../../../symbols/b1.md#sym-b196150588dc37674fae160c77ae56ed48ae1978)
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1065) `int GETHIT () const` → [`GETHIT`](../../../symbols/8d.md#sym-8d2b060a17406e7abd1869ee4653d957f353c731)
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1066) `int GETAVOID () const` → [`GETAVOID`](../../../symbols/76.md#sym-7644307d8eb8d3d150c547db839b51db47cf4b4e)
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1068) `EMBRIGHT GETBRIGHT () const` → [`GETBRIGHT`](../../../symbols/b2.md#sym-b2178249c954c8f3fbad30dac652beb6642ca1ea)
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1072) `int GETDEFENSE () const` → [`GETDEFENSE`](../../../symbols/9c.md#sym-9c102334dbde836a28eda731ad8ff8be4a2b1f4f)
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1074) `float GETSUM_TARRANGE () const` → [`GETSUM_TARRANGE`](../../../symbols/cd.md#sym-cdef892a785a54d949d7a13d627d317d229c9028)
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1075) `int GETSUM_PIERCE () const` → [`GETSUM_PIERCE`](../../../symbols/4c.md#sym-4c45ef320aa6161ca6d6f98436a8458de8aede08)
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1077) `WORD GETBODYRADIUS () const` → [`GETBODYRADIUS`](../../../symbols/d7.md#sym-d704dec4514a2b360f5914f1cecc519aa83cbbdb)
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1078) `WORD GETATTACKRANGE () const` → [`GETATTACKRANGE`](../../../symbols/90.md#sym-90ea80cfc20e3a0784184e050eb6c19ac30c8d4e)
- [L1091–1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1091-L1095) `void DISABLESKEFF ( int i )` → [`DISABLESKEFF`](../../../symbols/f4.md#sym-f4cac630e1caa98de7f88e7830ed45843a8000c7)
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1097) `void DISABLEBLOW ( int i )` → [`DISABLEBLOW`](../../../symbols/09.md#sym-097c94d4299e79489cf9c273ae9d56c61583e550)
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1102) `SNATIVEID GETACTIVESKILL ()` → [`GETACTIVESKILL`](../../../symbols/31.md#sym-31a91ec0652491c68f2c34efc2b0d952b9baacd3)
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1109) `bool IsDefenseSkill()` → [`IsDefenseSkill`](../../../symbols/13.md#sym-13741e89234dca07cc668aef6a068fb647c39d5e)
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1110) `void SetDefenseSkill(bool bDefense)` → [`SetDefenseSkill`](../../../symbols/3b.md#sym-3b9663e18d032032606dcbd5b52acb4cc2dfb027)
- [L1130–1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1130-L1135) `SDAMAGELOG () : dwUserID(0) , dwGaeaID(0) , dwDamage(0)` → [`SDAMAGELOG`](../../../symbols/84.md#sym-841e09dd75556b0cf6ddbfc0871fca977e5fef83)
- [L1137–1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1137-L1142) `SDAMAGELOG ( DWORD dwuserid, DWORD dwgaeaid, DWORD dwdamage ) : dwUserID(dwuserid) , dwGaeaID(dwgaeaid) , dwDamage(dwdamage)` → [`SDAMAGELOG`](../../../symbols/84.md#sym-841e09dd75556b0cf6ddbfc0871fca977e5fef83)
- [L1148–1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1148-L1160) `inline void AddDamageLog ( DAMAGELOG &cDamageLog, DWORD dwGaeaID, DWORD dwUserID, DWORD dwDamage )` → [`AddDamageLog`](../../../symbols/c5.md#sym-c5aa61e34818e7fb37bd2b7d9ab0d7025ba1773f)
- [L1169–1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1169-L1173) `SDAMAGELOGPARTY() : m_dwPartyID(0) , m_dwDamage(0)` → [`SDAMAGELOGPARTY`](../../../symbols/1d.md#sym-1dfac37d0857f272f3fd85845b74a01f5b07014c)
- [L1175–1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1175-L1179) `SDAMAGELOGPARTY(DWORD dwPartyID, DWORD dwDamage) : m_dwPartyID(dwPartyID) , m_dwDamage(dwDamage)` → [`SDAMAGELOGPARTY`](../../../symbols/1d.md#sym-1dfac37d0857f272f3fd85845b74a01f5b07014c)
- [L1184–1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1184-L1200) `inline void AddDamageLogParty(DAMAGELOGPARTY &cDamageLogParty, DWORD dwPartyID, DWORD dwDamage)` → [`AddDamageLogParty`](../../../symbols/68.md#sym-6896528382dce8a09293b2f7e2c52060809cb547)
- [L1202–1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1202-L1253) `inline bool CHECHSKILL_ITEM ( GLSKILL_ATT emSKILL, GLITEM_ATT emITEM )` → [`CHECHSKILL_ITEM`](../../../symbols/76.md#sym-76512a26f230a4240d39bf39d2aeba7e2ca50164)


### STARDIST — [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L36)

`STARDIST ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### STARDIST — [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L38-L42)

`STARDIST ( const float fDIST, const STARGETID &sTARID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L40) **assignment_expression** `m_fDIST = fDIST`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L41) **assignment_expression** `m_sTARGETID = sTARID`


### operator < — [L44–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L44-L47)

`bool operator < ( const STARDIST &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L46) **binary_expression** `m_fDIST < rvalue.m_fDIST`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L46) **return_statement** `return m_fDIST < rvalue.m_fDIST;`


### operator() — [L60–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L60-L63)

`bool operator() ( const STARGETID &lvalue, const STARGETID &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L62) **binary_expression** `lvalue.emCrow < rvalue.emCrow`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L62) **return_statement** `return lvalue.emCrow < rvalue.emCrow;`


### operator() — [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L65-L68)

`bool operator() ( const STARGETID &lvalue, const EMCROW emCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L67) **binary_expression** `lvalue.emCrow < emCROW`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L67) **return_statement** `return lvalue.emCrow < emCROW;`


### operator() — [L70–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L70-L73)

`bool operator() ( const EMCROW emCROW, const STARGETID &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L72) **binary_expression** `emCROW < rvalue.emCrow`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L72) **return_statement** `return emCROW < rvalue.emCrow;`


### SPLAYHOSTILE — [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L82-L86)

`SPLAYHOSTILE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L84) **assignment_expression** `bBAD = FALSE`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L85) **assignment_expression** `fTIME = 0`


### SSUM_ITEM — [L138–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L138-L171)

`SSUM_ITEM () : nDefense(0), nAvoidRate(0), nHitRate(0), nHP(0), nMP(0), nSP(0), fIncR_HP(0.0f), fIncR_MP(0.0f), fIncR_SP(0.0f), fInc_HP(0.0f), fInc_MP(0.0f), fInc_SP(0.0f), nPA(0), nSA(0), nMA(0), fIncR_MoveSpeed(0.0f), fIncR_AtkSpeed(0.0f), fIncR_Critical(0.0f), fIncR_CrushingBlow(0.0f), fInc_MoveSpeed(0.0f), fInc_AtkSpeed(0.0f), fInc_Critical(0.0f), fInc_CrushingBlow(0.0f), nHP_Potion_Rate(0), //add directval nMP_Potion_Rate(0),//add directval nSP_Potion_Rate(0),//add directval fRateHit_Per(0.0f), //add directval fRateAvoid_Per(0.0f)//add directval`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### RESET — [L173–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L173-L176)

`void RESET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L175) **assignment_expression** `*this = SSUM_ITEM()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L175) **call_expression** `SSUM_ITEM()`


### VARIATION — [L226–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L226-L241)

`inline WORD VARIATION ( WORD &wNow, const WORD wMax, const int nValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L228) **call_expression** `int(wNow)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L228) **init_declarator** `nOld = int(wNow)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L230) **binary_expression** `nOld + nValue`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L230) **init_declarator** `nNew = nOld + nValue`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L233) **assignment_expression** `nNew = 0`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L233) **binary_expression** `nNew < 0`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L233) **if_statement** `if ( nNew < 0 )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L234) **assignment_expression** `nNew = USHRT_MAX`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L234) **binary_expression** `nNew > USHRT_MAX`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L234) **if_statement** `if ( nNew > USHRT_MAX )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L236) **assignment_expression** `wNow = nNew`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L237) **assignment_expression** `wNow = wMax`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L237) **binary_expression** `wNow >= wMax`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L237) **if_statement** `if ( wNow >= wMax )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L239) **binary_expression** `nOld-int(wNow)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L239) **call_expression** `abs(nOld-int(wNow))`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L239) **call_expression** `int(wNow)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L239) **cast_expression** `(WORD) abs(nOld-int(wNow))`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L239) **init_declarator** `wDX = (WORD) abs(nOld-int(wNow))`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L240) **return_statement** `return wDX;`


### VARIATION — [L246–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L246-L260)

`inline DWORD VARIATION ( DWORD &dwNow, const DWORD dwMax, const int nValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L248) **call_expression** `int(dwNow)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L248) **init_declarator** `nOld = int(dwNow)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L250) **binary_expression** `nOld + nValue`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L250) **init_declarator** `nNew = nOld + nValue`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L253) **assignment_expression** `nNew = 0`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L253) **binary_expression** `nNew < 0`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L253) **if_statement** `if ( nNew < 0 )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L255) **assignment_expression** `dwNow = nNew`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L256) **assignment_expression** `dwNow = dwMax`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L256) **binary_expression** `dwNow >= dwMax`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L256) **if_statement** `if ( dwNow >= dwMax )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L258) **binary_expression** `nOld-int(dwNow)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L258) **call_expression** `abs(nOld-int(dwNow))`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L258) **call_expression** `int(dwNow)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L258) **cast_expression** `(DWORD) abs(nOld-int(dwNow))`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L258) **init_declarator** `dwDX = (DWORD) abs(nOld-int(dwNow))`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L259) **return_statement** `return dwDX;`


### UPDATE_POINT — [L270–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L270-L284)

`inline void UPDATE_POINT ( GLPADATA &sPOINT, float &fELP_VAR, const float fVAR, const WORD wLOW_LMT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L272) **assignment_expression** `fELP_VAR += fVAR`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L273) **binary_expression** `int(sPOINT.wNow) + int(fELP_VAR)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L273) **call_expression** `int(fELP_VAR)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L273) **call_expression** `int(sPOINT.wNow)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L273) **init_declarator** `nNEWP = int(sPOINT.wNow) + int(fELP_VAR)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L274) **assignment_expression** `fELP_VAR -= int(fELP_VAR)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L274) **call_expression** `int(fELP_VAR)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L277) **assignment_expression** `nNEWP = 0`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L277) **binary_expression** `nNEWP < 0`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L277) **if_statement** `if ( nNEWP < 0 )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L278) **assignment_expression** `nNEWP = USHRT_MAX`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L278) **binary_expression** `nNEWP > USHRT_MAX`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L278) **if_statement** `if ( nNEWP > USHRT_MAX )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L280) **assignment_expression** `nNEWP = wLOW_LMT`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L280) **binary_expression** `nNEWP < wLOW_LMT`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L280) **if_statement** `if ( nNEWP < wLOW_LMT )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L282) **assignment_expression** `sPOINT.wNow = nNEWP`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L283) **call_expression** `sPOINT.LIMIT ()`


### UPDATE_POINT — [L289–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L289-L301)

`inline void UPDATE_POINT ( DWORD &dwNowP, float &fELP_VAR, const DWORD MaxP, const float fVAR, const DWORD dwLOW_LMT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L291) **assignment_expression** `fELP_VAR += fVAR`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L292) **binary_expression** `int(dwNowP) + int(fELP_VAR)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L292) **call_expression** `int(dwNowP)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L292) **call_expression** `int(fELP_VAR)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L292) **init_declarator** `nNEWP = int(dwNowP) + int(fELP_VAR)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L293) **assignment_expression** `fELP_VAR -= int(fELP_VAR)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L293) **call_expression** `int(fELP_VAR)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L296) **assignment_expression** `nNEWP = 0`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L296) **binary_expression** `nNEWP < 0`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L296) **if_statement** `if ( nNEWP < 0 )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L297) **assignment_expression** `nNEWP = dwLOW_LMT`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L297) **binary_expression** `nNEWP < (int)dwLOW_LMT`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L297) **cast_expression** `(int)dwLOW_LMT`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L297) **if_statement** `if ( nNEWP < (int)dwLOW_LMT )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L299) **assignment_expression** `dwNowP = nNEWP`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L300) **assignment_expression** `dwNowP = MaxP`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L300) **binary_expression** `dwNowP > MaxP`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L300) **if_statement** `if ( dwNowP > MaxP )`


### UPDATE_POINT — [L303–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L303-L317)

`inline void UPDATE_POINT ( WORD &wNowP, float &fELP_VAR, const WORD MaxP, const float fVAR, const WORD wLOW_LMT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L305) **assignment_expression** `fELP_VAR += fVAR`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L306) **binary_expression** `int(wNowP) + int(fELP_VAR)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L306) **call_expression** `int(fELP_VAR)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L306) **call_expression** `int(wNowP)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L306) **init_declarator** `nNEWP = int(wNowP) + int(fELP_VAR)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L307) **assignment_expression** `fELP_VAR -= int(fELP_VAR)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L307) **call_expression** `int(fELP_VAR)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L310) **assignment_expression** `nNEWP = 0`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L310) **binary_expression** `nNEWP < 0`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L310) **if_statement** `if ( nNEWP < 0 )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L311) **assignment_expression** `nNEWP = USHRT_MAX`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L311) **binary_expression** `nNEWP > USHRT_MAX`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L311) **if_statement** `if ( nNEWP > USHRT_MAX )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L313) **assignment_expression** `nNEWP = wLOW_LMT`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L313) **binary_expression** `nNEWP < wLOW_LMT`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L313) **if_statement** `if ( nNEWP < wLOW_LMT )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L315) **assignment_expression** `wNowP = nNEWP`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L316) **assignment_expression** `wNowP = MaxP`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L316) **binary_expression** `wNowP > MaxP`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L316) **if_statement** `if ( wNowP > MaxP )`


### GLCHARLOGIC — [L482–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L482-L583)

`GLCHARLOGIC () : m_CHARINDEX(GLCI_BRAWLER_M), m_bPassenger(FALSE), m_dwHOLDBLOW(NULL), m_bSTATEBLOW(FALSE), m_fSTATE_MOVE(1.0f), m_fSTATE_DELAY(1.0f), m_fSTATE_DAMAGE(1.0f), m_bSTATE_PANT(false), m_bSTATE_STUN(false), m_bINVISIBLE(false), m_bRECVISIBLE(false), m_fHP_RATE(0), m_fMP_RATE(0), m_fSP_RATE(0), m_fSKILL_MOVE(0.0f), m_fOPTION_MOVE(0.0f), m_wSUM_AP(0), m_wSUM_DP(0), m_wSUM_PA(0), m_wSUM_SA(0), m_wSUM_MA(0), m_nSUM_PIERCE(0), m_fSUM_TARRANGE(0), /*skill range spec logic, Juver, 2017/06/06 */ m_fSUM_SKILL_ATTACKRANGE(0.0f), m_fSUM_SKILL_APPLYRANGE(0.0f), m_nHIT(0), m_nSUM_HIT(0), m_nAVOID(0), m_nSUM_AVOID(0), m_wACCEPTP(0), m_wSUM_DisSP(0), m_nDEFENSE(0), m_fDamageRate(1.0f), m_fDefenseRate(1.0f), m_fINCR_HP(0.0f), m_fINCR_MP(0.0f), m_fINCR_SP(0.0f), m_fIncHP(0.0f), m_fIncMP(0.0f), m_fIncSP(0.0f), m_fATTVELO(0.0f), m_wATTRANGE(4), m_wSUM_ATTRANGE(4), m_fSKILLDELAY(0.0f), m_fEXP_RATE(1), m_fGEN_RATE(1), m_emITEM_ATT(ITEMATT_NOTHING), m_emANISUBTYPE(AN_SUB_NONE), m_idACTIVESKILL(NATIVEID_NULL()), m_emANIMAINSKILL(AN_NONE), m_emANISUBSKILL(AN_SUB_NONE), m_bUseArmSub(FALSE), m_bVehicle(FALSE), m_fVehicleSpeedRate( 0.0f ), m_fVehicleSpeedVol( 0.0f ), m_bSafeZone(false), m_bProhibitPotion(false), /*prohibit potion skill logic, Juver, 2017/06/06 */ m_bProhibitSkill(false), /*prohibit skill logic, Juver, 2017/06/06 */ /*curse skill logic, Juver, 2017/06/10 */ m_bCurse(false), m_fCurseDamage(0.0f), /*vehicle booster system, Juver, 2017/08/11 */ m_bBoosterCharge(false), m_bBoosterStart(false), m_fBoosterTimer(0.0f), m_nSummonTime(0), /*summon time, Juver, 2017/12/12 */ m_bIgnoreDamage(false), /*ignore damage, Juver, 2017/12/12 */ /*block back damage, Juver, 2017/12/12 */ m_fBlockBackDamageTime(0.0f), m_bBlockBackDamage(false), m_wAutoPotsAttemptCount(0), m_fAutoPotsAttemptTimer(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L550) **call_expression** `NATIVEID_NULL()`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L582) **binary_expression** `sizeof(SITEM*)*SLOT_TSIZE`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L582) **call_expression** `memset ( m_pITEMS, 0x00, sizeof(SITEM*)*SLOT_TSIZE )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L582) **sizeof_expression** `sizeof(SITEM*)`


### ~GLCHARLOGIC — [L585–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L585-L588)

`~GLCHARLOGIC ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L587) **call_expression** `DEL_PLAYHOSTILE_ALL()`


### GetQuestionTime — [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L590)

`float GetQuestionTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L590) **return_statement** `return m_sQITEMFACT.fTime;`


### GetPKComboCountTime — [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L591)

`float GetPKComboCountTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L591) **return_statement** `return m_sPKCOMBOCOUNT.fTime;`


### GETCROW — [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L594)

`EMCROW GETCROW () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L594) **return_statement** `return CROW_PC;`


### GETLEVEL — [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L595)

`WORD GETLEVEL () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L595) **return_statement** `return m_wLevel;`


### GETHP — [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L597)

`DWORD GETHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L597) **return_statement** `return m_sHP.wNow;`


### GETMAXHP — [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L598)

`DWORD GETMAXHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L598) **return_statement** `return m_sHP.wMax;`


### GETMP — [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L600)

`int GETMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L600) **return_statement** `return m_sMP.wNow;`


### GETMAXMP — [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L601)

`int GETMAXMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L601) **return_statement** `return m_sMP.wMax;`


### GETSP — [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L603)

`int GETSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L603) **return_statement** `return m_sSP.wNow;`


### GETMAXSP — [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L604)

`int GETMAXSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L604) **return_statement** `return m_sSP.wMax;`


### GETCP — [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L607)

`int GETCP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L607) **return_statement** `return m_sCombatPoint.wNow;`


### GETMAXCP — [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L608)

`int GETMAXCP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L608) **return_statement** `return m_sCombatPoint.wMax;`


### GETHIT — [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L610)

`int GETHIT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L610) **return_statement** `return m_nSUM_HIT;`


### GETAVOID — [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L611)

`int GETAVOID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L611) **return_statement** `return m_nSUM_AVOID;`


### GETBRIGHT — [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L612)

`EMBRIGHT GETBRIGHT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L612) **binary_expression** `m_nBright<0`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L612) **if_statement** `if(m_nBright<0)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L612) **return_statement** `return BRIGHT_DARK;`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L612) **return_statement** `return BRIGHT_LIGHT;`


### GETBRIGHTPER — [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L613)

`int GETBRIGHTPER () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L613) **return_statement** `return m_nBright;`


### GETFORCE_LOW — [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L614)

`int GETFORCE_LOW () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L614) **return_statement** `return m_gdDAMAGE_PHYSIC.wLow;`


### GETFORCE_HIGH — [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L615)

`int GETFORCE_HIGH () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L615) **return_statement** `return m_gdDAMAGE_PHYSIC.wHigh;`


### GETDEFENSE — [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L616)

`int GETDEFENSE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L616) **return_statement** `return m_nDEFENSE_SKILL;`


### GETSUM_TARRANGE — [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L618)

`float GETSUM_TARRANGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L618) **return_statement** `return m_fSUM_TARRANGE;`


### GETSUM_PIERCE — [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L619)

`int GETSUM_PIERCE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L619) **return_statement** `return m_nSUM_PIERCE;`


### GETBODYRADIUS — [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L621)

`WORD GETBODYRADIUS () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L621) **return_statement** `return GLCONST_CHAR::wBODYRADIUS;`


### GETATTACKRANGE — [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L622)

`WORD GETATTACKRANGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L622) **return_statement** `return m_wSUM_ATTRANGE;`


### SetUseArmSub — [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L630)

`void SetUseArmSub( BOOL bSub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L630) **assignment_expression** `m_bUseArmSub = bSub`


### IsUseArmSub — [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L631)

`BOOL IsUseArmSub() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L631) **return_statement** `return m_bUseArmSub;`


### IsDefenseSkill — [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L638)

`bool IsDefenseSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L638) **return_statement** `return m_sDefenseSkill.m_bActive;`


### SetDefenseSkill — [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L639)

`void SetDefenseSkill(bool bDefense)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L639) **assignment_expression** `m_sDefenseSkill.m_bActive = bDefense`


### GET_SLOT_ITEM — [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L645)

`const SITEMCUSTOM& GET_SLOT_ITEM ( EMSLOT _slot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L645) **return_statement** `return m_PutOnItems[_slot];`


### GET_SLOT_NID — [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L646)

`const SNATIVEID& GET_SLOT_NID ( EMSLOT _slot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L646) **return_statement** `return m_PutOnItems[_slot].sNativeID;`


### GET_SLOT_ITEMDATA — [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L647)

`SITEM* GET_SLOT_ITEMDATA ( EMSLOT _slot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L647) **return_statement** `return m_pITEMS[_slot];`


### GET_HOLD_ITEM — [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L652)

`const SITEMCUSTOM& GET_HOLD_ITEM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L652) **return_statement** `return m_PutOnItems[SLOT_HOLD];`


### VALID_HOLD_ITEM — [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L653)

`BOOL VALID_HOLD_ITEM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L653) **binary_expression** `GET_HOLD_ITEM().sNativeID!=NATIVEID_NULL()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L653) **call_expression** `GET_HOLD_ITEM()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L653) **call_expression** `NATIVEID_NULL()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L653) **return_statement** `return GET_HOLD_ITEM().sNativeID!=NATIVEID_NULL();`


### GET_HOLDARRAY_ITEM — [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L656)

`const SITEMCUSTOM& GET_HOLDARRAY_ITEM (int nIndex)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L656) **return_statement** `return m_pHoldArray[nIndex];`


### VALID_HOLDARRAY_ITEM — [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L657)

`BOOL VALID_HOLDARRAY_ITEM (int nIndex)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L657) **binary_expression** `GET_HOLDARRAY_ITEM(nIndex).sNativeID!=NATIVEID_NULL()`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L657) **call_expression** `GET_HOLDARRAY_ITEM(nIndex)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L657) **call_expression** `NATIVEID_NULL()`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L657) **return_statement** `return GET_HOLDARRAY_ITEM(nIndex).sNativeID!=NATIVEID_NULL();`


### ISSTATEBLOW — [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L817)

`BOOL ISSTATEBLOW ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L817) **return_statement** `return m_bSTATEBLOW;`


### DISABLESKEFF — [L818–822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L818-L822)

`void DISABLESKEFF ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L820) **call_expression** `CONTINUOUSDAMAGE_DELETE(m_sSKILLFACT[i].sNATIVEID)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L821) **call_expression** `m_sSKILLFACT[i].RESET()`


### DISABLEBLOW — [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L823)

`void DISABLEBLOW ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L823) **assignment_expression** `m_sSTATEBLOWS[i].emBLOW = EMBLOW_NONE`


### RESETAGESKEFF — [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L824)

`void RESETAGESKEFF ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L824) **assignment_expression** `m_sSKILLFACT[i].fAGE = 0.0f`


### RESETAGEBLOW — [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L825)

`void RESETAGEBLOW ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L825) **assignment_expression** `m_sSTATEBLOWS[i].fAGE = 0.0f`


### GETACTIVESKILL — [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L834)

`SNATIVEID GETACTIVESKILL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L834) **return_statement** `return m_idACTIVESKILL;`


### ReSelectAnimation — [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L853)

`virtual void ReSelectAnimation ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### GLCROWLOGIC — [L944–1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L944-L1015)

`GLCROWLOGIC () : m_sNativeID(0,0), m_pCrowData(NULL), m_dwHOLDBLOW(NULL), m_fSTATE_MOVE(1.0f), m_fSTATE_DELAY(1.0f), m_fSTATE_DAMAGE(1.0f), m_bSTATE_PANT(false), m_bSTATE_STUN(false), m_bINVISIBLE(false), m_bRECVISIBLE(false), m_fATTVELO(0.0f), m_fSKILL_MOVE(0.0f), m_nSUM_HIT(0), m_nSUM_AVOID(0), m_nSUM_DEFENSE(0), m_nDX_DAMAGE(0), m_fSUM_TARRANGE(0), m_nSUM_PIERCE(0), /*skill range spec logic, Juver, 2017/06/06 */ m_fSUM_SKILL_ATTACKRANGE(0.0f), m_fSUM_SKILL_APPLYRANGE(0.0f), m_fDamageRate(1.0f), m_fDefenseRate(1.0f), m_dwAType(0), m_dwNowHP(0), m_wNowMP(0), m_wNowSP(0), m_idACTIVESKILL(false), m_wACTIVESKILL_LVL(0), m_fIncHP(0.0f), m_fIncMP(0.0f), m_fIncSP(0.0f), m_bProhibitPotion(false), /*prohibit potion skill logic, Juver, 2017/06/06 */ m_bProhibitSkill(false), /*prohibit skill logic, Juver, 2017/06/06 */ /*curse skill logic, Juver, 2017/06/10 */ m_bCurse(false), m_fCurseDamage(0.0f), m_bIgnoreDamage(false), /*ignore damage, Juver, 2017/12/12 */ /*block back damage, Juver, 2017/12/12 */ m_fBlockBackDamageTime(0.0f), m_bBlockBackDamage(false), /*pvp tyranny, Juver, 2017/08/25 */ m_wTyrannyOwner(TYRANNY_SCHOOL_SIZE), /*pvp capture the flag, Juver, 2018/02/06 */ m_bCaptureTheFlagCrowHide(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1009) **binary_expression** `i< SCROWDATA::EMMAXATTACK`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1009) **for_statement** `for ( int i=0; i< SCROWDATA::EMMAXATTACK; ++i )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1009) **init_declarator** `i=0`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1009) **update_expression** `++i`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1010) **assignment_expression** `m_fACTIONDELAY[i] = 0.0f`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1013) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1013) **for_statement** `for ( int i=0; i<TYRANNY_SCHOOL_SIZE; ++ i )`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1013) **init_declarator** `i=0`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1013) **update_expression** `++ i`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1014) **assignment_expression** `m_fTyrannyDamage[i] = 0.0f`


### VALIDACTION — [L1019–1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1019-L1028)

`bool VALIDACTION ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1021) **init_declarator** `*pAttack = m_pCrowData->m_sCrowAttack`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1022) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1022) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1022) **init_declarator** `i=0`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1022) **update_expression** `++i`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1024) **if_statement** `if ( pAttack[i].bUsed )`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1024) **return_statement** `return true;`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1027) **return_statement** `return true;`


### VALIDSKILL — [L1030–1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1030-L1039)

`bool VALIDSKILL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1032) **init_declarator** `*pAttack = m_pCrowData->m_sCrowAttack`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1033) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1033) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1033) **init_declarator** `i=0`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1033) **update_expression** `++i`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1035) **binary_expression** `pAttack[i].bUsed && pAttack[i].skill_id!=SNATIVEID(false)`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1035) **binary_expression** `pAttack[i].skill_id!=SNATIVEID(false)`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1035) **call_expression** `SNATIVEID(false)`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1035) **if_statement** `if ( pAttack[i].bUsed && pAttack[i].skill_id!=SNATIVEID(false) )`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1035) **return_statement** `return true;`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1038) **return_statement** `return true;`


### VALIDATTACK — [L1041–1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1041-L1050)

`bool VALIDATTACK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1043) **init_declarator** `*pAttack = m_pCrowData->m_sCrowAttack`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1044) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1044) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1044) **init_declarator** `i=0`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1044) **update_expression** `++i`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1046) **binary_expression** `pAttack[i].bUsed && pAttack[i].skill_id==SNATIVEID(false)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1046) **binary_expression** `pAttack[i].skill_id==SNATIVEID(false)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1046) **call_expression** `SNATIVEID(false)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1046) **if_statement** `if ( pAttack[i].bUsed && pAttack[i].skill_id==SNATIVEID(false) )`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1046) **return_statement** `return true;`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1049) **return_statement** `return true;`


### GETCROW — [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1052)

`EMCROW GETCROW () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1052) **return_statement** `return m_pCrowData->m_emCrow;`


### GETLEVEL — [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1053)

`WORD GETLEVEL () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1053) **return_statement** `return m_pCrowData->m_wLevel;`


### GETHP — [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1056)

`DWORD GETHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1056) **return_statement** `return m_dwNowHP;`


### GETMAXHP — [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1057)

`DWORD GETMAXHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1057) **return_statement** `return m_pCrowData->m_dwHP;`


### GETMP — [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1059)

`int GETMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1059) **return_statement** `return m_wNowMP;`


### GETMAXMP — [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1060)

`int GETMAXMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1060) **return_statement** `return m_pCrowData->m_wMP;`


### GETSP — [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1062)

`int GETSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1062) **return_statement** `return m_wNowSP;`


### GETMAXSP — [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1063)

`int GETMAXSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1063) **return_statement** `return m_pCrowData->m_wSP;`


### GETHIT — [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1065)

`int GETHIT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1065) **return_statement** `return m_nSUM_HIT;`


### GETAVOID — [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1066)

`int GETAVOID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1066) **return_statement** `return m_nSUM_AVOID;`


### GETBRIGHT — [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1068)

`EMBRIGHT GETBRIGHT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1068) **return_statement** `return m_pCrowData->m_emBright;`


### GETDEFENSE — [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1072)

`int GETDEFENSE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1072) **return_statement** `return m_nSUM_DEFENSE;`


### GETSUM_TARRANGE — [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1074)

`float GETSUM_TARRANGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1074) **return_statement** `return m_fSUM_TARRANGE;`


### GETSUM_PIERCE — [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1075)

`int GETSUM_PIERCE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1075) **return_statement** `return m_nSUM_PIERCE;`


### GETBODYRADIUS — [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1077)

`WORD GETBODYRADIUS () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1077) **return_statement** `return m_pCrowData->m_sAction.m_wBodyRadius;`


### GETATTACKRANGE — [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1078)

`WORD GETATTACKRANGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1078) **return_statement** `return m_pCrowData->m_sCrowAttack[m_dwAType].wRange;`


### DISABLESKEFF — [L1091–1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1091-L1095)

`void DISABLESKEFF ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1093) **call_expression** `CONTINUOUSDAMAGE_DELETE(m_sSKILLFACT[i].sNATIVEID)`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1094) **assignment_expression** `m_sSKILLFACT[i].sNATIVEID = NATIVEID_NULL()`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1094) **call_expression** `NATIVEID_NULL()`


### DISABLEBLOW — [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1097)

`void DISABLEBLOW ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1097) **assignment_expression** `m_sSTATEBLOWS[i].emBLOW = EMBLOW_NONE`


### GETACTIVESKILL — [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1102)

`SNATIVEID GETACTIVESKILL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1102) **return_statement** `return m_idACTIVESKILL;`


### IsDefenseSkill — [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1109)

`bool IsDefenseSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1109) **return_statement** `return m_sDefenseSkill.m_bActive;`


### SetDefenseSkill — [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1110)

`void SetDefenseSkill(bool bDefense)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1110) **assignment_expression** `m_sDefenseSkill.m_bActive = bDefense`


### SDAMAGELOG — [L1130–1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1130-L1135)

`SDAMAGELOG () : dwUserID(0) , dwGaeaID(0) , dwDamage(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SDAMAGELOG — [L1137–1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1137-L1142)

`SDAMAGELOG ( DWORD dwuserid, DWORD dwgaeaid, DWORD dwdamage ) : dwUserID(dwuserid) , dwGaeaID(dwgaeaid) , dwDamage(dwdamage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### AddDamageLog — [L1148–1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1148-L1160)

`inline void AddDamageLog ( DAMAGELOG &cDamageLog, DWORD dwGaeaID, DWORD dwUserID, DWORD dwDamage )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1150) **call_expression** `cDamageLog.find ( dwUserID )`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1150) **init_declarator** `iter = cDamageLog.find ( dwUserID )`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1151) **call_expression** `cDamageLog.end()`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicEx.h#L1151) **init_declarator** `iter_end = cDamageLog.end()`
