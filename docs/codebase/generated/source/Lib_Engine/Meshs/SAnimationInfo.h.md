# RanSource/Lib_Engine/Meshs/SAnimationInfo.h

Source: [RanSource/Lib_Engine/Meshs/SAnimationInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h)

- Encoding: `cp949`; lines: 277
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L3) `./DxAniKeys.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxAniKeys.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniKeys.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L5) `./CharacterSound.h` — basename-candidate: [RanSource/Lib_Engine/DxSound/CharacterSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/CharacterSound.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L6) `./DxPieceDefine.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxPieceDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxPieceDefine.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L7) `./DxAniBoneScale.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxAniBoneScale.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L8) `../DxEffect/EffAni/DxEffAni.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h)

## Types, fields, declarations, enumerators and macros
- [L10–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L10-L19) **enum_specifier** `EMANICONINFO`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L12) **enumerator** `ACF_NEWINFO = 0x0001`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L13) **enumerator** `ACF_LOOP = 0x0010`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L14) **enumerator** `ACF_UPBODY = 0x0100`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L15) **enumerator** `ACF_DOWNBODY = 0x0200`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L16) **enumerator** `ACF_SZNAME = 128`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L17) **enumerator** `ACF_DIV = 8`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L18) **enumerator** `ACF_STRIKE = 9`
- [L21–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L21-L42) **struct_specifier** `SANIMCONINFO_101`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L23) **field_declaration** `TCHAR m_szName[ACF_SZNAME];`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L24) **field_declaration** `TCHAR m_szSkeletion[ACF_SZNAME];`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L26) **field_declaration** `DWORD m_dwFlag;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L27) **field_declaration** `DWORD m_dwSTime;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L28) **field_declaration** `DWORD m_dwETime, m_dwETimeOrig;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L29) **field_declaration** `DWORD m_UNITTIME;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L31) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L32) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L34) **field_declaration** `WORD m_wDivCount;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L35) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L44–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L44-L67) **struct_specifier** `SANIMCONINFO_102`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L46) **field_declaration** `TCHAR m_szName[ACF_SZNAME];`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L47) **field_declaration** `TCHAR m_szSkeletion[ACF_SZNAME];`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L49) **field_declaration** `DWORD m_dwFlag;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L50) **field_declaration** `DWORD m_dwSTime;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L51) **field_declaration** `DWORD m_dwETime, m_dwETimeOrig;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L52) **field_declaration** `DWORD m_UNITTIME;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L54) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L55) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L57) **field_declaration** `WORD m_wDivCount;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L58) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L60) **field_declaration** `SChaSoundData_102 m_ChaSoundData;`
- [L69–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L69-L92) **struct_specifier** `SANIMCONINFO_103`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L71) **field_declaration** `TCHAR m_szName[ACF_SZNAME];`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L72) **field_declaration** `TCHAR m_szSkeletion[ACF_SZNAME];`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L74) **field_declaration** `DWORD m_dwFlag;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L75) **field_declaration** `DWORD m_dwSTime;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L76) **field_declaration** `DWORD m_dwETime, m_dwETimeOrig;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L77) **field_declaration** `DWORD m_UNITTIME;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L79) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L80) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L82) **field_declaration** `WORD m_wDivCount;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L83) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L85) **field_declaration** `SChaSoundData_103 m_ChaSoundData;`
- [L94–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L94-L101) **enum_specifier** `EMSTRIKE_EFF`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L96) **enumerator** `EMSF_NULL = 0`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L97) **enumerator** `EMSF_SELFBODY = 1`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L98) **enumerator** `EMSF_TARGET = 2`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L100) **enumerator** `EMSF_SIZE = 3`
- [L103–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L103-L115) **struct_specifier** `SANIMSTRIKE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L105) **field_declaration** `EMPIECECHAR m_emPiece;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L106) **field_declaration** `EMSTRIKE_EFF m_emEffect;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L107) **field_declaration** `DWORD m_dwFrame;`
- [L117–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L117-L143) **struct_specifier** `SANIMCONINFO_104`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L119) **field_declaration** `TCHAR m_szName[ACF_SZNAME];`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L120) **field_declaration** `TCHAR m_szSkeletion[ACF_SZNAME];`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L122) **field_declaration** `DWORD m_dwFlag;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L123) **field_declaration** `DWORD m_dwSTime;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L124) **field_declaration** `DWORD m_dwETime, m_dwETimeOrig;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L125) **field_declaration** `DWORD m_UNITTIME;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L127) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L128) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L130) **field_declaration** `WORD m_wDivCount;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L131) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L133) **field_declaration** `WORD m_wStrikeCount;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L134) **field_declaration** `SANIMSTRIKE m_sStrikeEff[ACF_STRIKE];`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L136) **field_declaration** `SChaSoundData_103 m_ChaSoundData;`
- [L145–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L145-L176) **struct_specifier** `SANIMCONINFO_105`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L147) **type_definition** `typedef std::list<DxEffAniData*> EFFANILIST;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L148) **type_definition** `typedef std::list<DxEffAniData*>::iterator EFFANILIST_ITER;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L150) **field_declaration** `TCHAR m_szName[ACF_SZNAME];`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L151) **field_declaration** `TCHAR m_szSkeletion[ACF_SZNAME];`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L153) **field_declaration** `DWORD m_dwFlag;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L154) **field_declaration** `DWORD m_dwSTime;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L155) **field_declaration** `DWORD m_dwETime, m_dwETimeOrig;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L156) **field_declaration** `DWORD m_UNITTIME;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L158) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L159) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L161) **field_declaration** `WORD m_wDivCount;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L162) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L164) **field_declaration** `WORD m_wStrikeCount;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L165) **field_declaration** `SANIMSTRIKE m_sStrikeEff[ACF_STRIKE];`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L167) **field_declaration** `SChaSoundData_103 m_ChaSoundData;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L169) **field_declaration** `EFFANILIST m_listEffAni;`
- [L178–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L178-L220) **struct_specifier** `SANIMCONINFO_106`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L180) **type_definition** `typedef std::list<DxEffAniData*> EFFANILIST;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L181) **type_definition** `typedef std::list<DxEffAniData*>::iterator EFFANILIST_ITER;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L183) **field_declaration** `TCHAR m_szName[ACF_SZNAME];`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L184) **field_declaration** `TCHAR m_szSkeletion[ACF_SZNAME];`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L186) **field_declaration** `DWORD m_dwFlag;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L187) **field_declaration** `DWORD m_dwSTime;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L188) **field_declaration** `DWORD m_dwETime, m_dwETimeOrig;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L189) **field_declaration** `DWORD m_UNITTIME;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L191) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L192) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L194) **field_declaration** `WORD m_wDivCount;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L195) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L197) **field_declaration** `WORD m_wStrikeCount;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L198) **field_declaration** `SANIMSTRIKE m_sStrikeEff[ACF_STRIKE];`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L200) **field_declaration** `SChaSoundData m_ChaSoundData;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L202) **field_declaration** `EFFANILIST m_listEffAni;`
- [L222–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L222-L277) **struct_specifier** `SANIMCONINFO`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L226) **enumerator** `VERSION = 0x0200`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L227) **enumerator** `VERSION_ENCODE = 0x0200`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L230) **type_definition** `typedef std::list<DxEffAniData*> EFFANILIST;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L231) **type_definition** `typedef std::list<DxEffAniData*>::iterator EFFANILIST_ITER;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L233) **field_declaration** `TCHAR m_szName[ACF_SZNAME];`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L234) **field_declaration** `TCHAR m_szSkeletion[ACF_SZNAME];`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L236) **field_declaration** `DWORD m_dwFlag;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L237) **field_declaration** `DWORD m_dwSTime;`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L238) **field_declaration** `DWORD m_dwETime, m_dwETimeOrig;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L239) **field_declaration** `DWORD m_UNITTIME;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L241) **field_declaration** `EMANI_MAINTYPE m_MainType;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L242) **field_declaration** `EMANI_SUBTYPE m_SubType;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L244) **field_declaration** `WORD m_wDivCount;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L245) **field_declaration** `WORD m_wDivFrame[ACF_DIV];`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L247) **field_declaration** `WORD m_wStrikeCount;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L248) **field_declaration** `SANIMSTRIKE m_sStrikeEff[ACF_STRIKE];`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L250) **field_declaration** `SChaSoundData m_ChaSoundData;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L252) **field_declaration** `EFFANILIST m_listEffAni;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L253) **field_declaration** `DxAniScale* m_pAniScale;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L255) **declaration** `SANIMCONINFO();`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L256) **declaration** `~SANIMCONINFO();`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L257) **field_declaration** `void CleanUp();`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L259) **field_declaration** `BOOL LoadFile ( const TCHAR *szFileName, LPDIRECT3DDEVICEQ pd3dDevice=NULL );`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L260) **field_declaration** `void LoadFile_0101 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L261) **field_declaration** `void LoadFile_0102 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L262) **field_declaration** `void LoadFile_0103 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L263) **field_declaration** `void LoadFile_0104 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L264) **field_declaration** `void LoadFile_0105 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L265) **field_declaration** `void LoadFile_0106 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L266) **field_declaration** `void LoadFile_0107 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L269) **field_declaration** `void LoadFile_0108_0109_0110 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L270) **field_declaration** `void LoadFile_0111_0112_0114_0115 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L272) **field_declaration** `void LoadFile_0200 ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L274) **field_declaration** `BOOL SaveFile ( const TCHAR *szFileName );`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L276) **field_declaration** `SANIMCONINFO& operator = ( SANIMCONINFO &value );`

