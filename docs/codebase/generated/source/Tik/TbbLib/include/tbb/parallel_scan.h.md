# RanSource/Tik/TbbLib/include/tbb/parallel_scan.h

Source: [RanSource/Tik/TbbLib/include/tbb/parallel_scan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h)

- Encoding: `utf-8-sig`; lines: 340
- Parsed function definitions: 15; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L31) `task.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/task.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L33) `aligned_space.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/aligned_space.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/aligned_space.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L34) `new` — external/unresolved
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L35) `partitioner.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/partitioner.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/partitioner.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L30-L31) **preproc_def** `#define __TBB_parallel_scan_H`
- [L41–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L41-L43) **struct_specifier** `pre_scan_tag`
- [L47–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L47-L49) **struct_specifier** `final_scan_tag`
- [L57–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L57-L84) **class_specifier** `final_sum`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L59) **field_declaration** `Body body;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L61) **field_declaration** `aligned_space<Range,1> range;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L63) **field_declaration** `Body* stuff_last;`
- [L89–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L89-L146) **class_specifier** `sum_node`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L90) **type_definition** `typedef final_sum<Range,Body> final_sum_type;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L92) **field_declaration** `final_sum_type *incoming;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L93) **field_declaration** `final_sum_type *body;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L94) **field_declaration** `Body *stuff_last;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L96) **field_declaration** `final_sum_type *left_sum;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L97) **field_declaration** `sum_node *left;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L98) **field_declaration** `sum_node *right;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L99) **field_declaration** `bool left_is_final;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L100) **field_declaration** `Range range;`
- [L151–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L151-L184) **class_specifier** `finish_scan`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L152) **type_definition** `typedef sum_node<Range,Body> sum_node_type;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L153) **type_definition** `typedef final_sum<Range,Body> final_sum_type;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L154) **field_declaration** `final_sum_type** const sum;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L155) **field_declaration** `sum_node_type*& return_slot;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L157) **field_declaration** `final_sum_type* right_zombie;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L158) **field_declaration** `sum_node_type& result;`
- [L189–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L189-L219) **class_specifier** `start_scan`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L190) **type_definition** `typedef sum_node<Range,Body> sum_node_type;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L191) **type_definition** `typedef final_sum<Range,Body> final_sum_type;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L192) **field_declaration** `final_sum_type* body;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L194) **field_declaration** `final_sum_type** sum;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L195) **field_declaration** `sum_node_type** return_slot;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L197) **field_declaration** `sum_node_type* parent_sum;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L198) **field_declaration** `bool is_final;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L199) **field_declaration** `bool is_right_child;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L200) **field_declaration** `Range range;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L201) **field_declaration** `Partitioner partitioner;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L202) **field_declaration** `task* execute();`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L29) `#ifndef __TBB_parallel_scan_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L30) `#define __TBB_parallel_scan_H`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L339) `#endif`

