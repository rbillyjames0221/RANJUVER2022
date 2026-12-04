# RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h

Source: [RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h)

- Encoding: `utf-8-sig`; lines: 153
- Parsed function definitions: 6; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L31) `task.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/task.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L33) `aligned_space.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/aligned_space.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/aligned_space.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L34) `partitioner.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/partitioner.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L35) `new` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L30-L31) **preproc_def** `#define __TBB_parallel_reduce_H`
- [L45–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L45-L65) **class_specifier** `finish_reduce`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L46) **field_declaration** `Body* const my_body;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L47) **field_declaration** `Body* right_zombie;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L48) **field_declaration** `aligned_space<Body,1> zombie_space;`
- [L70–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L70-L85) **class_specifier** `start_reduce`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L71) **type_definition** `typedef finish_reduce<Body> finish_type;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L72) **field_declaration** `Body* my_body;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L73) **field_declaration** `Range my_range;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L74) **field_declaration** `Partitioner my_partitioner;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L75) **field_declaration** `task* execute();`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L29) `#ifndef __TBB_parallel_reduce_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L30) `#define __TBB_parallel_reduce_H`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L152) `#endif`

## Function list
- [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L49-L53) `finish_reduce( Body* body ) : my_body(body), right_zombie(NULL)` → [`finish_reduce`](../../../../../symbols/ea.md#sym-eae2d56d3f90f2f5ddda7d9bc897304b45e47f03)
- [L54–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L54-L62) `task* execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L79–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L79-L84) `start_reduce( const Range& range, Body* body, const Partitioner &partitioner ) : my_body(body), my_range(range), my_partitioner(partitioner)` → [`start_reduce`](../../../../../symbols/e9.md#sym-e91f43f5a26b20ccfd4bdd13986d6e96117097d6)
- [L88–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L88-L108) `task* start_reduce<Range,Body,Partitioner>::execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L121–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L121-L127) `void parallel_reduce( const Range& range, Body& body )` → [`parallel_reduce`](../../../../../symbols/7f.md#sym-7f66ed7d3e3fca4b1ee749dc3ed1a625f68dfc6f)
- [L141–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L141-L147) `void parallel_reduce( const Range& range, Body& body, const Partitioner &partitioner )` → [`parallel_reduce`](../../../../../symbols/7f.md#sym-7f66ed7d3e3fca4b1ee749dc3ed1a625f68dfc6f)

### finish_reduce — [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L49-L53)

`finish_reduce( Body* body ) : my_body(body), right_zombie(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### execute — [L54–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L54-L62)

`task* execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L55) **if_statement** `if( Body* s = right_zombie )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L57) **binary_expression** `my_body!=s`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L57) **call_expression** `__TBB_ASSERT( my_body!=s, NULL )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L58) **call_expression** `my_body->join( *s )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L59) **call_expression** `s->~Body()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L61) **return_statement** `return NULL;`

### start_reduce — [L79–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L79-L84)

`start_reduce( const Range& range, Body* body, const Partitioner &partitioner ) : my_body(body), my_range(range), my_partitioner(partitioner)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### start_reduce<Range,Body,Partitioner>::execute — [L88–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L88-L108)

`task* start_reduce<Range,Body,Partitioner>::execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L90) **init_declarator** `* body = my_body`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L91) **call_expression** `is_stolen_task()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L91) **if_statement** `if( is_stolen_task() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L92) **call_expression** `parent()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L92) **call_expression** `static_cast<finish_type*>(parent() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L92) **init_declarator** `* p = static_cast<finish_type*>(parent() )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L93) **assignment_expression** `body = new( p->zombie_space.begin() ) Body(*body,split())`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L93) **call_expression** `p->zombie_space.begin()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L93) **call_expression** `split()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L93) **new_expression** `new( p->zombie_space.begin() ) Body(*body,split())`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L94) **assignment_expression** `my_body = p->right_zombie = body`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L94) **assignment_expression** `p->right_zombie = body`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L96) **init_declarator** `* next_task = NULL`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L97) **call_expression** `my_partitioner.should_execute_range(my_range, *this)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L97) **if_statement** `if ( my_partitioner.should_execute_range(my_range, *this))`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L98) **call_expression** `(*my_body)( my_range )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L100) **call_expression** `allocate_continuation()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L100) **init_declarator** `& c = *new( allocate_continuation()) finish_type(body)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L100) **new_expression** `new( allocate_continuation()) finish_type(body)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L101) **call_expression** `recycle_as_child_of(c)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L102) **call_expression** `c.set_ref_count(2)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103) **call_expression** `Partitioner(my_partitioner,split())`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103) **call_expression** `Range(my_range,split())`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103) **call_expression** `c.allocate_child()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103) **call_expression** `split()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103) **init_declarator** `& b = *new( c.allocate_child() ) start_reduce(Range(my_range,split()), body, Partitioner(my_partitioner,split()))`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103) **new_expression** `new( c.allocate_child() ) start_reduce(Range(my_range,split()), body, Partitioner(my_partitioner,split()))`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L104) **call_expression** `c.spawn(b)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L105) **assignment_expression** `next_task = this`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L107) **return_statement** `return next_task;`

### parallel_reduce — [L121–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L121-L127)

`void parallel_reduce( const Range& range, Body& body )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L122) **call_expression** `range.empty()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L122) **if_statement** `if( !range.empty() )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L122) **unary_expression** `!range.empty()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L124) **call_expression** `simple_partitioner()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L124) **call_expression** `task::allocate_root()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L124) **init_declarator** `& a = *new(task::allocate_root()) start_type(range,&body,simple_partitioner())`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L124) **new_expression** `new(task::allocate_root()) start_type(range,&body,simple_partitioner())`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L125) **call_expression** `task::spawn_root_and_wait( a )`

### parallel_reduce — [L141–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L141-L147)

`void parallel_reduce( const Range& range, Body& body, const Partitioner &partitioner )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L142) **call_expression** `range.empty()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L142) **if_statement** `if( !range.empty() )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L142) **unary_expression** `!range.empty()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L144) **call_expression** `task::allocate_root()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L144) **init_declarator** `& a = *new(task::allocate_root()) start_type(range,&body,partitioner)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L144) **new_expression** `new(task::allocate_root()) start_type(range,&body,partitioner)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L145) **call_expression** `task::spawn_root_and_wait( a )`

