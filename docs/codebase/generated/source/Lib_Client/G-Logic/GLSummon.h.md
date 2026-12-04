# RanSource/Lib_Client/G-Logic/GLSummon.h

Source: [RanSource/Lib_Client/G-Logic/GLSummon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h)

- Encoding: `cp949`; lines: 384
- Parsed function definitions: 29; syntax errors: 2
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L2) `./GLItem.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L4) `./GLCharData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L5) `./GLCrowData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L6) `./GLSummonData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSummonData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonData.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L7) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L11–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L11-L18) **enum_specifier** `EMSUMMONACTIONTYPE`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L13) **enumerator** `SUMMONAT_IDLE = 0`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L14) **enumerator** `SUMMONAT_WALK = 1`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L15) **enumerator** `SUMMONAT_RUN = 2`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L16) **enumerator** `SUMMONAT_ATTACK = 3`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L17) **enumerator** `SUMMONAT_NONE = 4`
- [L20–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L20-L31) **enum_specifier** `EMSUMMONACTSTATE`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L22) **enumerator** `EM_SUMMONACT_WAITING = 0x00000001`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L23) **enumerator** `EM_SUMMONACT_MOVE = 0x00000002`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L24) **enumerator** `EM_SUMMONACT_WAIT = 0x00000004`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L25) **enumerator** `EM_SUMMONACT_STOP = 0x00000008`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L26) **enumerator** `EM_SUMMONACT_RUN = 0x00000010`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L27) **enumerator** `EM_SUMMONACT_WALK = 0x00000020`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L28) **enumerator** `EM_SUMMONACT_RUN_CLOSELY = 0x00000040`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L29) **enumerator** `EM_SUMMONACT_ATTACK = 0x00000080`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L30) **enumerator** `EM_SUMMONACT_TRACING = 0x00000100`
- [L34–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L34-L331) **struct_specifier** `GLSUMMON`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L36) **field_declaration** `SUMMON_TYPE m_emTYPE;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L37) **field_declaration** `DWORD m_dwGUID;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L38) **field_declaration** `SNATIVEID m_sSummonID;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L39) **field_declaration** `DWORD m_dwOwner;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L40) **field_declaration** `SNATIVEID m_sMapID;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L41) **field_declaration** `DWORD m_dwCellID;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L42) **field_declaration** `PCROWDATA m_pSummonCrowData;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L43) **field_declaration** `float m_fRunArea;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L44) **field_declaration** `float m_fWalkArea;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L45) **field_declaration** `float m_fOwnerDistance;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L47) **field_declaration** `float m_fACTIONDELAY[SCROWDATA::EMMAXATTACK];`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L49) **field_declaration** `SSKILLFACT m_sSKILLFACT[SKILLFACT_SIZE];`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L51) **field_declaration** `DWORD m_dwHOLDBLOW;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L53) **field_declaration** `SSTATEBLOW m_sSTATEBLOWS[EMBLOW_MULTI];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L54) **field_declaration** `float m_fSTATE_MOVE;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L55) **field_declaration** `float m_fSTATE_DELAY;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L56) **field_declaration** `float m_fSTATE_DAMAGE;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L58) **field_declaration** `bool m_bSTATE_PANT;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L59) **field_declaration** `bool m_bSTATE_STUN;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L60) **field_declaration** `bool m_bINVISIBLE;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L61) **field_declaration** `bool m_bRECVISIBLE;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L63) **field_declaration** `float m_fATTVELO;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L64) **field_declaration** `float m_fSKILL_MOVE;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L67) **field_declaration** `int m_nSUM_HIT;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L68) **field_declaration** `int m_nSUM_AVOID;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L70) **field_declaration** `int m_nSUM_DEFENSE;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L71) **field_declaration** `int m_nDX_DAMAGE;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L73) **field_declaration** `int m_nSUM_PIERCE;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L74) **field_declaration** `float m_fSUM_TARRANGE;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L77) **field_declaration** `float m_fSUM_SKILL_ATTACKRANGE;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L78) **field_declaration** `float m_fSUM_SKILL_APPLYRANGE;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L80) **field_declaration** `float m_fDamageRate;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L81) **field_declaration** `float m_fDefenseRate;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L83) **field_declaration** `SRESIST m_sSUMRESIST;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L85) **field_declaration** `DAMAGE_SPEC m_sDamageSpec;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L86) **field_declaration** `DEFENSE_SKILL m_sDefenseSkill;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L88) **field_declaration** `DWORD m_dwAType;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L90) **field_declaration** `DWORD m_dwNowHP;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L91) **field_declaration** `WORD m_wNowMP;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L92) **field_declaration** `WORD m_wNowSP;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L94) **field_declaration** `SNATIVEID m_idACTIVESKILL;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L95) **field_declaration** `WORD m_wACTIVESKILL_LVL;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L98) **field_declaration** `float m_fIncHP;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L99) **field_declaration** `float m_fIncMP;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L100) **field_declaration** `float m_fIncSP;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L102) **field_declaration** `D3DXVECTOR3 m_RandPos[8];`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L104) **field_declaration** `bool m_bProhibitPotion;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L105) **field_declaration** `bool m_bProhibitSkill;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L108) **field_declaration** `CONTINUOUS_DAMAGE_DATA_MAP m_mapContinuousDamage;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L111) **field_declaration** `bool m_bCurse;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L112) **field_declaration** `float m_fCurseDamage;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L114) **field_declaration** `bool m_bIgnoreDamage;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L117) **field_declaration** `float m_fBlockBackDamageTime;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L118) **field_declaration** `bool m_bBlockBackDamage;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L121) **field_declaration** `WORD m_wArrayIndex;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L122) **field_declaration** `SUMMON_DATA_SKILL m_Summon;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L215) **field_declaration** `GLSUMMON& operator= ( const GLSUMMON& rvalue );`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L217) **field_declaration** `void RESET_DATA ();`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L253) **field_declaration** `void ASSIGN ( const GLSUMMON& sSummonData );`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L254) **field_declaration** `void RESET ();`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L261) **field_declaration** `const char* GETNAME ();`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L277) **field_declaration** `int GETFORCE_LOW () const;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L278) **field_declaration** `int GETFORCE_HIGH () const;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L287) **field_declaration** `WORD GETSKILLRANGE_APPLY ( const GLSKILL &sSKILL, const WORD dwLEVEL ) const;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L289) **field_declaration** `BOOL INIT_DATA ();`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L291) **field_declaration** `BOOL CHECKHIT ( const STARGETID &cTargetID, const GLLandMan* pLandMan );`
- [L294–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L294-L295) **field_declaration** `DWORD CALCDAMAGE ( int& rResultDAMAGE, const DWORD dwGaeaID, const STARGETID &cTargetID, const GLLandMan* pLandMan, const GLSKILL* pSkill=NULL, DWORD dwskill_lev=0, DWORD dwWeatherFlag=NULL, DWORD dwDivCount=0 );`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L297) **field_declaration** `DWORD RECEIVE_DAMAGE ( const WORD wDamage );`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L307) **field_declaration** `void UPDATE_DATA ( float fTime, float fElapsedTime, BOOL bClient=FALSE );`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L310) **field_declaration** `BOOL CONTINUOUSDAMAGE_EXIST( SNATIVEID _sID );`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L311) **field_declaration** `void CONTINUOUSDAMAGE_INSERT( SCONTINUOUS_DAMAGE_DATA _sDATA );`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L312) **field_declaration** `void CONTINUOUSDAMAGE_DELETE( SNATIVEID _sID );`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L316) **field_declaration** `void ACCOUNTSKILL ( WORD wStrikeNum );`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L318) **field_declaration** `EMSKILLCHECK CHECHSKILL ( DWORD dwAType, bool bNotLearn = false );`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L320) **field_declaration** `float GETATTVELO ();`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L321) **field_declaration** `float GETMOVEVELO ();`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L323) **field_declaration** `D3DXVECTOR3 GetRandomPostision ();`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L324) **field_declaration** `const D3DXVECTOR3* GetRandPos();`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L330) **field_declaration** `BOOL LoadFile ( const char* szFileName, SUMMON_TYPE emType );`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L333) **type_definition** `typedef GLSUMMON* PGLSUMMON;`
- [L335–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L335-L381) **struct_specifier** `SDROPSUMMON`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L337) **field_declaration** `DWORD m_dwGUID;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L338) **field_declaration** `SNATIVEID m_sSummonID;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L339) **field_declaration** `SUMMON_TYPE m_emTYPE;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L340) **field_declaration** `DWORD m_dwOwner;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L341) **field_declaration** `SNATIVEID m_sMapID;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L342) **field_declaration** `DWORD m_dwCellID;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L343) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L344) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L345) **field_declaration** `D3DXVECTOR3 m_vTarPos;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L346) **field_declaration** `DWORD m_dwActionFlag;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L347) **field_declaration** `EMSUMMONACTIONTYPE m_emSUMMONACTYPE;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L348) **field_declaration** `WORD m_wAniSub;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L349) **field_declaration** `DWORD m_dwNowHP;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L350) **field_declaration** `WORD m_wNowMP;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L353) **field_declaration** `WORD m_wArrayIndex;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L354) **field_declaration** `SUMMON_DATA_SKILL m_Summon;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L378) **field_declaration** `SDROPSUMMON& operator= ( const SDROPSUMMON& rvalue );`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L380) **field_declaration** `void RESET ();`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L383) **type_definition** `typedef SDROPSUMMON* PSDROPSUMMON;`

