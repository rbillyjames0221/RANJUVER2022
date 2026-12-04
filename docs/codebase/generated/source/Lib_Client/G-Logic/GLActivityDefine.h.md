# RanSource/Lib_Client/G-Logic/GLActivityDefine.h

Source: [RanSource/Lib_Client/G-Logic/GLActivityDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h)

- Encoding: `utf-8-sig`; lines: 50
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L11-L12) **preproc_def** `#define GLACTIVITY_DEFINE_H_`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L17-L18) **preproc_def** `#define ACTIVITY_TITLE_MSG_SIZE 250`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L18-L19) **preproc_def** `#define CHARACTER_BADGE_TIME 2.0f`
- [L21–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L21-L27) **enum_specifier** `EMACTIVITY_NOTIFY`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L23) **enumerator** `EMACTIVITY_NOTIFY_NONE = 0`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L24) **enumerator** `EMACTIVITY_NOTIFY_AROUND = 1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L25) **enumerator** `EMACTIVITY_NOTIFY_ALLSERVER = 2`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L26) **enumerator** `EMACTIVITY_NOTIFY_SIZE = 3`
- [L29–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L29-L42) **enum_specifier** `EMACTIVITY_TYPE`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L31) **enumerator** `EMACTIVITY_TYPE_REACH_LEVEL = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L32) **enumerator** `EMACTIVITY_TYPE_KILL_MOB = 1`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L33) **enumerator** `EMACTIVITY_TYPE_KILL_PLAYER = 2`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L34) **enumerator** `EMACTIVITY_TYPE_REACH_MAP = 3`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L35) **enumerator** `EMACTIVITY_TYPE_TAKE_ITEM = 4`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L36) **enumerator** `EMACTIVITY_TYPE_USE_ITEM = 5`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L37) **enumerator** `EMACTIVITY_TYPE_REACH_ACTIVITY = 6`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L38) **enumerator** `EMACTIVITY_TYPE_COMPLETE_QUEST = 7`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L39) **enumerator** `EMACTIVITY_TYPE_ACTIVITY_POINT = 8`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L40) **enumerator** `EMACTIVITY_TYPE_QUESTION_BOX = 9`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L41) **enumerator** `EMACTIVITY_TYPE_SIZE = 10`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L46) **declaration** `extern std::string ACTIVITY_NOTIFY[EMACTIVITY_NOTIFY_SIZE];`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L47) **declaration** `extern std::string ACTIVITY_MID[EMACTIVITY_TYPE_SIZE];`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L10) `#ifndef GLACTIVITY_DEFINE_H_`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L11) `#define GLACTIVITY_DEFINE_H_`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L13) `#if _MSC_VER > 1000`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L15) `#endif`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L17) `#define ACTIVITY_TITLE_MSG_SIZE 250`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L18) `#define CHARACTER_BADGE_TIME 2.0f`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L50) `#endif`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L13) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L23) `EMACTIVITY_NOTIFY_NONE = 0,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L24) `EMACTIVITY_NOTIFY_AROUND = 1,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L25) `EMACTIVITY_NOTIFY_ALLSERVER = 2,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L26) `EMACTIVITY_NOTIFY_SIZE = 3,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L31) `EMACTIVITY_TYPE_REACH_LEVEL = 0,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L32) `EMACTIVITY_TYPE_KILL_MOB = 1,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L33) `EMACTIVITY_TYPE_KILL_PLAYER = 2,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L34) `EMACTIVITY_TYPE_REACH_MAP = 3,`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L35) `EMACTIVITY_TYPE_TAKE_ITEM = 4,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L36) `EMACTIVITY_TYPE_USE_ITEM = 5,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L37) `EMACTIVITY_TYPE_REACH_ACTIVITY = 6,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L38) `EMACTIVITY_TYPE_COMPLETE_QUEST = 7,`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L39) `EMACTIVITY_TYPE_ACTIVITY_POINT = 8,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L40) `EMACTIVITY_TYPE_QUESTION_BOX = 9,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityDefine.h#L41) `EMACTIVITY_TYPE_SIZE = 10,`