## Call-name cross-reference candidates
- [`Partitioner`](../../../../../symbols/1a.md#sym-1ab642090a7bae89be5f41d235f0095e7989a2c2): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103)
- [`Range`](../../../../../symbols/a1.md#sym-a16c5bbe4bf996740f257aa1e81bd57e4c52c8dd): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103)
- [`__TBB_ASSERT`](../../../../../symbols/3d.md#sym-3d3b0f9b5228c41bb95c45d54533dded6af19ec1): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L57)
- [`allocate_child`](../../../../../symbols/cc.md#sym-cc0cbae8a711a9dea73c70885c35516467301aa0): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103)
- [`allocate_continuation`](../../../../../symbols/6f.md#sym-6f4e6091e420f3edf6c9a8a225f053d3d46016d4): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L100)
- [`allocate_root`](../../../../../symbols/a2.md#sym-a26b8ad2fb2f1d3200c1210478a9a494910f5f59): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L124), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L144)
- [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L93)
- [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L122), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L142)
- [`is_stolen_task`](../../../../../symbols/b6.md#sym-b69e5d72c7e3bcbed5ce6dd5cedd9e3ccf1cc0c9): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L91)
- [`join`](../../../../../symbols/c4.md#sym-c455b38e076228392d1c751d14fe95da50519334): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L58)
- [`my_body`](../../../../../symbols/d6.md#sym-d6b6ba2fbf728ea53a6d520be592adcdb7ebe294): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L98)
- [`parent`](../../../../../symbols/d8.md#sym-d8fd39d0bbdd2dcf322d8b11390a4c5825b11495): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L92)
- [`recycle_as_child_of`](../../../../../symbols/bd.md#sym-bd568dbc411333ff1160a3e484737ccdb708ed49): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L101)
- [`set_ref_count`](../../../../../symbols/3f.md#sym-3f582347de93d957a581ee697931d08095282b09): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L102)
- [`should_execute_range`](../../../../../symbols/47.md#sym-47a7e53855dde3122e1195e4ae5fbca8e484bb66): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L97)
- [`simple_partitioner`](../../../../../symbols/d0.md#sym-d0ce4e9860301073dc14235d561c3286446f7d77): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L124)
- [`spawn`](../../../../../symbols/62.md#sym-6227120ab7544133388a6529a55e3c3aa773b62a): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L104)
- [`spawn_root_and_wait`](../../../../../symbols/3f.md#sym-3f230c9c72e9b7799ad95f72440a49a30a4a3ed5): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L125), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L145)
- [`split`](../../../../../symbols/94.md#sym-94d5cab6f5fe3422a447ab15436e7a672bc0c09a): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L93), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L103)
- [`static_cast`](../../../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L92)
- [`~Body`](../../../../../symbols/b4.md#sym-b44e6b02094d365077e2189963e691fef43bb6d6): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L59)

## Lexical fallback (review macro or parser coverage)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L46) `Body* const my_body;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L47) `Body* right_zombie;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L49) `finish_reduce( Body* body ) :`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L54) `task* execute() {`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L72) `Body* my_body;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L75) `task* execute();`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L79) `start_reduce( const Range& range, Body* body, const Partitioner &partitioner ) :`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L88) `task* start_reduce<Range,Body,Partitioner>::execute()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_reduce.h#L99) `else {`