## Function list
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L42) `static bool is_final_scan()` → [`is_final_scan`](../../../../../symbols/7e.md#sym-7ebf780a76a09bc5a6dd4672d97c3f0be6335d13)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L48) `static bool is_final_scan()` → [`is_final_scan`](../../../../../symbols/7e.md#sym-7ebf780a76a09bc5a6dd4672d97c3f0be6335d13)
- [L65–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L65-L69) `final_sum( Body& body_ ) : body(body_,split())` → [`final_sum`](../../../../../symbols/2d.md#sym-2d65b38f812c5a6666b7e4c8c0d3671a08e2e16c)
- [L70–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L70-L72) `~final_sum()` → [`~final_sum`](../../../../../symbols/4a.md#sym-4a63a4b4b250b831f562bef364880ea26e27a354)
- [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L73-L76) `void finish_construction( const Range& range_, Body* stuff_last_ )` → [`finish_construction`](../../../../../symbols/cb.md#sym-cbe08661a083d6ee8c912612bdbb8934da902517)
- [L78–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L78-L83) `task* execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L101–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L101-L111) `sum_node( const Range range_, bool left_is_final_ ) : left_sum(NULL), left(NULL), right(NULL), left_is_final(left_is_final_), range(range_)` → [`sum_node`](../../../../../symbols/a6.md#sym-a6a152b6cc5a0f86fda9ff87c4bdcd78f3bece3c)
- [L112–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L112-L123) `task* create_child( const Range& range, final_sum_type& f, sum_node* n, final_sum_type* incoming, Body* stuff_last )` → [`create_child`](../../../../../symbols/a6.md#sym-a673b3d4cbc93477adcba1d75d3d760548fc8136)
- [L124–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L124-L140) `task* execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L160–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L160-L174) `task* execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L176–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L176-L183) `finish_scan( sum_node_type*& return_slot_, final_sum_type** sum_, sum_node_type& result_ ) : sum(sum_), return_slot(return_slot_), right_zombie(NULL), result(result_)` → [`finish_scan`](../../../../../symbols/9c.md#sym-9c96538c2deb411230c86d443ac35b4a9112f90d)
- [L204–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L204-L218) `start_scan( sum_node_type*& return_slot_, const Range& range_, final_sum_type& body_, const Partitioner& partitioner_, final_sum_type**sum_, bool is_final_, sum_node_type* parent_sum_ ) : body(&body_), sum(sum_), return_slot(&return_slot_), parent_sum(parent_sum_), is_final(is_final_), is_right_child(false), range(range_), partitioner(partitioner_)` → [`start_scan`](../../../../../symbols/5f.md#sym-5fde7b832fa73436a1207f16e222434da5565288)
- [L222–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L222-L274) `task* start_scan<Range,Body,Partitioner>::execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L293–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L293-L319) `void parallel_scan( const Range& range, Body& body, const Partitioner& partitioner )` → [`parallel_scan`](../../../../../symbols/62.md#sym-624747b0a8b6d6aa92ad9e7d37b26ba2bc473029)
- [L333–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L333-L335) `inline void parallel_scan( const Range& range, Body& body )` → [`parallel_scan`](../../../../../symbols/62.md#sym-624747b0a8b6d6aa92ad9e7d37b26ba2bc473029)

### is_final_scan — [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L42)

`static bool is_final_scan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L42) **return_statement** `return false;`

### is_final_scan — [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L48)

`static bool is_final_scan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L48) **return_statement** `return true;`

### final_sum — [L65–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L65-L69)

`final_sum( Body& body_ ) : body(body_,split())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L66) **call_expression** `split()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L68) **call_expression** `poison_pointer(stuff_last)`

### ~final_sum — [L70–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L70-L72)

`~final_sum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L71) **call_expression** `range.begin()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L71) **call_expression** `range.begin()->~Range()`

### finish_construction — [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L73-L76)

`void finish_construction( const Range& range_, Body* stuff_last_ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L74) **call_expression** `range.begin()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L74) **new_expression** `new( range.begin() ) Range(range_)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L75) **assignment_expression** `stuff_last = stuff_last_`

### execute — [L78–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L78-L83)

`task* execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L79) **call_expression** `body( *range.begin(), final_scan_tag() )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L79) **call_expression** `final_scan_tag()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L79) **call_expression** `range.begin()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L80) **if_statement** `if( stuff_last )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L81) **call_expression** `stuff_last->assign(body)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L82) **return_statement** `return NULL;`

### sum_node — [L101–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L101-L111)

`sum_node( const Range range_, bool left_is_final_ ) : left_sum(NULL), left(NULL), right(NULL), left_is_final(left_is_final_), range(range_)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L109) **call_expression** `poison_pointer(body)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L110) **call_expression** `poison_pointer(incoming)`

### create_child — [L112–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L112-L123)

`task* create_child( const Range& range, final_sum_type& f, sum_node* n, final_sum_type* incoming, Body* stuff_last )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L113) **if_statement** `if( !n )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L113) **unary_expression** `!n`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L114) **call_expression** `f.recycle_as_child_of( *this )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L115) **call_expression** `f.finish_construction( range, stuff_last )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L116) **return_statement** `return &f;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L118) **assignment_expression** `n->body = &f`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L119) **assignment_expression** `n->incoming = incoming`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L120) **assignment_expression** `n->stuff_last = stuff_last`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L121) **return_statement** `return n;`

### execute — [L124–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L124-L140)

