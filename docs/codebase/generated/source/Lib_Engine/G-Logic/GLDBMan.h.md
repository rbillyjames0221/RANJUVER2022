# RanSource/Lib_Engine/G-Logic/GLDBMan.h

Source: [RanSource/Lib_Engine/G-Logic/GLDBMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h)

- Encoding: `cp949`; lines: 1236
- Parsed function definitions: 124; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L7) `gassert.h` — basename-candidate: [RanSource/Lib_Engine/Common/gassert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gassert.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L9) `vector` — external/unresolved
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L10) `../../Lib_Network/s_NetGlobal.h` — relative-exact: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L12) `../../Lib_Engine/Common/ByteStream.h` — relative-exact: [RanSource/Lib_Engine/Common/ByteStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteStream.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L15) `../../Lib_Client/G-Logic/GLCharData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L17) `../../Lib_Client/G-Logic/GLClubMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLClubMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L18) `../../Lib_Client/G-Logic/GLGuidance.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLGuidance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGuidance.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L19) `../../Lib_Client/G-Logic/GLPet.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L2-L3) **preproc_def** `#define GLDBMAN_H_`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L31) **class_specifier** `CDbAction`
- [L33–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L33-L137) **struct_specifier** `SLOGITEMEXCHANGE`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L35) **field_declaration** `int m_nNID_M;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L36) **field_declaration** `int m_nNID_S;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L37) **field_declaration** `int m_nSGNum;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L38) **field_declaration** `int m_nSvrNum;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L39) **field_declaration** `int m_nFldNum;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L40) **field_declaration** `int m_nMakeType;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L41) **field_declaration** `LONGLONG m_lnMakeNum;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L42) **field_declaration** `int m_nFromType;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L43) **field_declaration** `int m_nItemFrom;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L44) **field_declaration** `int m_nToType;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L45) **field_declaration** `int m_nItemTo;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L46) **field_declaration** `int m_nExchangeFlag;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L47) **field_declaration** `int m_nNum;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L50) **field_declaration** `int m_nCOSTUME_MID;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L51) **field_declaration** `int m_nCOSTUME_SID;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L54) **field_declaration** `short m_nDamage;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L55) **field_declaration** `short m_nDefense;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L56) **field_declaration** `short m_nFire;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L57) **field_declaration** `short m_nIce;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L58) **field_declaration** `short m_nPoison;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L59) **field_declaration** `short m_nElectric;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L60) **field_declaration** `short m_nSpirit;`
- [L139–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L139-L189) **struct_specifier** `SLOGMONEYEXCHANGE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L141) **field_declaration** `int m_nSGNum;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L142) **field_declaration** `int m_nSvrNum;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L143) **field_declaration** `int m_nFldNum;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L144) **field_declaration** `int m_nFromType;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L145) **field_declaration** `int m_nItemFrom;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L146) **field_declaration** `int m_nToType;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L147) **field_declaration** `int m_nItemTo;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L148) **field_declaration** `LONGLONG m_lnPrice;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L149) **field_declaration** `int m_nExchangeFlag;`
- [L191–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L191-L279) **struct_specifier** `SLOGITEMCONVERSION`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L193) **field_declaration** `int m_nNIDMain;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L194) **field_declaration** `int m_nNIDSub;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L195) **field_declaration** `int m_nSGNum;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L196) **field_declaration** `int m_nSvrNum;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L197) **field_declaration** `int m_nFldNum;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L198) **field_declaration** `int m_nMakeType;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L199) **field_declaration** `LONGLONG m_lnMakeNum;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L201) **field_declaration** `int m_nFromType;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L202) **field_declaration** `int m_nItemFrom;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L204) **field_declaration** `int m_nCOSTUME_MID;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L205) **field_declaration** `int m_nCOSTUME_SID;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L207) **field_declaration** `short m_nDamage;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L208) **field_declaration** `short m_nDefense;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L209) **field_declaration** `short m_nFire;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L210) **field_declaration** `short m_nIce;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L211) **field_declaration** `short m_nPoison;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L212) **field_declaration** `short m_nElectric;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L213) **field_declaration** `short m_nSpirit;`
- [L281–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L281-L305) **struct_specifier** `SLOGACTION`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L283) **field_declaration** `int m_nCHARID;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L284) **field_declaration** `int m_nTYPE;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L286) **field_declaration** `int m_nTARTYPE;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L287) **field_declaration** `int m_nTARID;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L289) **field_declaration** `__int64 m_nEXP;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L290) **field_declaration** `int m_nBRIGHT_POINT;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L291) **field_declaration** `int m_nLIFE_POINT;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L292) **field_declaration** `int m_nMONEY;`
- [L310–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L310-L351) **struct_specifier** `SLOGRANDOMOPTION`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L313) **field_declaration** `int nNIDMain;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L314) **field_declaration** `int nNIDSub;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L315) **field_declaration** `int nSGNum;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L316) **field_declaration** `int nSvrNum;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L317) **field_declaration** `int nFldNum;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L318) **field_declaration** `int nMakeType;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L319) **field_declaration** `LONGLONG lnMakeNum;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L322) **field_declaration** `BYTE cOptTYPE1;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L323) **field_declaration** `BYTE cOptTYPE2;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L324) **field_declaration** `BYTE cOptTYPE3;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L325) **field_declaration** `BYTE cOptTYPE4;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L328) **field_declaration** `short nOptVALUE1;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L329) **field_declaration** `short nOptVALUE2;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L330) **field_declaration** `short nOptVALUE3;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L331) **field_declaration** `short nOptVALUE4;`
- [L356–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L356-L372) **struct_specifier** `SLOGPETACTION`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L358) **field_declaration** `int nPetNum;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L359) **field_declaration** `int nItemMID;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L360) **field_declaration** `int nItemSID;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L361) **field_declaration** `int nActionType;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L362) **field_declaration** `int nPetFull;`
- [L374–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L374-L390) **struct_specifier** `SLOGVEHICLEACTION`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L376) **field_declaration** `int nVehicleNum;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L377) **field_declaration** `int nItemMID;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L378) **field_declaration** `int nItemSID;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L379) **field_declaration** `int nActionType;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L380) **field_declaration** `int nVehicleFull;`
- [L392–1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L392-L1234) **class_specifier** `GLDBMan`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L395) **field_declaration** `virtual int SaveCharacter( LPVOID _pbuffer ) = 0;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L396) **field_declaration** `virtual int ReadUserInven( SCHARDATA2* pChaData2 ) = 0;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1) `#ifndef GLDBMAN_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L2) `#define GLDBMAN_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L6) `#endif`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1236) `#endif`