## Function list
- [L125–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L125-L213) `GLSUMMON () : m_emTYPE(SUMMON_TYPE_NONE), m_pSummonCrowData(NULL), m_dwGUID(UINT_MAX), m_sSummonID(NATIVEID_NULL()), m_dwOwner(0), m_sMapID(NATIVEID_NULL()), m_dwCellID(0), m_dwHOLDBLOW(NULL), m_fSTATE_MOVE(1.0f), m_fSTATE_DELAY(1.0f), m_fSTATE_DAMAGE(1.0f), m_bSTATE_PANT(false), m_bSTATE_STUN(false), m_bINVISIBLE(false), m_bRECVISIBLE(false), m_fATTVELO(0.0f), m_fSKILL_MOVE(0.0f), m_nSUM_HIT(0), m_nSUM_AVOID(0), m_nSUM_DEFENSE(0), m_nDX_DAMAGE(0), m_fSUM_TARRANGE(0), m_nSUM_PIERCE(0), /*skill range spec logic, Juver, 2017/06/06 */ m_fSUM_SKILL_ATTACKRANGE(0.0f), m_fSUM_SKILL_APPLYRANGE(0.0f), m_fDamageRate(1.0f), m_fDefenseRate(1.0f), m_dwAType(0), m_dwNowHP(0), m_wNowMP(0), m_wNowSP(0), m_idACTIVESKILL(false), m_wACTIVESKILL_LVL(0), m_fIncHP(0.0f), m_fIncMP(0.0f), m_fIncSP(0.0f), m_fRunArea(60.0f), m_fWalkArea(40.0f), m_fOwnerDistance(20.0f), m_bProhibitPotion(false), /*prohibit potion skill logic, Juver, 2017/06/06 */ m_bProhibitSkill(false), /*prohibit skill logic, Juver, 2017/06/06 */ /*curse skill logic, Juver, 2017/06/10 */ m_bCurse(false), m_fCurseDamage(0.0f), m_bIgnoreDamage(false), /*ignore damage, Juver, 2017/12/12 */ /*block back damage, Juver, 2017/12/12 */ m_fBlockBackDamageTime(0.0f), m_bBlockBackDamage(false), /*skill summon, Juver, 2017/10/09 */ m_wArrayIndex(0)` → [`GLSUMMON`](../../../symbols/24.md#sym-24b962d20081ce8b25ee3c42c95e6cac4a0594ab)
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L214) `GLSUMMON ( const GLSUMMON& value )` → [`GLSUMMON`](../../../symbols/24.md#sym-24b962d20081ce8b25ee3c42c95e6cac4a0594ab)
- [L220–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L220-L229) `bool VALIDACTION ()` → [`VALIDACTION`](../../../symbols/39.md#sym-395b0dfc0d05809d4da9366305a5c4b01fcb6ef1)
- [L231–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L231-L240) `bool VALIDSKILL ()` → [`VALIDSKILL`](../../../symbols/33.md#sym-33736d923ee5f093b0b5090ebd01553b940c390e)
- [L242–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L242-L251) `bool VALIDATTACK ()` → [`VALIDATTACK`](../../../symbols/a5.md#sym-a524d826df9abf2e1bdabf41d184fd1feac2838c)
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L256) `WORD GETSUMMON_BODYRADIUS () const` → [`GETSUMMON_BODYRADIUS`](../../../symbols/90.md#sym-90b8a6c4ee3595fc4fd8615233dcd2912b6e91b3)
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L257) `WORD GETSUMMON_ATTACKRANGE () const` → [`GETSUMMON_ATTACKRANGE`](../../../symbols/60.md#sym-601bb0e1c63687d07d34c2597d165e160df07ab0)
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L259) `EMCROW GETCROW () const` → [`GETCROW`](../../../symbols/85.md#sym-85025ac0c6cf40f857c0b6226a5aef046746af4b)
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L260) `WORD GETLEVEL () const` → [`GETLEVEL`](../../../symbols/34.md#sym-34567fcb8853fe990374215c3ae8b74a7564c719)
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L263) `DWORD GETHP () const` → [`GETHP`](../../../symbols/9c.md#sym-9c1787d7d7dbfba690918b06f247cff3363f4997)
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L264) `DWORD GETMAXHP () const` → [`GETMAXHP`](../../../symbols/f2.md#sym-f2070a942f6563646b7ead593aaa65e66a8ccf91)
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L266) `int GETMP () const` → [`GETMP`](../../../symbols/0f.md#sym-0ff9a22d42c11803fd74b77dfa6f31b365a74a35)
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L267) `int GETMAXMP () const` → [`GETMAXMP`](../../../symbols/e5.md#sym-e57b4361d882262dfebdeeb196149718c0a6f4e6)
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L269) `int GETSP () const` → [`GETSP`](../../../symbols/e6.md#sym-e6640dac9e12567f61c67474ecdae8fee416f25a)
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L270) `int GETMAXSP () const` → [`GETMAXSP`](../../../symbols/b1.md#sym-b196150588dc37674fae160c77ae56ed48ae1978)
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L272) `int GETHIT () const` → [`GETHIT`](../../../symbols/8d.md#sym-8d2b060a17406e7abd1869ee4653d957f353c731)
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L273) `int GETAVOID () const` → [`GETAVOID`](../../../symbols/76.md#sym-7644307d8eb8d3d150c547db839b51db47cf4b4e)
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L275) `EMBRIGHT GETBRIGHT () const` → [`GETBRIGHT`](../../../symbols/b2.md#sym-b2178249c954c8f3fbad30dac652beb6642ca1ea)
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L279) `int GETDEFENSE () const` → [`GETDEFENSE`](../../../symbols/9c.md#sym-9c102334dbde836a28eda731ad8ff8be4a2b1f4f)
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L281) `float GETSUM_TARRANGE () const` → [`GETSUM_TARRANGE`](../../../symbols/cd.md#sym-cdef892a785a54d949d7a13d627d317d229c9028)
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L282) `int GETSUM_PIERCE () const` → [`GETSUM_PIERCE`](../../../symbols/4c.md#sym-4c45ef320aa6161ca6d6f98436a8458de8aede08)
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L284) `WORD GETBODYRADIUS () const` → [`GETBODYRADIUS`](../../../symbols/d7.md#sym-d704dec4514a2b360f5914f1cecc519aa83cbbdb)
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L285) `WORD GETATTACKRANGE () const` → [`GETATTACKRANGE`](../../../symbols/90.md#sym-90ea80cfc20e3a0784184e050eb6c19ac30c8d4e)
- [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L299-L303) `void DISABLESKEFF ( int i )` → [`DISABLESKEFF`](../../../symbols/f4.md#sym-f4cac630e1caa98de7f88e7830ed45843a8000c7)
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L305) `void DISABLEBLOW ( int i )` → [`DISABLEBLOW`](../../../symbols/09.md#sym-097c94d4299e79489cf9c273ae9d56c61583e550)
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L327) `WORD GetArrayIndex()` → [`GetArrayIndex`](../../../symbols/6b.md#sym-6b93747023cc5f806e4c5a4351baa0336704d2db)
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L328) `void SetArrayIndex( WORD wIndex )` → [`SetArrayIndex`](../../../symbols/23.md#sym-23391bf3f7e9dd10109c336520a8ef5e85de8eea)
- [L356–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L356-L375) `SDROPSUMMON () : m_dwGUID(UINT_MAX), m_sSummonID(NATIVEID_NULL()), m_dwOwner(0), m_sMapID(NATIVEID_NULL()), m_dwCellID(0), m_vPos (0,0,0), m_vDir (0,0,-1), m_vTarPos(0,0,0), m_dwActionFlag(0), m_emSUMMONACTYPE(SUMMONAT_IDLE), m_emTYPE(SUMMON_TYPE_NONE), m_wAniSub(1), m_dwNowHP(0), m_wNowMP(0), /*skill summon, Juver, 2017/10/09 */ m_wArrayIndex(0)` → [`SDROPSUMMON`](../../../symbols/c2.md#sym-c254ecc3dc44e471c31f7a909e17c66bda2d6c73)
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L377) `SDROPSUMMON ( const SDROPSUMMON& value )` → [`SDROPSUMMON`](../../../symbols/c2.md#sym-c254ecc3dc44e471c31f7a909e17c66bda2d6c73)

### GLSUMMON — [L125–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L125-L213)

`GLSUMMON () : m_emTYPE(SUMMON_TYPE_NONE), m_pSummonCrowData(NULL), m_dwGUID(UINT_MAX), m_sSummonID(NATIVEID_NULL()), m_dwOwner(0), m_sMapID(NATIVEID_NULL()), m_dwCellID(0), m_dwHOLDBLOW(NULL), m_fSTATE_MOVE(1.0f), m_fSTATE_DELAY(1.0f), m_fSTATE_DAMAGE(1.0f), m_bSTATE_PANT(false), m_bSTATE_STUN(false), m_bINVISIBLE(false), m_bRECVISIBLE(false), m_fATTVELO(0.0f), m_fSKILL_MOVE(0.0f), m_nSUM_HIT(0), m_nSUM_AVOID(0), m_nSUM_DEFENSE(0), m_nDX_DAMAGE(0), m_fSUM_TARRANGE(0), m_nSUM_PIERCE(0), /*skill range spec logic, Juver, 2017/06/06 */ m_fSUM_SKILL_ATTACKRANGE(0.0f), m_fSUM_SKILL_APPLYRANGE(0.0f), m_fDamageRate(1.0f), m_fDefenseRate(1.0f), m_dwAType(0), m_dwNowHP(0), m_wNowMP(0), m_wNowSP(0), m_idACTIVESKILL(false), m_wACTIVESKILL_LVL(0), m_fIncHP(0.0f), m_fIncMP(0.0f), m_fIncSP(0.0f), m_fRunArea(60.0f), m_fWalkArea(40.0f), m_fOwnerDistance(20.0f), m_bProhibitPotion(false), /*prohibit potion skill logic, Juver, 2017/06/06 */ m_bProhibitSkill(false), /*prohibit skill logic, Juver, 2017/06/06 */ /*curse skill logic, Juver, 2017/06/10 */ m_bCurse(false), m_fCurseDamage(0.0f), m_bIgnoreDamage(false), /*ignore damage, Juver, 2017/12/12 */ /*block back damage, Juver, 2017/12/12 */ m_fBlockBackDamageTime(0.0f), m_bBlockBackDamage(false), /*skill summon, Juver, 2017/10/09 */ m_wArrayIndex(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L131) **call_expression** `NATIVEID_NULL()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L135) **call_expression** `NATIVEID_NULL()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L202) **binary_expression** `i< SCROWDATA::EMMAXATTACK`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L202) **for_statement** `for ( int i=0; i< SCROWDATA::EMMAXATTACK; ++i )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L202) **init_declarator** `i=0`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L202) **update_expression** `++i`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L203) **assignment_expression** `m_fACTIONDELAY[i] = 0.0f`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L205) **assignment_expression** `m_RandPos[0] = D3DXVECTOR3(0,0,m_fOwnerDistance)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L205) **call_expression** `D3DXVECTOR3(0,0,m_fOwnerDistance)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L206) **assignment_expression** `m_RandPos[1] = D3DXVECTOR3(0,0,-m_fOwnerDistance)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L206) **call_expression** `D3DXVECTOR3(0,0,-m_fOwnerDistance)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L206) **unary_expression** `-m_fOwnerDistance`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L207) **assignment_expression** `m_RandPos[2] = D3DXVECTOR3(m_fOwnerDistance,0,0)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L207) **call_expression** `D3DXVECTOR3(m_fOwnerDistance,0,0)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L208) **assignment_expression** `m_RandPos[3] = D3DXVECTOR3(-m_fOwnerDistance,0,0)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L208) **call_expression** `D3DXVECTOR3(-m_fOwnerDistance,0,0)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L208) **unary_expression** `-m_fOwnerDistance`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L209) **assignment_expression** `m_RandPos[4] = D3DXVECTOR3(cos(45.0f)*m_fOwnerDistance,0,cos(45.0f)*m_fOwnerDistance)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L209) **binary_expression** `cos(45.0f)*m_fOwnerDistance`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L209) **call_expression** `D3DXVECTOR3(cos(45.0f)*m_fOwnerDistance,0,cos(45.0f)*m_fOwnerDistance)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L209) **call_expression** `cos(45.0f)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210) **assignment_expression** `m_RandPos[5] = D3DXVECTOR3(-cos(45.0f)*m_fOwnerDistance,0,cos(45.0f)*m_fOwnerDistance)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210) **binary_expression** `-cos(45.0f)*m_fOwnerDistance`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210) **binary_expression** `cos(45.0f)*m_fOwnerDistance`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210) **call_expression** `D3DXVECTOR3(-cos(45.0f)*m_fOwnerDistance,0,cos(45.0f)*m_fOwnerDistance)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210) **call_expression** `cos(45.0f)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210) **unary_expression** `-cos(45.0f)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211) **assignment_expression** `m_RandPos[6] = D3DXVECTOR3(cos(45.0f)*m_fOwnerDistance,0,-cos(45.0f)*m_fOwnerDistance)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211) **binary_expression** `-cos(45.0f)*m_fOwnerDistance`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211) **binary_expression** `cos(45.0f)*m_fOwnerDistance`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211) **call_expression** `D3DXVECTOR3(cos(45.0f)*m_fOwnerDistance,0,-cos(45.0f)*m_fOwnerDistance)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211) **call_expression** `cos(45.0f)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211) **unary_expression** `-cos(45.0f)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L212) **assignment_expression** `m_RandPos[7] = D3DXVECTOR3(-cos(45.0f)*m_fOwnerDistance,0,-cos(45.0f)*m_fOwnerDistance)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L212) **binary_expression** `-cos(45.0f)*m_fOwnerDistance`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L212) **call_expression** `D3DXVECTOR3(-cos(45.0f)*m_fOwnerDistance,0,-cos(45.0f)*m_fOwnerDistance)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L212) **call_expression** `cos(45.0f)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L212) **unary_expression** `-cos(45.0f)`

