# RanSource/Tik/TbbLib/include/tbb/parallel_for.h

Source: [RanSource/Tik/TbbLib/include/tbb/parallel_for.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h)

- Encoding: `utf-8-sig`; lines: 118
- Parsed function definitions: 4; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L31) `task.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/task.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L33) `partitioner.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/partitioner.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L34) `new` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L30-L31) **preproc_def** `#define __TBB_parallel_for_H`
- [L44–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L44-L56) **class_specifier** `start_for`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L45) **field_declaration** `Range my_range;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L46) **field_declaration** `const Body my_body;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L47) **field_declaration** `Partitioner my_partitioner;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L48) **field_declaration** `task* execute();`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L29) `#ifndef __TBB_parallel_for_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L30) `#define __TBB_parallel_for_H`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L117) `#endif`

## Function list
- [L50–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L50-L55) `start_for( const Range& range, const Body& body, const Partitioner& partitioner ) : my_range(range), my_body(body), my_partitioner(partitioner)` → [`start_for`](../../../../../symbols/16.md#sym-16a41d940c3571c309f96c9b989333da05e23c19)
- [L59–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L59-L72) `task* start_for<Range,Body,Partitioner>::execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L86–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L86-L92) `void parallel_for( const Range& range, const Body& body )` → [`parallel_for`](../../../../../symbols/46.md#sym-469a645d9ce53e997db4a5ccd19d4ee9492deb1c)
- [L106–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L106-L112) `void parallel_for( const Range& range, const Body& body, const Partitioner& partitioner )` → [`parallel_for`](../../../../../symbols/46.md#sym-469a645d9ce53e997db4a5ccd19d4ee9492deb1c)

### start_for — [L50–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L50-L55)

`start_for( const Range& range, const Body& body, const Partitioner& partitioner ) : my_range(range), my_body(body), my_partitioner(partitioner)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### start_for<Range,Body,Partitioner>::execute — [L59–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L59-L72)

`task* start_for<Range,Body,Partitioner>::execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L61) **call_expression** `my_partitioner.should_execute_range(my_range, *this)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L61) **if_statement** `if( my_partitioner.should_execute_range(my_range, *this) )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L62) **call_expression** `my_body( my_range )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L63) **return_statement** `return NULL;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L65) **call_expression** `allocate_continuation()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L65) **init_declarator** `& c = *new( allocate_continuation() ) empty_task`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L65) **new_expression** `new( allocate_continuation() ) empty_task`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L66) **call_expression** `recycle_as_child_of(c)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L67) **call_expression** `c.set_ref_count(2)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68) **call_expression** `Partitioner(my_partitioner,split())`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68) **call_expression** `Range(my_range,split())`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68) **call_expression** `c.allocate_child()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68) **call_expression** `split()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68) **init_declarator** `& b = *new( c.allocate_child() ) start_for(Range(my_range,split()),my_body,Partitioner(my_partitioner,split()))`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68) **new_expression** `new( c.allocate_child() ) start_for(Range(my_range,split()),my_body,Partitioner(my_partitioner,split()))`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L69) **call_expression** `c.spawn(b)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L70) **return_statement** `return this;`

### parallel_for — [L86–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L86-L92)

`void parallel_for( const Range& range, const Body& body )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L87) **call_expression** `range.empty()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L87) **if_statement** `if( !range.empty() )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L87) **unary_expression** `!range.empty()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L89) **call_expression** `simple_partitioner()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L89) **call_expression** `task::allocate_root()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L89) **init_declarator** `& a = *new(task::allocate_root()) start_type(range,body,simple_partitioner())`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L89) **new_expression** `new(task::allocate_root()) start_type(range,body,simple_partitioner())`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L90) **call_expression** `task::spawn_root_and_wait(a)`

### parallel_for — [L106–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L106-L112)

`void parallel_for( const Range& range, const Body& body, const Partitioner& partitioner )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L107) **call_expression** `range.empty()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L107) **if_statement** `if( !range.empty() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L107) **unary_expression** `!range.empty()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L109) **call_expression** `task::allocate_root()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L109) **init_declarator** `& a = *new(task::allocate_root()) start_type(range,body,partitioner)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L109) **new_expression** `new(task::allocate_root()) start_type(range,body,partitioner)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L110) **call_expression** `task::spawn_root_and_wait(a)`

## Call-name cross-reference candidates
- [`Partitioner`](../../../../../symbols/1a.md#sym-1ab642090a7bae89be5f41d235f0095e7989a2c2): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68)
- [`Range`](../../../../../symbols/a1.md#sym-a16c5bbe4bf996740f257aa1e81bd57e4c52c8dd): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68)
- [`allocate_child`](../../../../../symbols/cc.md#sym-cc0cbae8a711a9dea73c70885c35516467301aa0): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68)
- [`allocate_continuation`](../../../../../symbols/6f.md#sym-6f4e6091e420f3edf6c9a8a225f053d3d46016d4): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L65)
- [`allocate_root`](../../../../../symbols/a2.md#sym-a26b8ad2fb2f1d3200c1210478a9a494910f5f59): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L89), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L109)
- [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L87), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L107)
- [`my_body`](../../../../../symbols/d6.md#sym-d6b6ba2fbf728ea53a6d520be592adcdb7ebe294): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L62)
- [`recycle_as_child_of`](../../../../../symbols/bd.md#sym-bd568dbc411333ff1160a3e484737ccdb708ed49): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L66)
- [`set_ref_count`](../../../../../symbols/3f.md#sym-3f582347de93d957a581ee697931d08095282b09): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L67)
- [`should_execute_range`](../../../../../symbols/47.md#sym-47a7e53855dde3122e1195e4ae5fbca8e484bb66): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L61)
- [`simple_partitioner`](../../../../../symbols/d0.md#sym-d0ce4e9860301073dc14235d561c3286446f7d77): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L89)
- [`spawn`](../../../../../symbols/62.md#sym-6227120ab7544133388a6529a55e3c3aa773b62a): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L69)
- [`spawn_root_and_wait`](../../../../../symbols/3f.md#sym-3f230c9c72e9b7799ad95f72440a49a30a4a3ed5): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L90), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L110)
- [`split`](../../../../../symbols/94.md#sym-94d5cab6f5fe3422a447ab15436e7a672bc0c09a): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L68)

## Lexical fallback (review macro or parser coverage)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L48) `task* execute();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L59) `task* start_for<Range,Body,Partitioner>::execute()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_for.h#L64) `} else {`