## Function list
- [L62–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L62-L110) `SLOGITEMEXCHANGE( int _nNID_M, int _nNID_S, int _nSGNum, int _nSvrNum, int _nFldNum, int _nMakeType, LONGLONG _lnMakeNum, int _nFromType, int _nItemFrom, int _nToType, int _nItemTo, int _nExchangeFlag, int _nNum, int _nCOSTUME_MID, int _nCOSTUME_SID, short _nDamage, short _nDefense, short _nFire, short _nIce, short _nPoison, short _nElectric, short _nSpirit ) : m_nNID_M(_nNID_M) , m_nNID_S(_nNID_S) , m_nSGNum(_nSGNum) , m_nSvrNum(_nSvrNum) , m_nFldNum(_nFldNum) , m_nMakeType(_nMakeType) , m_lnMakeNum(_lnMakeNum) , m_nFromType(_nFromType) , m_nItemFrom(_nItemFrom) , m_nToType(_nToType) , m_nItemTo(_nItemTo) , m_nExchangeFlag(_nExchangeFlag) , m_nNum(_nNum) , m_nCOSTUME_MID(_nCOSTUME_MID) , m_nCOSTUME_SID(_nCOSTUME_SID) , m_nDamage(_nDamage) , m_nDefense(_nDefense) , m_nFire(_nFire) , m_nIce(_nIce) , m_nPoison(_nPoison) , m_nElectric(_nElectric) , m_nSpirit(_nSpirit)` → [`SLOGITEMEXCHANGE`](../../../symbols/33.md#sym-331bbe6e282801eaacc1db1df71603066a584160)
- [L112–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L112-L136) `SLOGITEMEXCHANGE () : m_nNID_M(0) , m_nNID_S(0) , m_nSGNum(0) , m_nSvrNum(0) , m_nFldNum(0) , m_nMakeType(0) , m_lnMakeNum(0) , m_nFromType(0) , m_nItemFrom(0) , m_nToType(0) , m_nItemTo(0) , m_nExchangeFlag(0) , m_nNum(0) , m_nCOSTUME_MID(0) , m_nCOSTUME_SID(0) , m_nDamage(0) , m_nDefense(0) , m_nFire(0) , m_nIce(0) , m_nPoison(0) , m_nElectric(0) , m_nSpirit(0)` → [`SLOGITEMEXCHANGE`](../../../symbols/33.md#sym-331bbe6e282801eaacc1db1df71603066a584160)
- [L151–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L151-L162) `SLOGMONEYEXCHANGE () : m_nSGNum(0) , m_nSvrNum(0) , m_nFldNum(0) , m_nFromType(0) , m_nItemFrom(0) , m_nToType(0) , m_nItemTo(0) , m_lnPrice(0) , m_nExchangeFlag(0)` → [`SLOGMONEYEXCHANGE`](../../../symbols/70.md#sym-7020a43b7f287b12c0ecf6ad7874580cff02075a)
- [L164–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L164-L188) `SLOGMONEYEXCHANGE ( int _nSGNum, int _nSvrNum, int _nFldNum, int _nFromType, int _nItemFrom, int _nToType, int _nItemTo, LONGLONG _lnPrice, int _nExchangeFlag ) : m_nSGNum(_nSGNum) , m_nSvrNum(_nSvrNum) , m_nFldNum(_nFldNum) , m_nFromType(_nFromType) , m_nItemFrom(_nItemFrom) , m_nToType(_nToType) , m_nItemTo(_nItemTo) , m_lnPrice(_lnPrice) , m_nExchangeFlag(_nExchangeFlag)` → [`SLOGMONEYEXCHANGE`](../../../symbols/70.md#sym-7020a43b7f287b12c0ecf6ad7874580cff02075a)
- [L215–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L215-L235) `SLOGITEMCONVERSION () : m_nNIDMain(0) , m_nNIDSub(0) , m_nSGNum(0) , m_nSvrNum(0) , m_nFldNum(0) , m_nMakeType(0) , m_lnMakeNum(0) , m_nFromType(0) , m_nItemFrom(0) , m_nCOSTUME_MID(0) , m_nCOSTUME_SID(0) , m_nDamage(0) , m_nDefense(0) , m_nFire(0) , m_nIce(0) , m_nPoison(0) , m_nElectric(0) , m_nSpirit(0)` → [`SLOGITEMCONVERSION`](../../../symbols/fd.md#sym-fd4e6e9dc51739797d95a43be821ace18ef65aeb)
- [L237–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L237-L278) `SLOGITEMCONVERSION ( int _nNIDMain, int _nNIDSub, int _nSGNum, int _nSvrNum, int _nFldNum, int _nMakeType, LONGLONG _lnMakeNum, int _nFromType, int _nItemFrom, int _nCOSTUME_MID, int _nCOSTUME_SID, short _nDamage, short _nDefense, short _nFire, short _nIce, short _nPoison, short _nElectric, short _nSpirit ) : m_nNIDMain(_nNIDMain) , m_nNIDSub(_nNIDSub) , m_nSGNum(_nSGNum) , m_nSvrNum(_nSvrNum) , m_nFldNum(_nFldNum) , m_nMakeType(_nMakeType) , m_lnMakeNum(_lnMakeNum) , m_nFromType(_nFromType) , m_nItemFrom(_nItemFrom) , m_nCOSTUME_MID(_nCOSTUME_MID) , m_nCOSTUME_SID(_nCOSTUME_SID) , m_nDamage(_nDamage) , m_nDefense(_nDefense) , m_nFire(_nFire) , m_nIce(_nIce) , m_nPoison(_nPoison) , m_nElectric(_nElectric) , m_nSpirit(_nSpirit)` → [`SLOGITEMCONVERSION`](../../../symbols/fd.md#sym-fd4e6e9dc51739797d95a43be821ace18ef65aeb)
- [L294–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L294-L304) `SLOGACTION () : m_nCHARID(0) , m_nTYPE(0) , m_nTARTYPE(0) , m_nTARID(0) , m_nEXP(0) , m_nBRIGHT_POINT(0) , m_nLIFE_POINT(0) , m_nMONEY(0)` → [`SLOGACTION`](../../../symbols/26.md#sym-26b30cf88b571b87e490de25f0ade960f6068b86)
- [L333–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L333-L350) `SLOGRANDOMOPTION() : nNIDMain(0) , nNIDSub(0) , nSGNum(0) , nSvrNum(0) , nFldNum(0) , nMakeType(0) , lnMakeNum(0) , cOptTYPE1(0) , cOptTYPE2(0) , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) , nOptVALUE2(0) , nOptVALUE3(0) , nOptVALUE4(0)` → [`SLOGRANDOMOPTION`](../../../symbols/dc.md#sym-dc5423aeb275300148c60bc9f28242f9a929019f)
- [L364–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L364-L371) `SLOGPETACTION() : nPetNum(0) , nItemMID(0) , nItemSID(0) , nActionType(0) , nPetFull(0)` → [`SLOGPETACTION`](../../../symbols/48.md#sym-48458f6a0ea81a924d1e1a39bd6ff5259fccc5bc)
- [L382–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L382-L389) `SLOGVEHICLEACTION() : nVehicleNum(0) , nItemMID(0) , nItemSID(0) , nActionType(0) , nVehicleFull(0)` → [`SLOGVEHICLEACTION`](../../../symbols/91.md#sym-91d09c816a7f19f82374b88b960a13ae959a1b9f)
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L398) `virtual int DelChaFriend( int nChaP, int nChaS )` → [`DelChaFriend`](../../../symbols/4d.md#sym-4d0fee72eebdcdcb6b70d1449e896d1204b4678c)
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L399) `virtual int AddChaFriend( int nChaP, int nChaS )` → [`AddChaFriend`](../../../symbols/5e.md#sym-5e8da7aa827f84531ba77316e0f7afc657513e36)
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L400) `virtual int SetChaFriend( int nChaP, int nChaS, int nFlag )` → [`SetChaFriend`](../../../symbols/af.md#sym-af09f90c426e6afc468db924e0ef509864741b8b)
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L402) `virtual int LogPartyMatch( int nSGNum, int nSvrNum, WORD wWin, WORD wLost )` → [`LogPartyMatch`](../../../symbols/98.md#sym-98f3dbac5a0c671eef16a7b1c39cc88bc1115d8d)
- [L404–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L404-L408) `virtual LONGLONG GetItemMaxNum( int nSGNum, int nSvrNum, int nFldNum, std::vector<VIEWLOGITEMEXCHANGEMAX> &v )` → [`GetItemMaxNum`](../../../symbols/b4.md#sym-b4db3240dd55603d02e4ca05f833c13983cb581d)
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L410) `virtual int LogItemExchange( const SLOGITEMEXCHANGE &sEXCHANGE )` → [`LogItemExchange`](../../../symbols/2a.md#sym-2a1d65e978f93072ec75a2e727265cf4cb8a1cdd)
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L411) `virtual int LogMoneyExchange( const SLOGMONEYEXCHANGE &_sLOG )` → [`LogMoneyExchange`](../../../symbols/bd.md#sym-bdf7ac2faa08e32ea132349ef5fa91f049ac57ad)
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L412) `virtual int LogItemConversion( const SLOGITEMCONVERSION &_sLOG )` → [`LogItemConversion`](../../../symbols/1b.md#sym-1bcf137a3a2b9fcec1772503308d8955afa2b178)
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L413) `virtual int LogAction( const SLOGACTION &_sLOG )` → [`LogAction`](../../../symbols/7e.md#sym-7efd2fa5d2a75a2257fe08c714f9254ee9b731eb)
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L421) `virtual int GetPurchaseItem( CString strUID, std::vector<SHOPPURCHASE> &v )` → [`GetPurchaseItem`](../../../symbols/d7.md#sym-d7438817f4517fb1c70871ba2f7524cf3252a7e2)
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L429) `virtual int SetPurchaseItem( CString strPurKey, int nFlag=1 )` → [`SetPurchaseItem`](../../../symbols/70.md#sym-7081b697e432dac392d4041f4a1178f99d2e388a)
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L434) `virtual int UserChaNumIncrease( int nUserNum )` → [`UserChaNumIncrease`](../../../symbols/c6.md#sym-c60a5d0e27e53da01e2b09672284318d87d23b62)
- [L445–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L445-L448) `virtual int SetChaStorageDate( int nUserNum, int nStorageNum, __time64_t tTime )` → [`SetChaStorageDate`](../../../symbols/36.md#sym-3601019e95897c8652e6665b87ab39541659fb28)
- [L460–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L460-L462) `virtual int SetChaInvenNum( int nChaNum, WORD wInvenLine )` → [`SetChaInvenNum`](../../../symbols/23.md#sym-237044bc74a67c8021d8ec6076559feebb89e243)
- [L467–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L467-L469) `virtual int SetPremiumTime( int nUserNum, __time64_t tPremiumTime )` → [`SetPremiumTime`](../../../symbols/c4.md#sym-c4f8b0bb32e3b1540f20722ed920e70f60815431)
- [L474–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L474-L477) `virtual int SetLastCallPos( int nChaNum, DWORD dwMapID, D3DXVECTOR3 vPos )` → [`SetLastCallPos`](../../../symbols/a3.md#sym-a34201950426321ab58091ffab75a7c0ce2a1c51)
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L482) `virtual int CreateNewCharacter(SCHARDATA2* pCharData2)` → [`CreateNewCharacter`](../../../symbols/38.md#sym-3888af64222d4d724d2ba761cee23f53d197a862)
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L494) `virtual int CreateClub(CString strClubName, DWORD dwChaNum)` → [`CreateClub`](../../../symbols/95.md#sym-95a91f6406d9c9ed3808d5af9971c49388d1dfaf)
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L501) `virtual int DeleteClub(DWORD dwClub, DWORD dwChaNum)` → [`DeleteClub`](../../../symbols/53.md#sym-5358d6aac74c4d6dcda2e83c729a14a88d1bcdb2)
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L508) `virtual int SetClubRank(DWORD dwClub, DWORD dwRank)` → [`SetClubRank`](../../../symbols/69.md#sym-694aa3facdd6db6f343a5257c70cfc45a8dcd54c)
- [L510–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L510-L512) `virtual int ReadClubMarkImage( DWORD dwClub, CByteStream &ByteStream )` → [`ReadClubMarkImage`](../../../symbols/43.md#sym-4372ea0a46abc8d394618826289ac47f988340cf)
- [L514–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L514-L518) `virtual int WriteClubMarkImage( DWORD dwClub, DWORD dwMarkVer, BYTE* pData, int nSize )` → [`WriteClubMarkImage`](../../../symbols/f8.md#sym-f8803c8581c79ec81ed167b766da03ed4754aa93)
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L526) `virtual int SetClubDissolutionTime(DWORD dwClub, __time64_t tDiss)` → [`SetClubDissolutionTime`](../../../symbols/6d.md#sym-6d5de3779c4405150982b7face5d04b988456437)
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L534) `virtual int SetClubAllianceSec(DWORD dwClub, __time64_t tSec)` → [`SetClubAllianceSec`](../../../symbols/db.md#sym-dbead386a429b0ac8c32b33f4233d3539c04604b)
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L542) `virtual int SetClubAllianceDis(DWORD dwClub, __time64_t tDis)` → [`SetClubAllianceDis`](../../../symbols/d4.md#sym-d4757e16f017a60854e315b071ad4e3996fbd772)
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L550) `virtual int SetClubAuthorityTime(DWORD dwClub, __time64_t tAuthority)` → [`SetClubAuthorityTime`](../../../symbols/25.md#sym-2545306414a5dbb441504596ddcfd6d5573ea5fd)
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L557) `virtual int GetClubInfo(std::vector<GLCLUBINFO> &vClub)` → [`GetClubInfo`](../../../symbols/94.md#sym-944040083ffe52e862b06435d0df81a6f85e28bb)
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L564) `virtual int GetClubMember(DWORD dwClub, std::vector<GLCLUBMEMBER> &vMember)` → [`GetClubMember`](../../../symbols/34.md#sym-340cd81c88a0a6421ee31c7eef3b7f7ada3639a9)
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L571) `virtual int AddClubMember(DWORD dwClub, DWORD dwChaNum)` → [`AddClubMember`](../../../symbols/13.md#sym-1369a847283ce5cf26b0cd857bbfbf9f5d977ef8)
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L577) `virtual int DeleteClubMember(DWORD dwChaNum)` → [`DeleteClubMember`](../../../symbols/b5.md#sym-b5a760fdf29ac37ef8eeadf32f92e19e40e3a3fd)
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L585) `virtual int SetClubBattle( DWORD dwClubP, DWORD dwClub, DWORD dwEndTime, int nAlliance )` → [`SetClubBattle`](../../../symbols/04.md#sym-0415a24047b1ae4c7f58cd64a615baa9541784bf)
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L595) `virtual int EndClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuFlag, int nGuKillNum, int nGuDeathNum, bool bAlliance )` → [`EndClubBattle`](../../../symbols/8c.md#sym-8c63ebc0f1d5e04ce4e57f04a7189b2aa38b38bd)
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L604) `virtual int SaveClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuKillNum, int nGuDeathNum )` → [`SaveClubBattle`](../../../symbols/ba.md#sym-bab611aca9c0a1bd7c5084b41a229e5d1c173957)
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L612) `virtual int ReSetAllianceBattle( DWORD dwClub )` → [`ReSetAllianceBattle`](../../../symbols/14.md#sym-142c8cd679107f420c29c69a89791819f0438390)
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L621) `virtual int GetClubBattleInfo( DWORD dwClub, std::vector<GLCLUBBATTLE> &vBattleInfo )` → [`GetClubBattleInfo`](../../../symbols/02.md#sym-021e608afebccf9476687d4f065cf96eedfd8598)
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L630) `virtual int SetChaExp(int nChaNum, LONGLONG llExp)` → [`SetChaExp`](../../../symbols/f0.md#sym-f0179edb4236940847654458ce0593dc79723ddf)
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L639) `virtual LONGLONG GetChaExp(int nChaNum)` → [`GetChaExp`](../../../symbols/a2.md#sym-a2f5bbd9e4c6b90768fd8e673104cea8e7745dd6)
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L647) `virtual int LogAppeal(int nSGNum, int nChaNum, CString strMsg)` → [`LogAppeal`](../../../symbols/ef.md#sym-efd476f78bad3cb0184ba70f2f765ed966200832)
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L652) `virtual int GetClubRegion(std::vector<GLGUID_DB> &vGUID_DB)` → [`GetClubRegion`](../../../symbols/71.md#sym-71f2c9e92eedd51cc01fedb341d1397966699d25)
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L660) `virtual int SetClubRegion(DWORD dwRegionID, DWORD dwClub=0, float fTax=0)` → [`SetClubRegion`](../../../symbols/4c.md#sym-4c0ad941c135f8c91ff7dfe5dc242302cf89b91e)
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L667) `virtual int DelClubRegion(DWORD dwRegionID, DWORD dwClub=0)` → [`DelClubRegion`](../../../symbols/42.md#sym-42985d902569ea529b054bfd6840d0c29be7c684)
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L674) `virtual LONGLONG GetClubMoney(DWORD dwClub)` → [`GetClubMoney`](../../../symbols/a9.md#sym-a97c68039bec78dc80485ee6afdd500454ad7653)
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L681) `virtual int SetClubMoney(DWORD dwClub, LONGLONG llMoney)` → [`SetClubMoney`](../../../symbols/f9.md#sym-f994e619f357bff7464cf481e6c29c675718c23b)
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L688) `virtual int SetClubIncomeMoney(DWORD dwClub, LONGLONG llMoney)` → [`SetClubIncomeMoney`](../../../symbols/b3.md#sym-b3e57146bd6599d2b9fa31e9c10ede32e42a815d)
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L695) `virtual LONGLONG GetClubIncomeMoney(DWORD dwClub)` → [`GetClubIncomeMoney`](../../../symbols/85.md#sym-85faa7d39e112cdddead3b1d59f9d5a388be3719)
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L702) `virtual int ReadClubStorage(DWORD dwClub, CByteStream &ByteStream)` → [`ReadClubStorage`](../../../symbols/fc.md#sym-fcc8835b38888e0eb67e71cb64634c3f5e076b0d)
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L710) `virtual int WriteClubStorage(DWORD dwClub, BYTE* pData, int nSize)` → [`WriteClubStorage`](../../../symbols/eb.md#sym-eb56808cd75b524836f2960f1badd955c7cfbab7)
- [L722–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L722-L728) `virtual int LogHackProgram( int nSGNum, int nSvrNum, int nUserNum, int nChaNum, int nHackProgramNum, const TCHAR* szComment)` → [`LogHackProgram`](../../../symbols/92.md#sym-92eb361db148399d4bd63eb1993015ef78e3f504)
- [L736–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L736-L739) `virtual int SetClubMasterFlags( DWORD dwClub, DWORD dwChaNum, DWORD dwSubMasterFlags)` → [`SetClubMasterFlags`](../../../symbols/ec.md#sym-ec7953bf5d4c963f2593cc4bba177adfd57f641f)
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L750) `virtual int SetClubAlliance(DWORD dwClubP, DWORD dwClubS)` → [`SetClubAlliance`](../../../symbols/93.md#sym-935a719f111c392cecba8596ce86b516fbd9881a)
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L757) `virtual int DelClubAlliance(DWORD dwClubP, DWORD dwClubS)` → [`DelClubAlliance`](../../../symbols/cc.md#sym-cca27b424dc4583ec7b802adb59cd070306f1fe8)
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L763) `virtual int GetClubAlliance ( std::vector< std::pair<DWORD,DWORD> > &vecAlliance )` → [`GetClubAlliance`](../../../symbols/d0.md#sym-d09715520f055066e0fd1eccd9ea1b4f4df5c584)
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L768) `virtual __time64_t GetChatBlockTime (int nUserNum)` → [`GetChatBlockTime`](../../../symbols/74.md#sym-741540174227cca9c1ee7b2f1f2b4ff1c79e366f)
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L773) `virtual int SetChatBlockTime (int nUserNum, __time64_t tBlockTime)` → [`SetChatBlockTime`](../../../symbols/17.md#sym-17dd85ec66b73aca1cf39edb2f0468438aec19b0)
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L778) `virtual int SetClubNotice (DWORD dwClub, const char* szClubNotice)` → [`SetClubNotice`](../../../symbols/31.md#sym-319eb57631afcb6ee958806c65737900f9946a6e)
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L783) `virtual int SetClubDeputy (DWORD dwClub, DWORD dwDeputy)` → [`SetClubDeputy`](../../../symbols/cf.md#sym-cf390bf224935a0c57d97b699dcdad1b9459ac98)
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L788) `virtual int SetClubAuthority (DWORD dwClub, DWORD dwMasterID)` → [`SetClubAuthority`](../../../symbols/7e.md#sym-7e726c2aff74fdf39bdb4c1874eb3c8a35b3f310)
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L798) `virtual int RenameCharacter (DWORD dwChaNum, char* szCharName)` → [`RenameCharacter`](../../../symbols/14.md#sym-14ac9dd4f392ab6131a32e68ad67ba49cff05357)
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L804) `virtual int SetChaHairColor(DWORD dwChaNum, int nHairColor)` → [`SetChaHairColor`](../../../symbols/0a.md#sym-0aa58e598d1a4c5180565c1f791095905e9fc645)
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L810) `virtual int SetChaHairStyle(DWORD dwChaNum, int nHairStyle)` → [`SetChaHairStyle`](../../../symbols/34.md#sym-345702bb44cb5cff22834e5db04f8644c5213e94)
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L816) `virtual int SetChaFaceStyle(DWORD dwChaNum, int nFaceStyle)` → [`SetChaFaceStyle`](../../../symbols/83.md#sym-837112dbeb6c16fad687fe1a575be6f816cedb10)
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L823) `virtual int SetChaGenderChange( DWORD dwChaNum, int nClass, int nSex, int nFace, int nHair, int nHairColor)` → [`SetChaGenderChange`](../../../symbols/45.md#sym-45f117d5700fd670506ea1fde44abde95922371e)
- [L843–856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L843-L856) `virtual int SaveChaPos(DWORD dwChaNum, DWORD dwStartMapID, DWORD dwStartGate, FLOAT fStartPosX, FLOAT fStartPosY, FLOAT fStartPosZ, DWORD dwSaveMapID, FLOAT fSavePosX, FLOAT fSavePosY, FLOAT fSavePosZ, DWORD dwLastCallMapID, FLOAT fLastCallPosX, FLOAT fLastCallPosY, FLOAT fLastCallPosZ)` → [`SaveChaPos`](../../../symbols/ac.md#sym-aca56ca6e7a922f1e7aed555e66cacac21cacb03)
- [L871–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L871-L881) `virtual int CreatePet( int nChaNum, const TCHAR* szPetName, int nPetType, int nPetMID, int nPetSID, int nPetStyle, int nPetColor, int nPetCardMID, int nPetCardSID )` → [`CreatePet`](../../../symbols/70.md#sym-70e24294c04fcf72d4897bd13a74e2eebf46d2d1)
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L890) `virtual int RenamePet( int nChaNum, int nPetNum, const TCHAR* szPetName)` → [`RenamePet`](../../../symbols/1c.md#sym-1c87b3416590d90d31091979bf360d2d8592b17f)
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L897) `virtual int ExchangePet(int nChaNum, int nPetNum)` → [`ExchangePet`](../../../symbols/53.md#sym-533adbb5d5499bee64294d80050f4cb2ed8be5fc)
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L905) `virtual int SetPetColor(int nChaNum, int nPetNum, int nPetColor)` → [`SetPetColor`](../../../symbols/ee.md#sym-ee5d74e45626817c81811758e5005a7670a45fa4)
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L913) `virtual int SetPetStyle( int nChaNum, int nPetNum, int nPetStyle)` → [`SetPetStyle`](../../../symbols/1a.md#sym-1a5de86327b20bd39ecd425f9abf06fd82dd4ffa)
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L920) `virtual int SetPetFull( int nChaNum, int nPetNum, int nPetFull)` → [`SetPetFull`](../../../symbols/ba.md#sym-ba438962a4d784ab9c13151fdb6e06df80f10bf2)
- [L925–928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L925-L928) `virtual int SetPetInven( int nChaNum, int nPetNum, CByteStream &ByteStream )` → [`SetPetInven`](../../../symbols/0a.md#sym-0a094377c60ae0ab2cf0dd6b4273b297964845c6)
- [L934–942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L934-L942) `virtual int SetPetSkill( int nChaNum, int nPetNum, int nPetInvenType, int nPetInvenMID, int nPetInvenSID, int nPetInvenCMID, int nPetInvenCSID, int nPetInvenAvailable)` → [`SetPetSkill`](../../../symbols/c2.md#sym-c25e2e64c5a8aa4646f3bc29d627d801eaff83c5)
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L948) `virtual int DeletePet(int nChaNum, int nPetNum)` → [`DeletePet`](../../../symbols/05.md#sym-053281222833abc07adab0c926ebd27368a1b828)
- [L954–957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L954-L957) `virtual int GetPetSkill( int nChaNum, GLPET* pPet, DWORD dwPetNum )` → [`GetPetSkill`](../../../symbols/04.md#sym-04eadf27c3ae1f407625ae60d7725dc69bd02c2c)
- [L962–965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L962-L965) `virtual int GetPetInven( int nChaNum, GLPET* pPet, DWORD dwPetNum )` → [`GetPetInven`](../../../symbols/1f.md#sym-1f975d9dd72c731952cd09b1ffaa9033610a5dda)
- [L970–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L970-L973) `virtual int GetPet( GLPET* pPet, DWORD dwPetNum, DWORD dwClientID)` → [`GetPet`](../../../symbols/05.md#sym-05cd7460396a1c3cc1ccaf4f3959256c1d415393)
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L980) `virtual int GetPetFull( int nChaNum, DWORD dwPetNum )` → [`GetPetFull`](../../../symbols/a6.md#sym-a60cbd6c12b77cba2531574c8363729795986be6)
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L987) `virtual int GetRestorePetList( int nChaNum, std::vector<PET_RELIST> &vecPetReList )` → [`GetRestorePetList`](../../../symbols/83.md#sym-83805362bd76da44a862fa225629ea70f9eb5d68)
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L994) `virtual int RestorePet( DWORD dwPetNum, int nChaNum )` → [`RestorePet`](../../../symbols/60.md#sym-6054b805af4916dc35dacddab3da4b32cdedd334)
- [L1005–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1005-L1010) `virtual int UpdatePetSkin( int nChaNum, DWORD dwPetNum, int nPetSkinMID, int nPetSkinSID, int nPetSkinScale, int nPetSkinTime )` → [`UpdatePetSkin`](../../../symbols/a6.md#sym-a6edd039ba19f14c73a4e371e59d4163960dca6e)
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1014) `virtual int SetPetDualSkill( int nChaNum, int nPetNum, bool bDualSkill)` → [`SetPetDualSkill`](../../../symbols/3f.md#sym-3ff43ece4b215bcc9ccc5cb4e766bc1eac3bc0cd)
- [L1024–1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1024-L1028) `virtual int LogSMS( int nSendChaNum, int nReceiveChaNum, const TCHAR* szReceivePhone, const TCHAR* szSmsMsg )` → [`LogSMS`](../../../symbols/0e.md#sym-0e6597314f596df8b8ef39ba24c6246818ce6d72)
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1034) `virtual int LogRandomItem( const SLOGRANDOMOPTION &_sLOG )` → [`LogRandomItem`](../../../symbols/01.md#sym-01dd72fd3123e6e231ab79c7049185660038586f)
- [L1041–1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1041-L1043) `virtual int SetChaPhoneNumber( int nChaNum, const TCHAR* szPhoneNumber )` → [`SetChaPhoneNumber`](../../../symbols/0c.md#sym-0c653f35da07b4a8346ced59bdcde73371454ed9)
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1049) `virtual int LogPetAction( const SLOGPETACTION &_sLOG )` → [`LogPetAction`](../../../symbols/8b.md#sym-8b0c32d8cdb7924358c10f7e1acf9b42e8874e9f)
- [L1058–1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1058-L1061) `virtual int TerraUserPassCheck( const TCHAR* szTID, const TCHAR* szPasswd, int nCheckFlag )` → [`TerraUserPassCheck`](../../../symbols/ea.md#sym-eaa018f7e8d2ac0cef82aa25b5991adb5c0dabed)
- [L1070–1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1070-L1072) `virtual int DaumUserPassCheck(const TCHAR* szDaumGID, const TCHAR* szDaumPasswd, int nCheckFlag )` → [`DaumUserPassCheck`](../../../symbols/c6.md#sym-c6ff373416feb97b0737aebd7540fc507abec525)
- [L1082–1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1082-L1085) `virtual int ExciteUserPassCheck(const TCHAR* szUID, const TCHAR* szUserID, const TCHAR* szPasswd, int nCheckFlag )` → [`ExciteUserPassCheck`](../../../symbols/bb.md#sym-bb73e0366732ab916d45b98ecbc8e9c3c9c8da81)
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1094) `virtual int ThaiUserClassCheck( const TCHAR* szUsrIP )` → [`ThaiUserClassCheck`](../../../symbols/d0.md#sym-d08d7295c17a7a8dc913bdc3e6965e09c2b40b4c)
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1102) `virtual int MyUserClassCheck( const TCHAR* szUsrIP )` → [`MyUserClassCheck`](../../../symbols/c0.md#sym-c00c17ad9dab91883c322e978d4fe2f5c2dd2a39)
- [L1116–1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1116-L1122) `virtual int CreateVehicle( int nCharNum, const TCHAR* szVehicleName, int nVehicleType, int nVehicleCardMID, int nVehicleCardSID )` → [`CreateVehicle`](../../../symbols/f0.md#sym-f079c4f07dcdb5b49b160b92fd62eeb4e7eade84)
- [L1126–1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1126-L1130) `virtual int SetVehicleBooster( int nVehicleNum, int nCharNum, bool bBooster )` → [`SetVehicleBooster`](../../../symbols/62.md#sym-62d11b21b06dddcac4a5c2519074765a5d2c6742)
- [L1137–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1137-L1141) `virtual int SetVehicleBattery( int nVehicleNum, int nCharNum, int nVehicleBttery )` → [`SetVehicleBattery`](../../../symbols/c4.md#sym-c4b0815dec5e708cddd5898708cb4c6021882230)
- [L1148–1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1148-L1150) `virtual int GetVehicleBattery( int nVehicleNum, int nCharNum )` → [`GetVehicleBattery`](../../../symbols/6c.md#sym-6cf37b185f47b7e8eb5bc9c3bb5cccc6bbc4c4e1)
- [L1157–1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1157-L1159) `virtual int DeleteVehicle( int nVehicle, int nCharNum)` → [`DeleteVehicle`](../../../symbols/f0.md#sym-f03ec81f7ef8541bca4efa6fec76f4baa400eaa8)
- [L1164–1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1164-L1167) `virtual int GetVehicle( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum)` → [`GetVehicle`](../../../symbols/74.md#sym-74073f053ae7e4152ab5d95b64a54afc2bc24183)
- [L1172–1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1172-L1175) `virtual int GetVehicleInven( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )` → [`GetVehicleInven`](../../../symbols/20.md#sym-20caba28d26fcfed84cc79107e4b8e8663a19d26)
- [L1180–1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1180-L1183) `virtual int SetVehicleInven( int nVehicle, int nCharNum, CByteStream &ByteStream )` → [`SetVehicleInven`](../../../symbols/8a.md#sym-8a4b48dcb07192b96ee9ea77e54607d68392c7bc)
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1186) `virtual int GetVehicleColor( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )` → [`GetVehicleColor`](../../../symbols/8c.md#sym-8c3cc417ef7a7996828cd1c061ec1a849a4eefbf)
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1187) `virtual int SetVehicleColor( int nVehicle, int nCharNum, CByteStream &ByteStream )` → [`SetVehicleColor`](../../../symbols/0c.md#sym-0caa63b35ab4e7f8c2013f86bca09e785eef3dbc)
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1193) `virtual int LogVehicleAction( const SLOGVEHICLEACTION &_sLOG )` → [`LogVehicleAction`](../../../symbols/80.md#sym-80af8522a3b91dc1f9c06a9385f0387a278b112b)
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1197) `virtual int LogUserAttend( int nUserNum, std::vector<USER_ATTEND_INFO> &vecUserAttend )` → [`LogUserAttend`](../../../symbols/c4.md#sym-c45a42e50b7eb793e91b0e79381927a480d77869)
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1199) `virtual int InsertUserAttend( int nUserNum, int nCount, int nAttendReward )` → [`InsertUserAttend`](../../../symbols/7c.md#sym-7c5012e70a91e64c544d7a5c2c1c847735bafd87)
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1201) `virtual int InsertAttendItem( CString strPurKey, CString strUserID, int nItemMID, int nItemSID )` → [`InsertAttendItem`](../../../symbols/fb.md#sym-fbbb571becbcfa153ac77758e5def676f7b82c9a)
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1204) `virtual int UpdateUserMoneyAdd( DWORD dwUserID, LONGLONG lnUserMoney )` → [`UpdateUserMoneyAdd`](../../../symbols/82.md#sym-82dbd6a76bbe3b4742ad7e1589a91a9a027c6f13)
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1205) `virtual int UpdateUserLastInfoAdd( DWORD dwUserID, LONGLONG lnUserMoney )` → [`UpdateUserLastInfoAdd`](../../../symbols/90.md#sym-900c28237eb36dac7b92829d5d307ad862d9f938)
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1208) `virtual int EquipmentLockEnable (DWORD dwChaNum, char* szChaName, char* szEPin )` → [`EquipmentLockEnable`](../../../symbols/81.md#sym-81ed450432c9451380297d25774832ebfef1d70e)
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1209) `virtual int EquipmentLockInput (DWORD dwChaNum, char* szChaName, char* szEPin )` → [`EquipmentLockInput`](../../../symbols/a6.md#sym-a6e1dbfbe7ee99e6e25fd825ea9771fe09df39e9)
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1210) `virtual int EquipmentLockRecover (DWORD dwChaNum, char* szChaName, std::string& strEPin )` → [`EquipmentLockRecover`](../../../symbols/f4.md#sym-f4bee5101528a0ac698a4b4e35a77847454fe505)
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1211) `virtual int EquipmentLockRecoverChange (DWORD dwChaNum, char* szChaName, char* szEPin )` → [`EquipmentLockRecoverChange`](../../../symbols/5b.md#sym-5b44b272021221b28808efd28981af710e82682a)
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1212) `virtual int EquipmentLockRecoverDelete (DWORD dwChaNum, char* szChaName )` → [`EquipmentLockRecoverDelete`](../../../symbols/20.md#sym-2049e2f4b2945e48d0185932d8910215ba987fb8)
- [L1215–1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1215-L1218) `virtual void AddJob ( CDbAction *pDbActJob )` → [`AddJob`](../../../symbols/30.md#sym-306f4b22042cfa2aa3d9726e4f9eb55806168cea)
- [L1220–1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1220-L1223) `virtual void AddLogJob ( CDbAction *pDbActJob )` → [`AddLogJob`](../../../symbols/0b.md#sym-0ba0d59ee3a67bb223c6bda3d090fa5d4238476a)
- [L1225–1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1225-L1228) `virtual void AddUserJob ( CDbAction *pDbActJob )` → [`AddUserJob`](../../../symbols/fc.md#sym-fc998508e66570388f68e8e5a2aa4aca228233c4)
- [L1230–1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1230-L1233) `virtual void AddWebJob ( CDbAction *pDbActJob )` → [`AddWebJob`](../../../symbols/a7.md#sym-a7376ce8ccac1537b5e8a1f745778690c20ead64)

### SLOGITEMEXCHANGE — [L62–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L62-L110)

`SLOGITEMEXCHANGE( int _nNID_M, int _nNID_S, int _nSGNum, int _nSvrNum, int _nFldNum, int _nMakeType, LONGLONG _lnMakeNum, int _nFromType, int _nItemFrom, int _nToType, int _nItemTo, int _nExchangeFlag, int _nNum, int _nCOSTUME_MID, int _nCOSTUME_SID, short _nDamage, short _nDefense, short _nFire, short _nIce, short _nPoison, short _nElectric, short _nSpirit ) : m_nNID_M(_nNID_M) , m_nNID_S(_nNID_S) , m_nSGNum(_nSGNum) , m_nSvrNum(_nSvrNum) , m_nFldNum(_nFldNum) , m_nMakeType(_nMakeType) , m_lnMakeNum(_lnMakeNum) , m_nFromType(_nFromType) , m_nItemFrom(_nItemFrom) , m_nToType(_nToType) , m_nItemTo(_nItemTo) , m_nExchangeFlag(_nExchangeFlag) , m_nNum(_nNum) , m_nCOSTUME_MID(_nCOSTUME_MID) , m_nCOSTUME_SID(_nCOSTUME_SID) , m_nDamage(_nDamage) , m_nDefense(_nDefense) , m_nFire(_nFire) , m_nIce(_nIce) , m_nPoison(_nPoison) , m_nElectric(_nElectric) , m_nSpirit(_nSpirit)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGITEMEXCHANGE — [L112–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L112-L136)

`SLOGITEMEXCHANGE () : m_nNID_M(0) , m_nNID_S(0) , m_nSGNum(0) , m_nSvrNum(0) , m_nFldNum(0) , m_nMakeType(0) , m_lnMakeNum(0) , m_nFromType(0) , m_nItemFrom(0) , m_nToType(0) , m_nItemTo(0) , m_nExchangeFlag(0) , m_nNum(0) , m_nCOSTUME_MID(0) , m_nCOSTUME_SID(0) , m_nDamage(0) , m_nDefense(0) , m_nFire(0) , m_nIce(0) , m_nPoison(0) , m_nElectric(0) , m_nSpirit(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGMONEYEXCHANGE — [L151–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L151-L162)

`SLOGMONEYEXCHANGE () : m_nSGNum(0) , m_nSvrNum(0) , m_nFldNum(0) , m_nFromType(0) , m_nItemFrom(0) , m_nToType(0) , m_nItemTo(0) , m_lnPrice(0) , m_nExchangeFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGMONEYEXCHANGE — [L164–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L164-L188)

`SLOGMONEYEXCHANGE ( int _nSGNum, int _nSvrNum, int _nFldNum, int _nFromType, int _nItemFrom, int _nToType, int _nItemTo, LONGLONG _lnPrice, int _nExchangeFlag ) : m_nSGNum(_nSGNum) , m_nSvrNum(_nSvrNum) , m_nFldNum(_nFldNum) , m_nFromType(_nFromType) , m_nItemFrom(_nItemFrom) , m_nToType(_nToType) , m_nItemTo(_nItemTo) , m_lnPrice(_lnPrice) , m_nExchangeFlag(_nExchangeFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGITEMCONVERSION — [L215–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L215-L235)

`SLOGITEMCONVERSION () : m_nNIDMain(0) , m_nNIDSub(0) , m_nSGNum(0) , m_nSvrNum(0) , m_nFldNum(0) , m_nMakeType(0) , m_lnMakeNum(0) , m_nFromType(0) , m_nItemFrom(0) , m_nCOSTUME_MID(0) , m_nCOSTUME_SID(0) , m_nDamage(0) , m_nDefense(0) , m_nFire(0) , m_nIce(0) , m_nPoison(0) , m_nElectric(0) , m_nSpirit(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGITEMCONVERSION — [L237–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L237-L278)

`SLOGITEMCONVERSION ( int _nNIDMain, int _nNIDSub, int _nSGNum, int _nSvrNum, int _nFldNum, int _nMakeType, LONGLONG _lnMakeNum, int _nFromType, int _nItemFrom, int _nCOSTUME_MID, int _nCOSTUME_SID, short _nDamage, short _nDefense, short _nFire, short _nIce, short _nPoison, short _nElectric, short _nSpirit ) : m_nNIDMain(_nNIDMain) , m_nNIDSub(_nNIDSub) , m_nSGNum(_nSGNum) , m_nSvrNum(_nSvrNum) , m_nFldNum(_nFldNum) , m_nMakeType(_nMakeType) , m_lnMakeNum(_lnMakeNum) , m_nFromType(_nFromType) , m_nItemFrom(_nItemFrom) , m_nCOSTUME_MID(_nCOSTUME_MID) , m_nCOSTUME_SID(_nCOSTUME_SID) , m_nDamage(_nDamage) , m_nDefense(_nDefense) , m_nFire(_nFire) , m_nIce(_nIce) , m_nPoison(_nPoison) , m_nElectric(_nElectric) , m_nSpirit(_nSpirit)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGACTION — [L294–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L294-L304)

`SLOGACTION () : m_nCHARID(0) , m_nTYPE(0) , m_nTARTYPE(0) , m_nTARID(0) , m_nEXP(0) , m_nBRIGHT_POINT(0) , m_nLIFE_POINT(0) , m_nMONEY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGRANDOMOPTION — [L333–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L333-L350)

`SLOGRANDOMOPTION() : nNIDMain(0) , nNIDSub(0) , nSGNum(0) , nSvrNum(0) , nFldNum(0) , nMakeType(0) , lnMakeNum(0) , cOptTYPE1(0) , cOptTYPE2(0) , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) , nOptVALUE2(0) , nOptVALUE3(0) , nOptVALUE4(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGPETACTION — [L364–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L364-L371)

`SLOGPETACTION() : nPetNum(0) , nItemMID(0) , nItemSID(0) , nActionType(0) , nPetFull(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SLOGVEHICLEACTION — [L382–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L382-L389)

`SLOGVEHICLEACTION() : nVehicleNum(0) , nItemMID(0) , nItemSID(0) , nActionType(0) , nVehicleFull(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DelChaFriend — [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L398)

`virtual int DelChaFriend( int nChaP, int nChaS )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L398) **return_statement** `return 0;`

### AddChaFriend — [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L399)

`virtual int AddChaFriend( int nChaP, int nChaS )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L399) **return_statement** `return 0;`

### SetChaFriend — [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L400)

`virtual int SetChaFriend( int nChaP, int nChaS, int nFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L400) **return_statement** `return 0;`

### LogPartyMatch — [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L402)

`virtual int LogPartyMatch( int nSGNum, int nSvrNum, WORD wWin, WORD wLost )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L402) **return_statement** `return 0;`

### GetItemMaxNum — [L404–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L404-L408)

`virtual LONGLONG GetItemMaxNum( int nSGNum, int nSvrNum, int nFldNum, std::vector<VIEWLOGITEMEXCHANGEMAX> &v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L408) **return_statement** `return 0;`

### LogItemExchange — [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L410)

`virtual int LogItemExchange( const SLOGITEMEXCHANGE &sEXCHANGE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L410) **return_statement** `return 0;`

### LogMoneyExchange — [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L411)

`virtual int LogMoneyExchange( const SLOGMONEYEXCHANGE &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L411) **return_statement** `return 0;`

### LogItemConversion — [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L412)

`virtual int LogItemConversion( const SLOGITEMCONVERSION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L412) **return_statement** `return 0;`

### LogAction — [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L413)

`virtual int LogAction( const SLOGACTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L413) **return_statement** `return 0;`

### GetPurchaseItem — [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L421)

`virtual int GetPurchaseItem( CString strUID, std::vector<SHOPPURCHASE> &v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L421) **return_statement** `return 0;`

### SetPurchaseItem — [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L429)

`virtual int SetPurchaseItem( CString strPurKey, int nFlag=1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L429) **return_statement** `return 0;`

### UserChaNumIncrease — [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L434)

`virtual int UserChaNumIncrease( int nUserNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L434) **return_statement** `return 0;`

### SetChaStorageDate — [L445–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L445-L448)

`virtual int SetChaStorageDate( int nUserNum, int nStorageNum, __time64_t tTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L448) **return_statement** `return 0;`

### SetChaInvenNum — [L460–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L460-L462)

`virtual int SetChaInvenNum( int nChaNum, WORD wInvenLine )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L462) **return_statement** `return 0;`

### SetPremiumTime — [L467–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L467-L469)

`virtual int SetPremiumTime( int nUserNum, __time64_t tPremiumTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L469) **return_statement** `return 0;`

### SetLastCallPos — [L474–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L474-L477)

`virtual int SetLastCallPos( int nChaNum, DWORD dwMapID, D3DXVECTOR3 vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L477) **return_statement** `return 0;`

### CreateNewCharacter — [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L482)

`virtual int CreateNewCharacter(SCHARDATA2* pCharData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L482) **return_statement** `return 0;`

### CreateClub — [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L494)

`virtual int CreateClub(CString strClubName, DWORD dwChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L494) **return_statement** `return 0;`

### DeleteClub — [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L501)

`virtual int DeleteClub(DWORD dwClub, DWORD dwChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L501) **return_statement** `return 0;`

### SetClubRank — [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L508)

`virtual int SetClubRank(DWORD dwClub, DWORD dwRank)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L508) **return_statement** `return 0;`

### ReadClubMarkImage — [L510–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L510-L512)

`virtual int ReadClubMarkImage( DWORD dwClub, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L512) **return_statement** `return 0;`

### WriteClubMarkImage — [L514–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L514-L518)

`virtual int WriteClubMarkImage( DWORD dwClub, DWORD dwMarkVer, BYTE* pData, int nSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L518) **return_statement** `return 0;`

### SetClubDissolutionTime — [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L526)

`virtual int SetClubDissolutionTime(DWORD dwClub, __time64_t tDiss)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L526) **return_statement** `return 0;`

### SetClubAllianceSec — [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L534)

`virtual int SetClubAllianceSec(DWORD dwClub, __time64_t tSec)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L534) **return_statement** `return 0;`

### SetClubAllianceDis — [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L542)

`virtual int SetClubAllianceDis(DWORD dwClub, __time64_t tDis)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L542) **return_statement** `return 0;`

### SetClubAuthorityTime — [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L550)

`virtual int SetClubAuthorityTime(DWORD dwClub, __time64_t tAuthority)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L550) **return_statement** `return 0;`

### GetClubInfo — [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L557)

`virtual int GetClubInfo(std::vector<GLCLUBINFO> &vClub)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L557) **return_statement** `return 0;`

### GetClubMember — [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L564)

`virtual int GetClubMember(DWORD dwClub, std::vector<GLCLUBMEMBER> &vMember)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L564) **return_statement** `return 0;`

### AddClubMember — [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L571)

`virtual int AddClubMember(DWORD dwClub, DWORD dwChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L571) **return_statement** `return 0;`

### DeleteClubMember — [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L577)

`virtual int DeleteClubMember(DWORD dwChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L577) **return_statement** `return 0;`

### SetClubBattle — [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L585)

`virtual int SetClubBattle( DWORD dwClubP, DWORD dwClub, DWORD dwEndTime, int nAlliance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L585) **return_statement** `return 0;`

### EndClubBattle — [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L595)

`virtual int EndClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuFlag, int nGuKillNum, int nGuDeathNum, bool bAlliance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L595) **return_statement** `return 0;`

### SaveClubBattle — [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L604)

`virtual int SaveClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuKillNum, int nGuDeathNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L604) **return_statement** `return 0;`

### ReSetAllianceBattle — [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L612)

`virtual int ReSetAllianceBattle( DWORD dwClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L612) **return_statement** `return 0;`

### GetClubBattleInfo — [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L621)

`virtual int GetClubBattleInfo( DWORD dwClub, std::vector<GLCLUBBATTLE> &vBattleInfo )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L621) **return_statement** `return 0;`

### SetChaExp — [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L630)

`virtual int SetChaExp(int nChaNum, LONGLONG llExp)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L630) **return_statement** `return 0;`

### GetChaExp — [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L639)

`virtual LONGLONG GetChaExp(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L639) **return_statement** `return 0;`

### LogAppeal — [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L647)

`virtual int LogAppeal(int nSGNum, int nChaNum, CString strMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L647) **return_statement** `return 0;`

### GetClubRegion — [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L652)

`virtual int GetClubRegion(std::vector<GLGUID_DB> &vGUID_DB)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L652) **return_statement** `return 0;`

### SetClubRegion — [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L660)

`virtual int SetClubRegion(DWORD dwRegionID, DWORD dwClub=0, float fTax=0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L660) **return_statement** `return 0;`

### DelClubRegion — [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L667)

`virtual int DelClubRegion(DWORD dwRegionID, DWORD dwClub=0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L667) **return_statement** `return 0;`

### GetClubMoney — [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L674)

`virtual LONGLONG GetClubMoney(DWORD dwClub)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L674) **return_statement** `return 0;`

### SetClubMoney — [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L681)

`virtual int SetClubMoney(DWORD dwClub, LONGLONG llMoney)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L681) **return_statement** `return 0;`

### SetClubIncomeMoney — [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L688)

`virtual int SetClubIncomeMoney(DWORD dwClub, LONGLONG llMoney)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L688) **return_statement** `return 0;`

### GetClubIncomeMoney — [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L695)

`virtual LONGLONG GetClubIncomeMoney(DWORD dwClub)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L695) **return_statement** `return 0;`

### ReadClubStorage — [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L702)

`virtual int ReadClubStorage(DWORD dwClub, CByteStream &ByteStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L702) **return_statement** `return 0;`

### WriteClubStorage — [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L710)

`virtual int WriteClubStorage(DWORD dwClub, BYTE* pData, int nSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L710) **return_statement** `return 0;`

### LogHackProgram — [L722–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L722-L728)

`virtual int LogHackProgram( int nSGNum, int nSvrNum, int nUserNum, int nChaNum, int nHackProgramNum, const TCHAR* szComment)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L728) **return_statement** `return 0 ;`

### SetClubMasterFlags — [L736–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L736-L739)

`virtual int SetClubMasterFlags( DWORD dwClub, DWORD dwChaNum, DWORD dwSubMasterFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L739) **return_statement** `return 0 ;`

### SetClubAlliance — [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L750)

`virtual int SetClubAlliance(DWORD dwClubP, DWORD dwClubS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L750) **return_statement** `return 0 ;`

### DelClubAlliance — [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L757)

`virtual int DelClubAlliance(DWORD dwClubP, DWORD dwClubS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L757) **return_statement** `return 0;`

### GetClubAlliance — [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L763)

`virtual int GetClubAlliance ( std::vector< std::pair<DWORD,DWORD> > &vecAlliance )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L763) **return_statement** `return 0;`

### GetChatBlockTime — [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L768)

`virtual __time64_t GetChatBlockTime (int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L768) **return_statement** `return 0;`

### SetChatBlockTime — [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L773)

`virtual int SetChatBlockTime (int nUserNum, __time64_t tBlockTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L773) **return_statement** `return 0;`

### SetClubNotice — [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L778)

`virtual int SetClubNotice (DWORD dwClub, const char* szClubNotice)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L778) **return_statement** `return 0;`

### SetClubDeputy — [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L783)

`virtual int SetClubDeputy (DWORD dwClub, DWORD dwDeputy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L783) **return_statement** `return 0;`

### SetClubAuthority — [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L788)

`virtual int SetClubAuthority (DWORD dwClub, DWORD dwMasterID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L788) **return_statement** `return 0;`

### RenameCharacter — [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L798)

`virtual int RenameCharacter (DWORD dwChaNum, char* szCharName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L798) **return_statement** `return 0;`

### SetChaHairColor — [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L804)

`virtual int SetChaHairColor(DWORD dwChaNum, int nHairColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L804) **return_statement** `return 0;`

### SetChaHairStyle — [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L810)

`virtual int SetChaHairStyle(DWORD dwChaNum, int nHairStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L810) **return_statement** `return 0;`

### SetChaFaceStyle — [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L816)

`virtual int SetChaFaceStyle(DWORD dwChaNum, int nFaceStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L816) **return_statement** `return 0;`

### SetChaGenderChange — [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L823)

`virtual int SetChaGenderChange( DWORD dwChaNum, int nClass, int nSex, int nFace, int nHair, int nHairColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L823) **return_statement** `return 0;`

### SaveChaPos — [L843–856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L843-L856)

`virtual int SaveChaPos(DWORD dwChaNum, DWORD dwStartMapID, DWORD dwStartGate, FLOAT fStartPosX, FLOAT fStartPosY, FLOAT fStartPosZ, DWORD dwSaveMapID, FLOAT fSavePosX, FLOAT fSavePosY, FLOAT fSavePosZ, DWORD dwLastCallMapID, FLOAT fLastCallPosX, FLOAT fLastCallPosY, FLOAT fLastCallPosZ)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L856) **return_statement** `return 0;`

### CreatePet — [L871–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L871-L881)

`virtual int CreatePet( int nChaNum, const TCHAR* szPetName, int nPetType, int nPetMID, int nPetSID, int nPetStyle, int nPetColor, int nPetCardMID, int nPetCardSID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L881) **return_statement** `return 0;`

### RenamePet — [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L890)

`virtual int RenamePet( int nChaNum, int nPetNum, const TCHAR* szPetName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L890) **return_statement** `return 0;`

### ExchangePet — [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L897)

`virtual int ExchangePet(int nChaNum, int nPetNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L897) **return_statement** `return 0;`

### SetPetColor — [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L905)

`virtual int SetPetColor(int nChaNum, int nPetNum, int nPetColor)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L905) **return_statement** `return 0;`

### SetPetStyle — [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L913)

`virtual int SetPetStyle( int nChaNum, int nPetNum, int nPetStyle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L913) **return_statement** `return 0;`

### SetPetFull — [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L920)

`virtual int SetPetFull( int nChaNum, int nPetNum, int nPetFull)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L920) **return_statement** `return 0;`

### SetPetInven — [L925–928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L925-L928)

`virtual int SetPetInven( int nChaNum, int nPetNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L928) **return_statement** `return 0;`

### SetPetSkill — [L934–942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L934-L942)

`virtual int SetPetSkill( int nChaNum, int nPetNum, int nPetInvenType, int nPetInvenMID, int nPetInvenSID, int nPetInvenCMID, int nPetInvenCSID, int nPetInvenAvailable)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L942) **return_statement** `return 0;`

### DeletePet — [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L948)

`virtual int DeletePet(int nChaNum, int nPetNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L948) **return_statement** `return 0;`

### GetPetSkill — [L954–957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L954-L957)

`virtual int GetPetSkill( int nChaNum, GLPET* pPet, DWORD dwPetNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L957) **return_statement** `return 0;`

### GetPetInven — [L962–965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L962-L965)

`virtual int GetPetInven( int nChaNum, GLPET* pPet, DWORD dwPetNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L965) **return_statement** `return 0;`

### GetPet — [L970–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L970-L973)

`virtual int GetPet( GLPET* pPet, DWORD dwPetNum, DWORD dwClientID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L973) **return_statement** `return 0;`

### GetPetFull — [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L980)

`virtual int GetPetFull( int nChaNum, DWORD dwPetNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L980) **return_statement** `return 0;`

### GetRestorePetList — [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L987)

`virtual int GetRestorePetList( int nChaNum, std::vector<PET_RELIST> &vecPetReList )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L987) **return_statement** `return 0;`

### RestorePet — [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L994)

`virtual int RestorePet( DWORD dwPetNum, int nChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L994) **return_statement** `return 0;`

### UpdatePetSkin — [L1005–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1005-L1010)

`virtual int UpdatePetSkin( int nChaNum, DWORD dwPetNum, int nPetSkinMID, int nPetSkinSID, int nPetSkinScale, int nPetSkinTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1010) **return_statement** `return 0;`

### SetPetDualSkill — [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1014)

`virtual int SetPetDualSkill( int nChaNum, int nPetNum, bool bDualSkill)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1014) **return_statement** `return 0;`

### LogSMS — [L1024–1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1024-L1028)

`virtual int LogSMS( int nSendChaNum, int nReceiveChaNum, const TCHAR* szReceivePhone, const TCHAR* szSmsMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1028) **return_statement** `return 0;`

### LogRandomItem — [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1034)

`virtual int LogRandomItem( const SLOGRANDOMOPTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1034) **return_statement** `return 0;`

### SetChaPhoneNumber — [L1041–1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1041-L1043)

`virtual int SetChaPhoneNumber( int nChaNum, const TCHAR* szPhoneNumber )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1043) **return_statement** `return 0;`

### LogPetAction — [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1049)

`virtual int LogPetAction( const SLOGPETACTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1049) **return_statement** `return 0;`

### TerraUserPassCheck — [L1058–1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1058-L1061)

`virtual int TerraUserPassCheck( const TCHAR* szTID, const TCHAR* szPasswd, int nCheckFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1061) **return_statement** `return 0;`

### DaumUserPassCheck — [L1070–1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1070-L1072)

`virtual int DaumUserPassCheck(const TCHAR* szDaumGID, const TCHAR* szDaumPasswd, int nCheckFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1072) **return_statement** `return 0;`

### ExciteUserPassCheck — [L1082–1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1082-L1085)

`virtual int ExciteUserPassCheck(const TCHAR* szUID, const TCHAR* szUserID, const TCHAR* szPasswd, int nCheckFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1085) **return_statement** `return 0;`

### ThaiUserClassCheck — [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1094)

`virtual int ThaiUserClassCheck( const TCHAR* szUsrIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1094) **return_statement** `return 0;`

### MyUserClassCheck — [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1102)

`virtual int MyUserClassCheck( const TCHAR* szUsrIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1102) **return_statement** `return 0;`

### CreateVehicle — [L1116–1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1116-L1122)

`virtual int CreateVehicle( int nCharNum, const TCHAR* szVehicleName, int nVehicleType, int nVehicleCardMID, int nVehicleCardSID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1122) **return_statement** `return 0;`

### SetVehicleBooster — [L1126–1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1126-L1130)

`virtual int SetVehicleBooster( int nVehicleNum, int nCharNum, bool bBooster )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1130) **return_statement** `return 0;`

### SetVehicleBattery — [L1137–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1137-L1141)

`virtual int SetVehicleBattery( int nVehicleNum, int nCharNum, int nVehicleBttery )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1141) **return_statement** `return 0;`

### GetVehicleBattery — [L1148–1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1148-L1150)

`virtual int GetVehicleBattery( int nVehicleNum, int nCharNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1150) **return_statement** `return 0;`

### DeleteVehicle — [L1157–1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1157-L1159)

`virtual int DeleteVehicle( int nVehicle, int nCharNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1159) **return_statement** `return 0;`

### GetVehicle — [L1164–1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1164-L1167)

`virtual int GetVehicle( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1167) **return_statement** `return 0;`

### GetVehicleInven — [L1172–1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1172-L1175)

`virtual int GetVehicleInven( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1175) **return_statement** `return 0;`

### SetVehicleInven — [L1180–1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1180-L1183)

`virtual int SetVehicleInven( int nVehicle, int nCharNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1183) **return_statement** `return 0;`

### GetVehicleColor — [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1186)

`virtual int GetVehicleColor( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1186) **return_statement** `return 0;`

### SetVehicleColor — [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1187)

`virtual int SetVehicleColor( int nVehicle, int nCharNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1187) **return_statement** `return 0;`

### LogVehicleAction — [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1193)

`virtual int LogVehicleAction( const SLOGVEHICLEACTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1193) **return_statement** `return 0;`

### LogUserAttend — [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1197)

`virtual int LogUserAttend( int nUserNum, std::vector<USER_ATTEND_INFO> &vecUserAttend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1197) **return_statement** `return 0;`

### InsertUserAttend — [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1199)

`virtual int InsertUserAttend( int nUserNum, int nCount, int nAttendReward )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1199) **return_statement** `return 0;`

### InsertAttendItem — [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1201)

`virtual int InsertAttendItem( CString strPurKey, CString strUserID, int nItemMID, int nItemSID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1201) **return_statement** `return 0;`

### UpdateUserMoneyAdd — [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1204)

`virtual int UpdateUserMoneyAdd( DWORD dwUserID, LONGLONG lnUserMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1204) **return_statement** `return 0;`

### UpdateUserLastInfoAdd — [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1205)

`virtual int UpdateUserLastInfoAdd( DWORD dwUserID, LONGLONG lnUserMoney )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1205) **return_statement** `return 0;`

### EquipmentLockEnable — [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1208)

`virtual int EquipmentLockEnable (DWORD dwChaNum, char* szChaName, char* szEPin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1208) **return_statement** `return 0;`

### EquipmentLockInput — [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1209)

`virtual int EquipmentLockInput (DWORD dwChaNum, char* szChaName, char* szEPin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1209) **return_statement** `return 0;`

### EquipmentLockRecover — [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1210)

`virtual int EquipmentLockRecover (DWORD dwChaNum, char* szChaName, std::string& strEPin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1210) **return_statement** `return 0;`

### EquipmentLockRecoverChange — [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1211)

`virtual int EquipmentLockRecoverChange (DWORD dwChaNum, char* szChaName, char* szEPin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1211) **return_statement** `return 0;`

### EquipmentLockRecoverDelete — [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1212)

`virtual int EquipmentLockRecoverDelete (DWORD dwChaNum, char* szChaName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1212) **return_statement** `return 0;`

### AddJob — [L1215–1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1215-L1218)

`virtual void AddJob ( CDbAction *pDbActJob )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1217) **binary_expression** `0&&"<string>"`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1217) **call_expression** `GASSERT ( 0&&"<string>" )`

### AddLogJob — [L1220–1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1220-L1223)

`virtual void AddLogJob ( CDbAction *pDbActJob )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1222) **binary_expression** `0&&"<string>"`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1222) **call_expression** `GASSERT ( 0&&"<string>" )`

### AddUserJob — [L1225–1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1225-L1228)

`virtual void AddUserJob ( CDbAction *pDbActJob )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1227) **binary_expression** `0&&"<string>"`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1227) **call_expression** `GASSERT ( 0&&"<string>" )`

### AddWebJob — [L1230–1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1230-L1233)

`virtual void AddWebJob ( CDbAction *pDbActJob )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1232) **binary_expression** `0&&"<string>"`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1232) **call_expression** `GASSERT ( 0&&"<string>" )`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1217), [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1222), [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1227), [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1232)

## Lexical fallback (review macro or parser coverage)
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L395) `virtual int SaveCharacter( LPVOID _pbuffer ) = 0;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L396) `virtual int ReadUserInven( SCHARDATA2* pChaData2 ) = 0;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L517) `BYTE* pData,`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L873) `const TCHAR* szPetName,`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L956) `GLPET* pPet,`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L964) `GLPET* pPet,`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L971) `GLPET* pPet,`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1027) `const TCHAR* szReceivePhone,`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1059) `const TCHAR* szTID,`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1060) `const TCHAR* szPasswd,`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1070) `virtual int DaumUserPassCheck(const TCHAR* szDaumGID,`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1071) `const TCHAR* szDaumPasswd,`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1082) `virtual int ExciteUserPassCheck(const TCHAR* szUID,`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1083) `const TCHAR* szUserID,`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1084) `const TCHAR* szPasswd,`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1118) `const TCHAR* szVehicleName,`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1165) `GLVEHICLE* pVehicle,`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1173) `GLVEHICLE* pVehicle,`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1215) `virtual void AddJob ( CDbAction *pDbActJob )`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1220) `virtual void AddLogJob ( CDbAction *pDbActJob )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1225) `virtual void AddUserJob ( CDbAction *pDbActJob )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h#L1230) `virtual void AddWebJob ( CDbAction *pDbActJob )`