### GLSUMMON — [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L214)

`GLSUMMON ( const GLSUMMON& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### VALIDACTION — [L220–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L220-L229)

`bool VALIDACTION ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L222) **init_declarator** `*pAttack = m_pSummonCrowData->m_sCrowAttack`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L223) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L223) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L223) **init_declarator** `i=0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L223) **update_expression** `++i`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L225) **if_statement** `if ( pAttack[i].bUsed )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L225) **return_statement** `return true;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L228) **return_statement** `return true;`

### VALIDSKILL — [L231–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L231-L240)

`bool VALIDSKILL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L233) **init_declarator** `*pAttack = m_pSummonCrowData->m_sCrowAttack`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L234) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L234) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L234) **init_declarator** `i=0`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L234) **update_expression** `++i`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L236) **binary_expression** `pAttack[i].bUsed && pAttack[i].skill_id!=SNATIVEID(false)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L236) **binary_expression** `pAttack[i].skill_id!=SNATIVEID(false)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L236) **call_expression** `SNATIVEID(false)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L236) **if_statement** `if ( pAttack[i].bUsed && pAttack[i].skill_id!=SNATIVEID(false) )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L236) **return_statement** `return true;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L239) **return_statement** `return true;`

### VALIDATTACK — [L242–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L242-L251)

`bool VALIDATTACK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L244) **init_declarator** `*pAttack = m_pSummonCrowData->m_sCrowAttack`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L245) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L245) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L245) **init_declarator** `i=0`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L245) **update_expression** `++i`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L247) **binary_expression** `pAttack[i].bUsed && pAttack[i].skill_id==SNATIVEID(false)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L247) **binary_expression** `pAttack[i].skill_id==SNATIVEID(false)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L247) **call_expression** `SNATIVEID(false)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L247) **if_statement** `if ( pAttack[i].bUsed && pAttack[i].skill_id==SNATIVEID(false) )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L247) **return_statement** `return true;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L250) **return_statement** `return true;`

### GETSUMMON_BODYRADIUS — [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L256)

`WORD GETSUMMON_BODYRADIUS () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L256) **return_statement** `return m_pSummonCrowData->m_sAction.m_wBodyRadius;`

