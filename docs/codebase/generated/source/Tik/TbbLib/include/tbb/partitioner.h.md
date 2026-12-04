# RanSource/Tik/TbbLib/include/tbb/partitioner.h

Source: [RanSource/Tik/TbbLib/include/tbb/partitioner.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h)

- Encoding: `utf-8-sig`; lines: 80
- Parsed function definitions: 6; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L31) `task.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/task.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L30-L31) **preproc_def** `#define __TBB_partitioner_H`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L37) **declaration** `size_t get_initial_auto_partitioner_divisor();`
- [L43–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L43-L52) **class_specifier** `simple_partitioner`
- [L58–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L58-L76) **class_specifier** `auto_partitioner`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L59) **field_declaration** `size_t num_chunks;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L60) **field_declaration** `static const size_t VICTIM_CHUNKS = 4;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L29) `#ifndef __TBB_partitioner_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L30) `#define __TBB_partitioner_H`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L80) `#endif`

## Function list
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L45) `simple_partitioner()` → [`simple_partitioner`](../../../../../symbols/d0.md#sym-d0ce4e9860301073dc14235d561c3286446f7d77)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L46) `simple_partitioner(simple_partitioner &partitioner, split)` → [`simple_partitioner`](../../../../../symbols/d0.md#sym-d0ce4e9860301073dc14235d561c3286446f7d77)
- [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L49-L51) `inline bool should_execute_range(const Range &r, const task &t)` → [`should_execute_range`](../../../../../symbols/47.md#sym-47a7e53855dde3122e1195e4ae5fbca8e484bb66)
- [L63–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L63-L64) `auto_partitioner() : num_chunks(internal::get_initial_auto_partitioner_divisor())` → [`auto_partitioner`](../../../../../symbols/a8.md#sym-a8542fb95d5594401c481aff1fd283da1eac306d)
- [L66–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L66-L68) `auto_partitioner(auto_partitioner &partitioner, split) : num_chunks(partitioner.num_chunks/2)` → [`auto_partitioner`](../../../../../symbols/a8.md#sym-a8542fb95d5594401c481aff1fd283da1eac306d)
- [L71–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L71-L75) `inline bool should_execute_range(const Range &r, const task &t)` → [`should_execute_range`](../../../../../symbols/47.md#sym-47a7e53855dde3122e1195e4ae5fbca8e484bb66)

### simple_partitioner — [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L45)

`simple_partitioner()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### simple_partitioner — [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L46)

`simple_partitioner(simple_partitioner &partitioner, split)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### should_execute_range — [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L49-L51)

`inline bool should_execute_range(const Range &r, const task &t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L50) **call_expression** `r.is_divisible()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L50) **return_statement** `return !r.is_divisible();`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L50) **unary_expression** `!r.is_divisible()`

### auto_partitioner — [L63–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L63-L64)

`auto_partitioner() : num_chunks(internal::get_initial_auto_partitioner_divisor())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L63) **call_expression** `internal::get_initial_auto_partitioner_divisor()`

### auto_partitioner — [L66–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L66-L68)

`auto_partitioner(auto_partitioner &partitioner, split) : num_chunks(partitioner.num_chunks/2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L66) **binary_expression** `partitioner.num_chunks/2`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L67) **assignment_expression** `partitioner.num_chunks /= 2`

### should_execute_range — [L71–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L71-L75)

`inline bool should_execute_range(const Range &r, const task &t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L72) **binary_expression** `num_chunks < VICTIM_CHUNKS`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L72) **binary_expression** `t.is_stolen_task() && num_chunks < VICTIM_CHUNKS`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L72) **call_expression** `t.is_stolen_task()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L72) **if_statement** `if (t.is_stolen_task() && num_chunks < VICTIM_CHUNKS)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L73) **assignment_expression** `num_chunks = VICTIM_CHUNKS`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L74) **binary_expression** `!r.is_divisible() \|\| num_chunks == 1`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L74) **binary_expression** `num_chunks == 1`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L74) **call_expression** `r.is_divisible()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L74) **return_statement** `return !r.is_divisible() \|\| num_chunks == 1;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L74) **unary_expression** `!r.is_divisible()`

## Call-name cross-reference candidates
- [`get_initial_auto_partitioner_divisor`](../../../../../symbols/48.md#sym-48b39fadadd5af9c7ba595aebcb3f71556357b8e): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L63)
- [`is_divisible`](../../../../../symbols/43.md#sym-43b63d81c9aa8f96af28aa5ef5d431fe3b7c5d03): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L50), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L74)
- [`is_stolen_task`](../../../../../symbols/b6.md#sym-b69e5d72c7e3bcbed5ce6dd5cedd9e3ccf1cc0c9): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L72)

## Lexical fallback (review macro or parser coverage)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h#L60) `static const size_t VICTIM_CHUNKS = 4;`