## Function list
- [L37–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L37-L41) `SANIMCONINFO_101()` → [`SANIMCONINFO_101`](../../../symbols/96.md#sym-96a867e08910d0e68e84a32fb65d198e525ad36e)
- [L62–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L62-L66) `SANIMCONINFO_102()` → [`SANIMCONINFO_102`](../../../symbols/2b.md#sym-2bbe58b32dcf454c9ca1fc0337c5fa1111e9af61)
- [L87–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L87-L91) `SANIMCONINFO_103()` → [`SANIMCONINFO_103`](../../../symbols/49.md#sym-499430e04aa943f6b92f1f8c65773f9447f8a458)
- [L109–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L109-L114) `SANIMSTRIKE () : m_emPiece(PIECE_RHAND), m_emEffect(EMSF_TARGET), m_dwFrame(0)` → [`SANIMSTRIKE`](../../../symbols/d6.md#sym-d609d8fa4b49a90673886f8dca6f98d7ffac2690)
- [L138–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L138-L142) `SANIMCONINFO_104()` → [`SANIMCONINFO_104`](../../../symbols/27.md#sym-27d8b06905f98450036788e8733b5cb8ccc32f68)
- [L171–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L171-L175) `SANIMCONINFO_105()` → [`SANIMCONINFO_105`](../../../symbols/71.md#sym-71b7fb26855699fe3fd8487752c52cb1c1fc8541)
- [L204–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L204-L219) `SANIMCONINFO_106 () : m_dwFlag(ACF_LOOP\|ACF_NEWINFO), m_dwSTime(0), m_dwETime(0), m_dwETimeOrig(0), m_UNITTIME(0), m_MainType(AN_GUARD_N), m_SubType(AN_SUB_NONE), m_wDivCount(0), m_wStrikeCount(0)` → [`SANIMCONINFO_106`](../../../symbols/5a.md#sym-5a2b6a46ebc2144d0c0ca37dc3349e02c664303f)

### SANIMCONINFO_101 — [L37–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L37-L41)

`SANIMCONINFO_101()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L39) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L39) **call_expression** `memset( m_szName, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L39) **sizeof_expression** `sizeof(TCHAR)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L40) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L40) **call_expression** `memset( m_szSkeletion, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L40) **sizeof_expression** `sizeof(TCHAR)`

### SANIMCONINFO_102 — [L62–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L62-L66)

`SANIMCONINFO_102()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L64) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L64) **call_expression** `memset( m_szName, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L64) **sizeof_expression** `sizeof(TCHAR)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L65) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L65) **call_expression** `memset( m_szSkeletion, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L65) **sizeof_expression** `sizeof(TCHAR)`

### SANIMCONINFO_103 — [L87–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L87-L91)

`SANIMCONINFO_103()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L89) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L89) **call_expression** `memset( m_szName, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L89) **sizeof_expression** `sizeof(TCHAR)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L90) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L90) **call_expression** `memset( m_szSkeletion, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L90) **sizeof_expression** `sizeof(TCHAR)`

### SANIMSTRIKE — [L109–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L109-L114)

`SANIMSTRIKE () : m_emPiece(PIECE_RHAND), m_emEffect(EMSF_TARGET), m_dwFrame(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SANIMCONINFO_104 — [L138–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L138-L142)

`SANIMCONINFO_104()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L140) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L140) **call_expression** `memset( m_szName, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L140) **sizeof_expression** `sizeof(TCHAR)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L141) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L141) **call_expression** `memset( m_szSkeletion, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L141) **sizeof_expression** `sizeof(TCHAR)`

### SANIMCONINFO_105 — [L171–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L171-L175)

`SANIMCONINFO_105()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L173) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L173) **call_expression** `memset( m_szName, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L173) **sizeof_expression** `sizeof(TCHAR)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L174) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L174) **call_expression** `memset( m_szSkeletion, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L174) **sizeof_expression** `sizeof(TCHAR)`

### SANIMCONINFO_106 — [L204–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L204-L219)

`SANIMCONINFO_106 () : m_dwFlag(ACF_LOOP\|ACF_NEWINFO), m_dwSTime(0), m_dwETime(0), m_dwETimeOrig(0), m_UNITTIME(0), m_MainType(AN_GUARD_N), m_SubType(AN_SUB_NONE), m_wDivCount(0), m_wStrikeCount(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L205) **binary_expression** `ACF_LOOP\|ACF_NEWINFO`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L216) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L216) **call_expression** `memset( m_szName, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L216) **sizeof_expression** `sizeof(TCHAR)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L217) **binary_expression** `sizeof(TCHAR)*ACF_SZNAME`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L217) **call_expression** `memset( m_szSkeletion, 0, sizeof(TCHAR)*ACF_SZNAME )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L217) **sizeof_expression** `sizeof(TCHAR)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L218) **binary_expression** `sizeof(WORD)*ACF_DIV`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L218) **call_expression** `memset ( m_wDivFrame, 0, sizeof(WORD)*ACF_DIV )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L218) **sizeof_expression** `sizeof(WORD)`

## Call-name cross-reference candidates
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L40), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L65), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L89), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L90), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L140), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L141), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L173), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L174), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L216), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L217), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L218)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L12) `ACF_NEWINFO = 0x0001,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L13) `ACF_LOOP = 0x0010,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L14) `ACF_UPBODY = 0x0100,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L15) `ACF_DOWNBODY = 0x0200,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L16) `ACF_SZNAME = 128,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L17) `ACF_DIV = 8,`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L18) `ACF_STRIKE = 9,`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L96) `EMSF_NULL = 0,`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L97) `EMSF_SELFBODY = 1,`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L98) `EMSF_TARGET = 2,`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L100) `EMSF_SIZE = 3`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L147) `typedef std::list<DxEffAniData*> EFFANILIST;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L148) `typedef std::list<DxEffAniData*>::iterator EFFANILIST_ITER;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L180) `typedef std::list<DxEffAniData*> EFFANILIST;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L181) `typedef std::list<DxEffAniData*>::iterator EFFANILIST_ITER;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L226) `VERSION = 0x0200,`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L227) `VERSION_ENCODE = 0x0200,`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L230) `typedef std::list<DxEffAniData*> EFFANILIST;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L231) `typedef std::list<DxEffAniData*>::iterator EFFANILIST_ITER;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L253) `DxAniScale* m_pAniScale;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L259) `BOOL LoadFile ( const TCHAR *szFileName, LPDIRECT3DDEVICEQ pd3dDevice=NULL );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L274) `BOOL SaveFile ( const TCHAR *szFileName );`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h#L276) `SANIMCONINFO& operator = ( SANIMCONINFO &value );`