### GETSUMMON_ATTACKRANGE — [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L257)

`WORD GETSUMMON_ATTACKRANGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L257) **return_statement** `return m_pSummonCrowData->m_sCrowAttack[m_dwAType].wRange;`

### GETCROW — [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L259)

`EMCROW GETCROW () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L259) **return_statement** `return CROW_SUMMON;`

### GETLEVEL — [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L260)

`WORD GETLEVEL () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L260) **return_statement** `return m_pSummonCrowData->m_wLevel;`

### GETHP — [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L263)

`DWORD GETHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L263) **return_statement** `return m_dwNowHP;`

### GETMAXHP — [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L264)

`DWORD GETMAXHP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L264) **return_statement** `return m_pSummonCrowData->m_dwHP;`

### GETMP — [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L266)

`int GETMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L266) **return_statement** `return m_wNowMP;`

### GETMAXMP — [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L267)

`int GETMAXMP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L267) **return_statement** `return m_pSummonCrowData->m_wMP;`

### GETSP — [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L269)

`int GETSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L269) **return_statement** `return m_wNowSP;`

### GETMAXSP — [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L270)

`int GETMAXSP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L270) **return_statement** `return m_pSummonCrowData->m_wSP;`

### GETHIT — [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L272)

`int GETHIT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L272) **return_statement** `return m_nSUM_HIT;`

