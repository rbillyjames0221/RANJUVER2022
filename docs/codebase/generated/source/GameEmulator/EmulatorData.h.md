# RanSource/GameEmulator/EmulatorData.h

Source: [RanSource/GameEmulator/EmulatorData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h)

- Encoding: `utf-8-sig`; lines: 58
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/GameEmulator/GameEmulator.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulator.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L6–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L6-L58) **struct_specifier** `SCHARSET`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L8) **field_declaration** `int nUserLevel;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L9) **field_declaration** `BOOL bMaxLevel;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L10) **field_declaration** `BOOL bMaxStats;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L11) **field_declaration** `BOOL bAllSkills;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L12) **field_declaration** `BOOL b1BGold;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L13) **field_declaration** `BOOL b100KContrib;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L14) **field_declaration** `BOOL b100KActivity;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L15) **field_declaration** `BOOL b100KSkillPoints;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L16) **field_declaration** `BOOL bChaGenderM;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L17) **field_declaration** `BOOL bChaGenderF;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L18) **field_declaration** `std::string strCharSet;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L19) **field_declaration** `std::string strCharName;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L20) **field_declaration** `std::string strChaClass;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L21) **field_declaration** `int nChaClass;`

## Function list
- [L23–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L23-L39) `SCHARSET() : nUserLevel( 0 ) , bMaxLevel( FALSE ) , bMaxStats( FALSE ) , bAllSkills( FALSE ) , b1BGold( FALSE ) , b100KContrib( FALSE ) , b100KActivity( FALSE ) , b100KSkillPoints ( FALSE ) , bChaGenderM( FALSE ) , bChaGenderF( FALSE ) , nChaClass( 1 )` → [`SCHARSET`](../../symbols/a9.md#sym-a9125d4a3e5b6c29b4418aab9d92d66e6888a513)
- [L41–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L41-L57) `void Assign( SCHARSET sProp )` → [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)

### SCHARSET — [L23–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L23-L39)

`SCHARSET() : nUserLevel( 0 ) , bMaxLevel( FALSE ) , bMaxStats( FALSE ) , bAllSkills( FALSE ) , b1BGold( FALSE ) , b100KContrib( FALSE ) , b100KActivity( FALSE ) , b100KSkillPoints ( FALSE ) , bChaGenderM( FALSE ) , bChaGenderF( FALSE ) , nChaClass( 1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L36) **assignment_expression** `strCharSet = "<string>"`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L37) **assignment_expression** `strCharName = "<string>"`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L38) **assignment_expression** `strChaClass = "<string>"`

### Assign — [L41–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L41-L57)

`void Assign( SCHARSET sProp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L43) **assignment_expression** `nUserLevel = sProp.nUserLevel`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L44) **assignment_expression** `bMaxLevel = sProp.bMaxLevel`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L45) **assignment_expression** `bMaxStats = sProp.bMaxStats`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L46) **assignment_expression** `bAllSkills = sProp.bAllSkills`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L47) **assignment_expression** `b1BGold = sProp.b1BGold`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L48) **assignment_expression** `b100KContrib = sProp.b100KContrib`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L49) **assignment_expression** `b100KActivity = sProp.b100KActivity`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L50) **assignment_expression** `b100KSkillPoints = sProp.b100KSkillPoints`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L51) **assignment_expression** `strCharSet = sProp.strCharSet`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L52) **assignment_expression** `strCharName = sProp.strCharName`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L53) **assignment_expression** `strChaClass = sProp.strChaClass`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L54) **assignment_expression** `bChaGenderM = sProp.bChaGenderM`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L55) **assignment_expression** `bChaGenderF = sProp.bChaGenderF`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/EmulatorData.h#L56) **assignment_expression** `nChaClass = sProp.nChaClass`
