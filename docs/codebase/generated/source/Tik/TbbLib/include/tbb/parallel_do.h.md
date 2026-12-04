# RanSource/Tik/TbbLib/include/tbb/parallel_do.h

Source: [RanSource/Tik/TbbLib/include/tbb/parallel_do.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h)

- Encoding: `utf-8-sig`; lines: 267
- Parsed function definitions: 14; syntax errors: 4
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L31) `task.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/task.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/task.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L33) `new` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L30-L31) **preproc_def** `#define __TBB_parallel_do_H`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L38) **declaration** `void parallel_do( Stream& stream, const Body& body );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L42) **class_specifier** `parallel_do_feeder_impl`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L43) **class_specifier** `do_group_task`
- [L52–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L52-L62) **class_specifier** `parallel_do_feeder`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L56) **field_declaration** `virtual void internal_add( const Item& item ) = 0;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L71) **struct_specifier** `parallel_do_caller`
- [L73–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L73-L79) **struct_specifier** `parallel_do_caller<T, false>`
- [L80–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L80-L86) **struct_specifier** `parallel_do_caller<T, true>`
- [L89–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L89-L99) **struct_specifier** `parallel_do_operator_selector`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L92) **declaration** `static void* discr ( U );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L93) **field_declaration** `static bool discr ( F2 );`
- [L105–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L105-L130) **class_specifier** `do_iteration_task`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L107) **type_definition** `typedef typename Body::argument_type item_type;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L108) **type_definition** `typedef parallel_do_feeder_impl<Body> feeder_type;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L109) **type_definition** `typedef parallel_do_feeder<item_type> users_feeder_type;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L111) **field_declaration** `item_type my_value;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L112) **field_declaration** `parallel_do_feeder_impl<Body>& my_feeder;`
- [L136–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L136-L152) **class_specifier** `parallel_do_feeder_impl`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L138) **type_definition** `typedef typename Body::argument_type item_type;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L150) **field_declaration** `const Body* my_body;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L151) **field_declaration** `empty_task* my_barrier;`
- [L159–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L159-L191) **class_specifier** `do_group_task`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L161) **field_declaration** `static const size_t max_arg_size = 4;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L163) **field_declaration** `parallel_do_feeder_impl<Body>& my_feeder;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L164) **field_declaration** `size_t size;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L165) **field_declaration** `typename Body::argument_type my_arg[max_arg_size];`
- [L198–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L198-L233) **class_specifier** `do_task`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L208) **field_declaration** `Stream& my_stream;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L209) **field_declaration** `parallel_do_feeder_impl<Body>& my_feeder;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L29) `#ifndef __TBB_parallel_do_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L30) `#define __TBB_parallel_do_H`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L267) `#endif`

