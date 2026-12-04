# RanSource/Lib_Client/NpcTalk/NpcDialogue.h

Source: [RanSource/Lib_Client/NpcTalk/NpcDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h)

- Encoding: `cp949`; lines: 73
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L12) `vector` — external/unresolved
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L13) `./NpcDialogueCase.h` — relative-exact: [RanSource/Lib_Client/NpcTalk/NpcDialogueCase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogueCase.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L15) `./NpcTalkCondition.h` — relative-exact: [RanSource/Lib_Client/NpcTalk/NpcTalkCondition.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkCondition.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L16) `../../Lib_Engine/Common/BaseStream.h` — relative-casefold: [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)

## Types, fields, declarations, enumerators and macros
- [L19–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L19-L72) **class_specifier** `CNpcDialogue`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L22) **enumerator** `VERSION=0x0003`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L23) **type_definition** `typedef std::vector<CNpcDialogueCase*> DLGCASE;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L24) **type_definition** `typedef DLGCASE::iterator DLGCASE_ITER;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L25) **type_definition** `typedef DLGCASE::const_iterator DLGCASE_CITER;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L28) **field_declaration** `DWORD m_dwNID;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L29) **field_declaration** `DLGCASE m_vecCase;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L32) **declaration** `CNpcDialogue ();`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L33) **declaration** `virtual ~CNpcDialogue ();`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L36) **field_declaration** `void Reset ();`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L39) **field_declaration** `DWORD FindConditionSatisfied ( GLCHARLOGIC *pCHAR );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L40) **field_declaration** `DWORD FindNonCondition ();`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L43) **field_declaration** `DWORD AddCase ( const CNpcDialogueCase &sCase );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L44) **field_declaration** `BOOL DelCase ( const CNpcDialogueCase *pCase );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L45) **field_declaration** `BOOL DelCase ( DWORD dwIndex );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L48) **field_declaration** `DWORD ToUp ( DWORD dwNID );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L49) **field_declaration** `DWORD ToDown ( DWORD dwNID );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L52) **field_declaration** `const DLGCASE& GetDlgCaseVec () const;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L53) **field_declaration** `CNpcDialogueCase* GetDlgCase ( DWORD dwIndex );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L56) **field_declaration** `void SetDlgNID ( const DWORD NativeID );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L57) **field_declaration** `DWORD GetDlgNID ();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L60) **field_declaration** `BOOL LOAD_0001 ( basestream& SFile );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L61) **field_declaration** `BOOL LOAD_0002 ( basestream& SFile );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L62) **field_declaration** `BOOL LOAD_0003 ( basestream& SFile );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L65) **field_declaration** `BOOL SaveFile ( CSerialFile& SFile );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L66) **field_declaration** `BOOL LoadFile ( basestream& SFile );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L68) **field_declaration** `BOOL SaveCSVFile ( std::fstream &SFile );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L71) **field_declaration** `CNpcDialogue& operator= ( const CNpcDialogue& rNpcDialog );`

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L23) `typedef std::vector<CNpcDialogueCase*> DLGCASE;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L39) `DWORD FindConditionSatisfied ( GLCHARLOGIC *pCHAR );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L44) `BOOL DelCase ( const CNpcDialogueCase *pCase );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcDialogue.h#L53) `CNpcDialogueCase* GetDlgCase ( DWORD dwIndex );`
