# RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h

Source: [RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h)

- Encoding: `utf-8-sig`; lines: 88
- Parsed function definitions: 2; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L31) `tbb_stddef.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L30-L31) **preproc_def** `#define __TBB_task_scheduler_init_H`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L40) **class_specifier** `scheduler`
- [L48–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L48-L84) **class_specifier** `task_scheduler_init`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L50) **field_declaration** `internal::scheduler* my_scheduler;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L53) **field_declaration** `static const int automatic = -1;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L56) **field_declaration** `static const int deferred = -2;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L68) **field_declaration** `void initialize( int number_of_threads=automatic );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L71) **field_declaration** `void terminate();`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L29) `#ifndef __TBB_task_scheduler_init_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L30) `#define __TBB_task_scheduler_init_H`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L88) `#endif`

## Function list
- [L74–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L74-L76) `task_scheduler_init( int number_of_threads=automatic ) : my_scheduler(NULL)` → [`task_scheduler_init`](../../../../../symbols/7a.md#sym-7af7c9b9a7eebaaa369ae0624763326e8b5bdeec)
- [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L79-L83) `~task_scheduler_init()` → [`~task_scheduler_init`](../../../../../symbols/f4.md#sym-f4027b14bed075e598ec8edd2c9103e69d378b96)

### task_scheduler_init — [L74–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L74-L76)

`task_scheduler_init( int number_of_threads=automatic ) : my_scheduler(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L75) **call_expression** `initialize( number_of_threads )`

### ~task_scheduler_init — [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L79-L83)

`~task_scheduler_init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L80) **if_statement** `if( my_scheduler )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L81) **call_expression** `terminate()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L82) **call_expression** `internal::poison_pointer( my_scheduler )`

## Call-name cross-reference candidates
- [`initialize`](../../../../../symbols/47.md#sym-4728f278b1371bfd6c3804c60f121bb5b72b9089): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L75)
- [`poison_pointer`](../../../../../symbols/3a.md#sym-3a4c78566cc61691211eab08f8bc5c0bfb5b90e6): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L82)
- [`terminate`](../../../../../symbols/e2.md#sym-e261fbd24a6484c58a56a1cf2750b8e0ddf8fada): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L81)

## Lexical fallback (review macro or parser coverage)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L50) `internal::scheduler* my_scheduler;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L53) `static const int automatic = -1;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task_scheduler_init.h#L56) `static const int deferred = -2;`