### GETAVOID — [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L273)

`int GETAVOID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L273) **return_statement** `return m_nSUM_AVOID;`

### GETBRIGHT — [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L275)

`EMBRIGHT GETBRIGHT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L275) **return_statement** `return m_pSummonCrowData->m_emBright;`

### GETDEFENSE — [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L279)

`int GETDEFENSE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L279) **return_statement** `return m_nSUM_DEFENSE;`

### GETSUM_TARRANGE — [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L281)

`float GETSUM_TARRANGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L281) **return_statement** `return m_fSUM_TARRANGE;`

### GETSUM_PIERCE — [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L282)

`int GETSUM_PIERCE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L282) **return_statement** `return m_nSUM_PIERCE;`

### GETBODYRADIUS — [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L284)

`WORD GETBODYRADIUS () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L284) **return_statement** `return m_pSummonCrowData->m_sAction.m_wBodyRadius;`

### GETATTACKRANGE — [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L285)

`WORD GETATTACKRANGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L285) **return_statement** `return m_pSummonCrowData->m_sCrowAttack[m_dwAType].wRange;`

### DISABLESKEFF — [L299–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L299-L303)

`void DISABLESKEFF ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L301) **call_expression** `CONTINUOUSDAMAGE_DELETE(m_sSKILLFACT[i].sNATIVEID)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L302) **assignment_expression** `m_sSKILLFACT[i].sNATIVEID = NATIVEID_NULL()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L302) **call_expression** `NATIVEID_NULL()`