## Function list
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L54) `parallel_do_feeder()` → [`parallel_do_feeder`](../../../../../symbols/c7.md#sym-c7cd64df0d13ca3c4634ea949aee1db949f91c2e)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L55) `virtual ~parallel_do_feeder ()` → [`~parallel_do_feeder`](../../../../../symbols/50.md#sym-50651a53e12c0c942b9d32549b1d41a7a40aa23a)
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L61) `void add( const Item& item )` → [`add`](../../../../../symbols/58.md#sym-58d1bbce297de3c304a9fefc3b483181872a5c6b)
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L76-L78) `static void call( const T& obj, A1& arg1, A2& )` → [`call`](../../../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d)
- [L83–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L83-L85) `static void call( const T& obj, A1& arg1, A2& arg2 )` → [`call`](../../../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d)
- [L96–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L96-L98) `static void call( const T& obj, A1& arg1, A2& arg2 )` → [`call`](../../../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d)
- [L114–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L114-L117) `do_iteration_task( const item_type& value, feeder_type& feeder ) : my_value(value), my_feeder(feeder)` → [`do_iteration_task`](../../../../../symbols/04.md#sym-04513703587f354555728f0bd746aefba89a6fda)
- [L120–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L120-L127) `task* execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L141–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L141-L148) `void internal_add( const item_type& item )` → [`internal_add`](../../../../../symbols/9f.md#sym-9f39449df6c8a2f947f62a92a057f559d6685d49)
- [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L167-L170) `do_group_task( parallel_do_feeder_impl<Body>& feeder ) : my_feeder(feeder), size(0)` → [`do_group_task`](../../../../../symbols/b7.md#sym-b755d7bb6e94bd9ace92942b101925f08114d16d)
- [L172–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L172-L188) `task* execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L201–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L201-L205) `do_task( Stream& stream, parallel_do_feeder_impl<Body>& feeder ) : my_stream(stream), my_feeder(feeder)` → [`do_task`](../../../../../symbols/17.md#sym-17d42b6b6e6e1dba2f8989356080a5b50f4c1b41)
- [L211–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L211-L232) `task* execute()` → [`execute`](../../../../../symbols/39.md#sym-39ae89e0a135945a5e08d9340cd2eac771f228f6)
- [L247–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L247-L262) `void parallel_do( Stream& stream, const Body& body )` → [`parallel_do`](../../../../../symbols/b6.md#sym-b63145467dfefb779119d8baa006d06b0d0acf41)

### parallel_do_feeder — [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L54)

`parallel_do_feeder()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~parallel_do_feeder — [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L55)

`virtual ~parallel_do_feeder ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### add — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L61)

`void add( const Item& item )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L61) **call_expression** `internal_add(item)`

### call — [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L76-L78)

`static void call( const T& obj, A1& arg1, A2& )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L77) **call_expression** `obj(arg1)`

### call — [L83–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L83-L85)

`static void call( const T& obj, A1& arg1, A2& arg2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L84) **call_expression** `obj(arg1, arg2)`

### call — [L96–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L96-L98)

`static void call( const T& obj, A1& arg1, A2& arg2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L97) **binary_expression** `sizeof( discr(&T::operator()) ) == sizeof(bool)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L97) **call_expression** `discr(&T::operator())`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L97) **call_expression** `parallel_do_caller<T, sizeof( discr(&T::operator()) ) == sizeof(bool) >::call(obj, arg1, arg2)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L97) **sizeof_expression** `sizeof( discr(&T::operator()) )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L97) **sizeof_expression** `sizeof(bool)`

### do_iteration_task — [L114–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L114-L117)

`do_iteration_task( const item_type& value, feeder_type& feeder ) : my_value(value), my_feeder(feeder)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### execute — [L120–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L120-L127)

`task* execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L125) **call_expression** `parallel_do_operator_selector<Body, pfn_one_arg_t, pfn_two_args_t>::call(*my_feeder.my_body, my_value, my_feeder)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L126) **return_statement** `return NULL;`

### internal_add — [L141–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L141-L148)

`void internal_add( const item_type& item )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L145) **call_expression** `task::self()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L145) **call_expression** `task::self().allocate_additional_child_of(*my_barrier)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L145) **init_declarator** `& t = *new (task::self().allocate_additional_child_of(*my_barrier)) iteration_type(item, *this)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L145) **new_expression** `new (task::self().allocate_additional_child_of(*my_barrier)) iteration_type(item, *this)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L147) **call_expression** `task::self()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L147) **call_expression** `task::self().spawn( t )`

### do_group_task — [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L167-L170)

`do_group_task( parallel_do_feeder_impl<Body>& feeder ) : my_feeder(feeder), size(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### execute — [L172–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L172-L188)

`task* execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L175) **binary_expression** `size>0`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L175) **call_expression** `__TBB_ASSERT( size>0, NULL )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L178) **init_declarator** `k=0`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L179) **for_statement** `for(;;)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L180) **assignment_expression** `t = new( allocate_child() ) iteration_type(my_arg[k], my_feeder)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L180) **call_expression** `allocate_child()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L180) **new_expression** `new( allocate_child() ) iteration_type(my_arg[k], my_feeder)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L181) **binary_expression** `++k==size`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L181) **break_statement** `break;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L181) **if_statement** `if( ++k==size )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L181) **update_expression** `++k`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L182) **call_expression** `list.push_back(*t)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L184) **binary_expression** `k+1`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L184) **call_expression** `int(k+1)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L184) **call_expression** `set_ref_count(int(k+1))`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L185) **call_expression** `spawn(list)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L186) **call_expression** `spawn_and_wait_for_all(*t)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L187) **return_statement** `return NULL;`

### do_task — [L201–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L201-L205)

`do_task( Stream& stream, parallel_do_feeder_impl<Body>& feeder ) : my_stream(stream), my_feeder(feeder)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### execute — [L211–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L211-L232)