`task* execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L125) **if_statement** `if( body )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L126) **if_statement** `if( incoming )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L127) **call_expression** `left_sum->body.reverse_join( incoming->body )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L128) **call_expression** `recycle_as_continuation()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L129) **init_declarator** `& c = *this`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L130) **call_expression** `Range(range,split())`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L130) **call_expression** `c.create_child(Range(range,split()),*left_sum,right,left_sum,stuff_last)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L130) **call_expression** `split()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L130) **init_declarator** `* b = c.create_child(Range(range,split()),*left_sum,right,left_sum,stuff_last)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L131) **call_expression** `c.create_child(range,*body,left,incoming,NULL)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L131) **conditional_expression** `left_is_final ? NULL : c.create_child(range,*body,left,incoming,NULL)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L131) **init_declarator** `* a = left_is_final ? NULL : c.create_child(range,*body,left,incoming,NULL)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L132) **binary_expression** `(a!=NULL)+(b!=NULL)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L132) **binary_expression** `a!=NULL`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L132) **binary_expression** `b!=NULL`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L132) **call_expression** `set_ref_count( (a!=NULL)+(b!=NULL) )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L133) **assignment_expression** `body = NULL`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L134) **call_expression** `spawn(*b)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L134) **if_statement** `if( a )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L135) **assignment_expression** `a = b`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L136) **return_statement** `return a;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L138) **return_statement** `return NULL;`

### execute — [L160–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L160-L174)