### DISABLEBLOW — [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L305)

`void DISABLEBLOW ( int i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L305) **assignment_expression** `m_sSTATEBLOWS[i].emBLOW = EMBLOW_NONE`

### GetArrayIndex — [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L327)

`WORD GetArrayIndex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L327) **return_statement** `return m_wArrayIndex;`

### SetArrayIndex — [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L328)

`void SetArrayIndex( WORD wIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L328) **assignment_expression** `m_wArrayIndex = wIndex`

### SDROPSUMMON — [L356–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L356-L375)

`SDROPSUMMON () : m_dwGUID(UINT_MAX), m_sSummonID(NATIVEID_NULL()), m_dwOwner(0), m_sMapID(NATIVEID_NULL()), m_dwCellID(0), m_vPos (0,0,0), m_vDir (0,0,-1), m_vTarPos(0,0,0), m_dwActionFlag(0), m_emSUMMONACTYPE(SUMMONAT_IDLE), m_emTYPE(SUMMON_TYPE_NONE), m_wAniSub(1), m_dwNowHP(0), m_wNowMP(0), /*skill summon, Juver, 2017/10/09 */ m_wArrayIndex(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L358) **call_expression** `NATIVEID_NULL()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L360) **call_expression** `NATIVEID_NULL()`

### SDROPSUMMON — [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L377)

`SDROPSUMMON ( const SDROPSUMMON& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`CONTINUOUSDAMAGE_DELETE`](../../../symbols/45.md#sym-450063ec8f4f7c6985f74262e3e16c037602daec): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L301)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L205), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L206), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L207), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L208), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L209), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L212)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L131), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L135), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L302), [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L358), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L360)
- [`SNATIVEID`](../../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L236), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L247)
- [`cos`](../../../symbols/5b.md#sym-5bcc2c4d81811ed80bdd75460668f2bc84ab2137): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L209), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L210), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L211), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L212)

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L13) `SUMMONAT_IDLE = 0,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L14) `SUMMONAT_WALK = 1,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L15) `SUMMONAT_RUN = 2,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L16) `SUMMONAT_ATTACK = 3,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L17) `SUMMONAT_NONE = 4,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L22) `EM_SUMMONACT_WAITING = 0x00000001,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L23) `EM_SUMMONACT_MOVE = 0x00000002,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L24) `EM_SUMMONACT_WAIT = 0x00000004,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L25) `EM_SUMMONACT_STOP = 0x00000008,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L26) `EM_SUMMONACT_RUN = 0x00000010,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L27) `EM_SUMMONACT_WALK = 0x00000020,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L28) `EM_SUMMONACT_RUN_CLOSELY = 0x00000040,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L29) `EM_SUMMONACT_ATTACK = 0x00000080,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L30) `EM_SUMMONACT_TRACING = 0x00000100,`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L261) `const char* GETNAME ();`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L291) `BOOL CHECKHIT ( const STARGETID &cTargetID, const GLLandMan* pLandMan );`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L294) `DWORD CALCDAMAGE ( int& rResultDAMAGE, const DWORD dwGaeaID, const STARGETID &cTargetID, const GLLandMan* pLandMan,`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L295) `const GLSKILL* pSkill=NULL, DWORD dwskill_lev=0, DWORD dwWeatherFlag=NULL, DWORD dwDivCount=0 );`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L318) `EMSKILLCHECK CHECHSKILL ( DWORD dwAType, bool bNotLearn = false );`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L324) `const D3DXVECTOR3* GetRandPos();`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L330) `BOOL LoadFile ( const char* szFileName, SUMMON_TYPE emType );`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L333) `typedef GLSUMMON* PGLSUMMON;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L363) `m_vDir (0,0,-1),`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L383) `typedef SDROPSUMMON* PSDROPSUMMON;`

## Parser issue locations
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L214) ERROR
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h#L377) ERROR