`task* execute()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L215) **call_expression** `allocate_additional_child_of(*my_feeder.my_barrier)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L215) **init_declarator** `& t = *new( allocate_additional_child_of(*my_feeder.my_barrier) ) block_type(my_feeder)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L215) **new_expression** `new( allocate_additional_child_of(*my_feeder.my_barrier) ) block_type(my_feeder)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L217) **init_declarator** `k=0`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L218) **call_expression** `my_stream.pop_if_present(t.my_arg[k])`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L218) **while_statement** `while( my_stream.pop_if_present(t.my_arg[k]) )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L219) **binary_expression** `++k==block_type::max_arg_size`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L219) **if_statement** `if( ++k==block_type::max_arg_size )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L219) **update_expression** `++k`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L221) **call_expression** `recycle_to_reexecute()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L222) **break_statement** `break;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L225) **binary_expression** `k==0`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L225) **if_statement** `if( k==0 )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L226) **call_expression** `destroy(t)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L227) **return_statement** `return NULL;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L229) **assignment_expression** `t.size = k`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L230) **return_statement** `return &t;`

### parallel_do — [L247–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L247-L262)

`void parallel_do( Stream& stream, const Body& body )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L252) **assignment_expression** `feeder.my_body = &body`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L253) **assignment_expression** `feeder.my_barrier = new( task::allocate_root() ) empty_task()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L253) **call_expression** `task::allocate_root()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L253) **new_expression** `new( task::allocate_root() ) empty_task()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L254) **call_expression** `__TBB_ASSERT(feeder.my_barrier, "<string>")`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L256) **call_expression** `feeder.my_barrier->allocate_child()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L256) **init_declarator** `& t = *new( feeder.my_barrier->allocate_child() ) do_task<Stream,Body>( stream, feeder )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L256) **new_expression** `new( feeder.my_barrier->allocate_child() ) do_task<Stream,Body>( stream, feeder )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L258) **call_expression** `feeder.my_barrier->set_ref_count(2)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L259) **call_expression** `feeder.my_barrier->spawn_and_wait_for_all(t)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L261) **call_expression** `feeder.my_barrier->destroy(*feeder.my_barrier)`

## Call-name cross-reference candidates
- [`__TBB_ASSERT`](../../../../../symbols/3d.md#sym-3d3b0f9b5228c41bb95c45d54533dded6af19ec1): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L175), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L254)
- [`allocate_additional_child_of`](../../../../../symbols/63.md#sym-63de3466aa8807a3561c4cfa612759a299ba4701): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L145), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L215)
- [`allocate_child`](../../../../../symbols/cc.md#sym-cc0cbae8a711a9dea73c70885c35516467301aa0): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L180), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L256)
- [`allocate_root`](../../../../../symbols/a2.md#sym-a26b8ad2fb2f1d3200c1210478a9a494910f5f59): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L253)
- [`call`](../../../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L97), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L125)
- [`destroy`](../../../../../symbols/68.md#sym-6870010883a79e8b2a508909dc21a05cc8ff73b8): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L226), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L261)
- [`discr`](../../../../../symbols/c0.md#sym-c0eea15b56895f04b27ce8a53b32908aa3acfd19): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L97)
- [`int`](../../../../../symbols/46.md#sym-46f8ab7c0cff9df7cd124852e26022a6bf89e315): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L184)
- [`internal_add`](../../../../../symbols/9f.md#sym-9f39449df6c8a2f947f62a92a057f559d6685d49): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L61)
- [`obj`](../../../../../symbols/9b.md#sym-9b5c0b859faba061dd60fd8070fce74fcee29d0b): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L77), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L84)
- [`pop_if_present`](../../../../../symbols/1e.md#sym-1e72ef2259908f0d2d132049405bf9e8e96246f9): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L218)
- [`push_back`](../../../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L182)
- [`recycle_to_reexecute`](../../../../../symbols/92.md#sym-9222778125cdc2b3eb506cf5bfc7b6e2e919bed2): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L221)
- [`self`](../../../../../symbols/40.md#sym-40380bc1d358a6f8665b37bbdc8c7ccc6c38a861): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L145), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L147)
- [`set_ref_count`](../../../../../symbols/3f.md#sym-3f582347de93d957a581ee697931d08095282b09): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L184), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L258)
- [`spawn`](../../../../../symbols/62.md#sym-6227120ab7544133388a6529a55e3c3aa773b62a): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L147), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L185)
- [`spawn_and_wait_for_all`](../../../../../symbols/30.md#sym-3040d8d7014731443e10c3f84cfed4e7c6d7a290): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L186), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L259)

## Lexical fallback (review macro or parser coverage)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L56) `virtual void internal_add( const Item& item ) = 0;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L92) `static void* discr ( U );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L120) `task* execute()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L122) `typedef void (Body::*pfn_one_arg_t)(item_type) const;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L123) `typedef void (Body::*pfn_two_args_t)(item_type, users_feeder_type&) const;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L150) `const Body* my_body;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L151) `empty_task* my_barrier;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L161) `static const size_t max_arg_size = 4;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L172) `task* execute()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L177) `task* t;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L211) `task* execute()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L228) `} else {`

## Parser issue locations
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L122) ERROR
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L122) ERROR
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L123) ERROR
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/parallel_do.h#L123) ERROR