`task* execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161) **binary_expression** `(result.left!=NULL)+(result.right!=NULL)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161) **binary_expression** `result.left!=NULL`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161) **binary_expression** `result.ref_count()==(result.left!=NULL)+(result.right!=NULL)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161) **binary_expression** `result.right!=NULL`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161) **call_expression** `__TBB_ASSERT( result.ref_count()==(result.left!=NULL)+(result.right!=NULL), NULL )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161) **call_expression** `result.ref_count()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L162) **if_statement** `if( result.left )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L163) **assignment_expression** `result.left_is_final = false`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L164) **binary_expression** `right_zombie && sum`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L164) **if_statement** `if( right_zombie && sum )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L165) **call_expression** `((*sum)->body).reverse_join(result.left_sum->body)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L166) **call_expression** `__TBB_ASSERT( !return_slot, NULL )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L166) **unary_expression** `!return_slot`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L167) **binary_expression** `right_zombie \|\| result.right`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L167) **if_statement** `if( right_zombie \|\| result.right )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L168) **assignment_expression** `return_slot = &result`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L170) **call_expression** `destroy( result )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L172) **binary_expression** `right_zombie && !sum`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L172) **binary_expression** `right_zombie && !sum && !result.right`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L172) **call_expression** `destroy(*right_zombie)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L172) **if_statement** `if( right_zombie && !sum && !result.right )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L172) **unary_expression** `!result.right`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L172) **unary_expression** `!sum`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L173) **return_statement** `return NULL;`

### finish_scan — [L176–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L176-L183)

`finish_scan( sum_node_type*& return_slot_, final_sum_type** sum_, sum_node_type& result_ ) : sum(sum_), return_slot(return_slot_), right_zombie(NULL), result(result_)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L182) **call_expression** `__TBB_ASSERT( !return_slot, NULL )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L182) **unary_expression** `!return_slot`

### start_scan — [L204–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L204-L218)

`start_scan( sum_node_type*& return_slot_, const Range& range_, final_sum_type& body_, const Partitioner& partitioner_, final_sum_type**sum_, bool is_final_, sum_node_type* parent_sum_ ) : body(&body_), sum(sum_), return_slot(&return_slot_), parent_sum(parent_sum_), is_final(is_final_), is_right_child(false), range(range_), partitioner(partitioner_)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L217) **call_expression** `__TBB_ASSERT( !*return_slot, NULL )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L217) **unary_expression** `!*return_slot`

### start_scan<Range,Body,Partitioner>::execute — [L222–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L222-L274)

`task* start_scan<Range,Body,Partitioner>::execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L224) **call_expression** `parent()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L224) **call_expression** `static_cast<finish_pass1_type*>( parent() )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L224) **conditional_expression** `parent_sum ? static_cast<finish_pass1_type*>( parent() ) : NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L224) **init_declarator** `* p = parent_sum ? static_cast<finish_pass1_type*>( parent() ) : NULL`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L228) **binary_expression** `body!=p->result.left_sum`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L228) **binary_expression** `is_right_child && (is_stolen_task() \|\| body!=p->result.left_sum)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L228) **binary_expression** `is_stolen_task() \|\| body!=p->result.left_sum`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L228) **call_expression** `is_stolen_task()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L228) **init_declarator** `treat_as_stolen = is_right_child && (is_stolen_task() \|\| body!=p->result.left_sum)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L229) **if_statement** `if( treat_as_stolen )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L231) **assignment_expression** `body = new( allocate_root() ) final_sum_type(body->body)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L231) **assignment_expression** `p->right_zombie = body = new( allocate_root() ) final_sum_type(body->body)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L231) **call_expression** `allocate_root()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L231) **new_expression** `new( allocate_root() ) final_sum_type(body->body)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L232) **assignment_expression** `is_final = false`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L234) **init_declarator** `* next_task = NULL`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L235) **binary_expression** `is_right_child && !treat_as_stolen`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L235) **binary_expression** `is_right_child && !treat_as_stolen \|\| partitioner.should_execute_range(range, *this)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L235) **call_expression** `partitioner.should_execute_range(range, *this)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L235) **if_statement** `if( is_right_child && !treat_as_stolen \|\| partitioner.should_execute_range(range, *this) )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L235) **unary_expression** `!treat_as_stolen`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L236) **if_statement** `if( is_final )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L237) **call_expression** `(body->body)( range, final_scan_tag() )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L237) **call_expression** `final_scan_tag()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L238) **if_statement** `if( sum )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L239) **call_expression** `(body->body)( range, pre_scan_tag() )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L239) **call_expression** `pre_scan_tag()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L240) **if_statement** `if( sum )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L241) **assignment_expression** `*sum = body`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L242) **call_expression** `__TBB_ASSERT( !*return_slot, NULL )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L242) **unary_expression** `!*return_slot`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L245) **if_statement** `if( parent_sum )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L246) **assignment_expression** `result = new(allocate_additional_child_of(*parent_sum)) sum_node_type(range,/*left_is_final=*/is_final)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L246) **call_expression** `allocate_additional_child_of(*parent_sum)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L246) **new_expression** `new(allocate_additional_child_of(*parent_sum)) sum_node_type(range,/*left_is_final=*/is_final)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L248) **assignment_expression** `result = new(task::allocate_root()) sum_node_type(range,/*left_is_final=*/is_final)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L248) **call_expression** `task::allocate_root()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L248) **new_expression** `new(task::allocate_root()) sum_node_type(range,/*left_is_final=*/is_final)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L249) **call_expression** `allocate_continuation()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L249) **init_declarator** `& c = *new( allocate_continuation()) finish_pass1_type(*return_slot,sum,*result)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L249) **new_expression** `new( allocate_continuation()) finish_pass1_type(*return_slot,sum,*result)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L251) **call_expression** `c.allocate_child()`
- [L251–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L251-L258) **init_declarator** `& b = *new( c.allocate_child() ) start_scan( /*return_slot=*/result->right, /*range=*/Range(range,split()), /*body=*/ *body, /*partitioner=*/ Partitioner(partitioner,split()), sum, is_final, result)`
- [L251–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L251-L258) **new_expression** `new( c.allocate_child() ) start_scan( /*return_slot=*/result->right, /*range=*/Range(range,split()), /*body=*/ *body, /*partitioner=*/ Partitioner(partitioner,split()), sum, is_final, result)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L253) **call_expression** `Range(range,split())`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L253) **call_expression** `split()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L255) **call_expression** `Partitioner(partitioner,split())`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L255) **call_expression** `split()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L259) **assignment_expression** `b.is_right_child = true`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L263) **call_expression** `recycle_as_child_of(c)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L264) **call_expression** `c.set_ref_count(2)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L265) **call_expression** `c.spawn(b)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L266) **assignment_expression** `sum = &result->left_sum`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L267) **assignment_expression** `return_slot = &result->left`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L268) **assignment_expression** `is_right_child = false`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L269) **assignment_expression** `next_task = this`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L270) **assignment_expression** `parent_sum = result`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L271) **call_expression** `__TBB_ASSERT( !*return_slot, NULL )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L271) **unary_expression** `!*return_slot`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L273) **return_statement** `return next_task;`

### parallel_scan — [L293–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L293-L319)

`void parallel_scan( const Range& range, Body& body, const Partitioner& partitioner )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L294) **call_expression** `range.empty()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L294) **if_statement** `if( !range.empty() )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L294) **unary_expression** `!range.empty()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L296) **init_declarator** `* root = NULL`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L298) **call_expression** `task::allocate_root()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L298) **init_declarator** `* temp_body = new(task::allocate_root()) final_sum_type( body )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L298) **new_expression** `new(task::allocate_root()) final_sum_type( body )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L299) **call_expression** `task::allocate_root()`
- [L299–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L299-L306) **init_declarator** `& pass1 = *new(task::allocate_root()) start_pass1_type( /*return_slot=*/root, range, *temp_body, partitioner, /*sum=*/NULL, /*is_final=*/true, /*parent_sum=*/NULL)`
- [L299–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L299-L306) **new_expression** `new(task::allocate_root()) start_pass1_type( /*return_slot=*/root, range, *temp_body, partitioner, /*sum=*/NULL, /*is_final=*/true, /*parent_sum=*/NULL)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L307) **call_expression** `task::spawn_root_and_wait( pass1 )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L308) **if_statement** `if( root )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L309) **assignment_expression** `root->body = temp_body`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L310) **assignment_expression** `root->incoming = NULL`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L311) **assignment_expression** `root->stuff_last = &body`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L312) **call_expression** `task::spawn_root_and_wait( *root )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L314) **call_expression** `body.assign(temp_body->body)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L315) **call_expression** `temp_body->finish_construction( range, NULL )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L316) **call_expression** `temp_body->destroy(*temp_body)`

