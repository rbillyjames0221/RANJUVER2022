# RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h

Source: [RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h)

- Encoding: `utf-8-sig`; lines: 48
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L4) `GLCharData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)

## Types, fields, declarations, enumerators and macros
- [L6–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L6-L48) **class_specifier** `CFITemFactTimeDisplay`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L11) **enumerator** `SKILLTIME_DUMMY_BASE = NO_ID + 1`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L12) **enumerator** `SKILLTIME_DUMMY_SIZE = 5`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L13) **enumerator** `SKILLTIME_UNIT = 1000`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L14) **enumerator** `SKILLTIME_UNIT_END = SKILLTIME_UNIT + 10000`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L18) **declaration** `CFITemFactTimeDisplay ();`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L19) **declaration** `virtual ~CFITemFactTimeDisplay ();`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L22) **field_declaration** `void CreateSubControl ();`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L25) **field_declaration** `bool NEW_PLAY_SKILL ( const DWORD& dwSkillID, const WORD wLEVEL );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L26) **field_declaration** `UIGUID GET_EXIST_PLAY_SKILL_CONTROL ( const DWORD& dwSkillID );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L27) **field_declaration** `bool GET_PLAY_SKILLFACT ( const DWORD& dwSkillID, SFITEMFACT& sFITEMFACT );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L30) **field_declaration** `bool GET_SKILL_LIFE_TIME ( const DWORD& dwSkillID, const WORD wLEVEL, float& fLifeTime );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L33) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L34) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L37) **type_definition** `typedef std::pair<DWORD,UIGUID> SKILLTIME_PAIR;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L38) **type_definition** `typedef std::list<SKILLTIME_PAIR> SKILLTIME_DISPLAY_LIST;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L39) **type_definition** `typedef SKILLTIME_DISPLAY_LIST::iterator SKILLTIME_DISPLAY_LIST_ITER;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L41) **field_declaration** `SKILLTIME_DISPLAY_LIST m_SkillPlayList;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L42) **field_declaration** `UIGUID m_NEWID;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L44) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L47) **field_declaration** `CUIControl* m_pSkillUnitDummy[FITEMFACT_SIZE];`

## Global, member initializer and inline expression evidence
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L11) **binary_expression** `NO_ID + 1`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L14) **binary_expression** `SKILLTIME_UNIT + 10000`

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L12) `SKILLTIME_DUMMY_SIZE = 5,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L13) `SKILLTIME_UNIT = 1000,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/FItemFactTimeDisplay.h#L47) `CUIControl* m_pSkillUnitDummy[FITEMFACT_SIZE];`