### parallel_scan — [L333–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L333-L335)

`inline void parallel_scan( const Range& range, Body& body )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L334) **call_expression** `parallel_scan( range, body, simple_partitioner() )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L334) **call_expression** `simple_partitioner()`

## Call-name cross-reference candidates
- [`Partitioner`](../../../../../symbols/1a.md#sym-1ab642090a7bae89be5f41d235f0095e7989a2c2): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L255)
- [`Range`](../../../../../symbols/a1.md#sym-a16c5bbe4bf996740f257aa1e81bd57e4c52c8dd): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L130), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L253)
- [`__TBB_ASSERT`](../../../../../symbols/3d.md#sym-3d3b0f9b5228c41bb95c45d54533dded6af19ec1): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L166), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L182), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L217), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L242), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L271)
- [`allocate_additional_child_of`](../../../../../symbols/63.md#sym-63de3466aa8807a3561c4cfa612759a299ba4701): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L246)
- [`allocate_child`](../../../../../symbols/cc.md#sym-cc0cbae8a711a9dea73c70885c35516467301aa0): [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L251)
- [`allocate_continuation`](../../../../../symbols/6f.md#sym-6f4e6091e420f3edf6c9a8a225f053d3d46016d4): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L249)
- [`allocate_root`](../../../../../symbols/a2.md#sym-a26b8ad2fb2f1d3200c1210478a9a494910f5f59): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L231), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L248), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L298), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L299)
- [`assign`](../../../../../symbols/90.md#sym-9009b730f26e909d049a4a0c3612e3c61160f37f): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L81), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L314)
- [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L71), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L74), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L79)
- [`body`](../../../../../symbols/02.md#sym-02083f4579e08a612425c0c1a17ee47add783b94): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L79), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L237), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L239)
- [`create_child`](../../../../../symbols/a6.md#sym-a673b3d4cbc93477adcba1d75d3d760548fc8136): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L130), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L131)
- [`destroy`](../../../../../symbols/68.md#sym-6870010883a79e8b2a508909dc21a05cc8ff73b8): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L170), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L172), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L316)
- [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L294)
- [`final_scan_tag`](../../../../../symbols/18.md#sym-18900d31fcfa3f34bbd129df0dff82e415427c60): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L79), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L237)
- [`finish_construction`](../../../../../symbols/cb.md#sym-cbe08661a083d6ee8c912612bdbb8934da902517): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L115), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L315)
- [`is_stolen_task`](../../../../../symbols/b6.md#sym-b69e5d72c7e3bcbed5ce6dd5cedd9e3ccf1cc0c9): [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L228)
- [`parallel_scan`](../../../../../symbols/62.md#sym-624747b0a8b6d6aa92ad9e7d37b26ba2bc473029): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L334)
- [`parent`](../../../../../symbols/d8.md#sym-d8fd39d0bbdd2dcf322d8b11390a4c5825b11495): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L224)
- [`poison_pointer`](../../../../../symbols/3a.md#sym-3a4c78566cc61691211eab08f8bc5c0bfb5b90e6): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L68), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L109), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L110)
- [`pre_scan_tag`](../../../../../symbols/08.md#sym-0852bae629160fdac46a21381af92762f29fc9fb): [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L239)
- [`recycle_as_child_of`](../../../../../symbols/bd.md#sym-bd568dbc411333ff1160a3e484737ccdb708ed49): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L114), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L263)
- [`recycle_as_continuation`](../../../../../symbols/90.md#sym-9022dd2471234297109107c0b9ab9df6bb19fb6f): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L128)
- [`ref_count`](../../../../../symbols/05.md#sym-05dd30200fd690e5e9fd83472ccab45596e23e4d): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L161)
- [`reverse_join`](../../../../../symbols/bf.md#sym-bfe40cbfcebaa515cefdff51a4c7496f5355b417): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L127), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L165)
- [`set_ref_count`](../../../../../symbols/3f.md#sym-3f582347de93d957a581ee697931d08095282b09): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L132), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L264)
- [`should_execute_range`](../../../../../symbols/47.md#sym-47a7e53855dde3122e1195e4ae5fbca8e484bb66): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L235)
- [`simple_partitioner`](../../../../../symbols/d0.md#sym-d0ce4e9860301073dc14235d561c3286446f7d77): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L334)
- [`spawn`](../../../../../symbols/62.md#sym-6227120ab7544133388a6529a55e3c3aa773b62a): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L134), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L265)
- [`spawn_root_and_wait`](../../../../../symbols/3f.md#sym-3f230c9c72e9b7799ad95f72440a49a30a4a3ed5): [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L307), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L312)
- [`split`](../../../../../symbols/94.md#sym-94d5cab6f5fe3422a447ab15436e7a672bc0c09a): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L66), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L130), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L253), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L255)
- [`static_cast`](../../../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L224)
- [`~Range`](../../../../../symbols/2b.md#sym-2bcd194ccdaf8280c637557a8c7bfbc84b911913): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L71)

## Lexical fallback (review macro or parser coverage)
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L63) `Body* stuff_last;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L73) `void finish_construction( const Range& range_, Body* stuff_last_ ) {`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L78) `task* execute() {`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L92) `final_sum_type *incoming;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L93) `final_sum_type *body;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L94) `Body *stuff_last;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L96) `final_sum_type *left_sum;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L97) `sum_node *left;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L98) `sum_node *right;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L112) `task* create_child( const Range& range, final_sum_type& f, sum_node* n, final_sum_type* incoming, Body* stuff_last ) {`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L117) `} else {`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L124) `task* execute() {`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L137) `} else {`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L154) `final_sum_type** const sum;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L155) `sum_node_type*& return_slot;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L157) `final_sum_type* right_zombie;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L160) `task* execute() {`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L169) `} else {`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L176) `finish_scan( sum_node_type*& return_slot_, final_sum_type** sum_, sum_node_type& result_ ) :`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L192) `final_sum_type* body;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L194) `final_sum_type** sum;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L195) `sum_node_type** return_slot;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L197) `sum_node_type* parent_sum;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L202) `task* execute();`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L205) `sum_node_type*& return_slot_, const Range& range_, final_sum_type& body_, const Partitioner& partitioner_,`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L206) `final_sum_type**sum_, bool is_final_, sum_node_type* parent_sum_`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L222) `task* start_scan<Range,Body,Partitioner>::execute() {`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L243) `} else {`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L244) `sum_node_type* result;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L247) `else`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_scan.h#L313) `} else {`
