# RanSource/Tik/TbbLib/include/tbb/blocked_range.h

Source: [RanSource/Tik/TbbLib/include/tbb/blocked_range.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h)

- Encoding: `utf-8-sig`; lines: 121
- Parsed function definitions: 10; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L31) `tbb_stddef.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L30-L31) **preproc_def** `#define __TBB_blocked_range_H`
- [L39–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L39-L116) **class_specifier** `blocked_range`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L44) **type_definition** `typedef Value const_iterator;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L47) **type_definition** `typedef size_t size_type;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L98) **field_declaration** `Value my_end;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L99) **field_declaration** `Value my_begin;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L100) **field_declaration** `size_type my_grainsize;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L29) `#ifndef __TBB_blocked_range_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L30) `#define __TBB_blocked_range_H`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L121) `#endif`

## Function list
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L51) `blocked_range() : my_begin(), my_end()` → [`blocked_range`](../../../../../symbols/f9.md#sym-f9fa7a453d7f7edcb132a7f72a04a26dffea35bf)
- [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L54-L58) `blocked_range( Value begin_, Value end_, size_type grainsize_=1 ) : my_end(end_), my_begin(begin_), my_grainsize(grainsize_)` → [`blocked_range`](../../../../../symbols/f9.md#sym-f9fa7a453d7f7edcb132a7f72a04a26dffea35bf)
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L61) `const_iterator begin() const` → [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6)
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L64) `const_iterator end() const` → [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f)
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L68-L71) `size_type size() const` → [`size`](../../../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3)
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L74) `size_type grainsize() const` → [`grainsize`](../../../../../symbols/ee.md#sym-ee2f9193d1d3a346118df8a209030b998d4b4d5d)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L81) `bool empty() const` → [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea)
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L85) `bool is_divisible() const` → [`is_divisible`](../../../../../symbols/43.md#sym-43b63d81c9aa8f96af28aa5ef5d431fe3b7c5d03)
- [L90–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L90-L94) `blocked_range( blocked_range& r, split ) : my_end(r.my_end), my_begin(do_split(r)), my_grainsize(r.my_grainsize)` → [`blocked_range`](../../../../../symbols/f9.md#sym-f9fa7a453d7f7edcb132a7f72a04a26dffea35bf)
- [L104–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L104-L109) `static Value do_split( blocked_range& r )` → [`do_split`](../../../../../symbols/57.md#sym-5708a7a939ddab7febd68f18fcae87d9cc880497)

### blocked_range — [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L51)

`blocked_range() : my_begin(), my_end()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### blocked_range — [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L54-L58)

`blocked_range( Value begin_, Value end_, size_type grainsize_=1 ) : my_end(end_), my_begin(begin_), my_grainsize(grainsize_)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L57) **binary_expression** `my_grainsize>0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L57) **call_expression** `__TBB_ASSERT( my_grainsize>0, "<string>" )`

### begin — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L61)

`const_iterator begin() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L61) **return_statement** `return my_begin;`

### end — [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L64)

`const_iterator end() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L64) **return_statement** `return my_end;`

### size — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L68-L71)

`size_type size() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69) **binary_expression** `end()<begin()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69) **call_expression** `__TBB_ASSERT( !(end()<begin()), "<string>" )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69) **call_expression** `begin()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69) **call_expression** `end()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69) **unary_expression** `!(end()<begin())`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L70) **binary_expression** `my_end-my_begin`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L70) **call_expression** `size_type(my_end-my_begin)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L70) **return_statement** `return size_type(my_end-my_begin);`

### grainsize — [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L74)

`size_type grainsize() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L74) **return_statement** `return my_grainsize;`

### empty — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L81)

`bool empty() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L81) **binary_expression** `my_begin<my_end`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L81) **return_statement** `return !(my_begin<my_end);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L81) **unary_expression** `!(my_begin<my_end)`

### is_divisible — [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L85)

`bool is_divisible() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L85) **binary_expression** `my_grainsize<size()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L85) **call_expression** `size()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L85) **return_statement** `return my_grainsize<size();`

### blocked_range — [L90–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L90-L94)

`blocked_range( blocked_range& r, split ) : my_end(r.my_end), my_begin(do_split(r)), my_grainsize(r.my_grainsize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L92) **call_expression** `do_split(r)`

### do_split — [L104–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L104-L109)

`static Value do_split( blocked_range& r )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L105) **call_expression** `__TBB_ASSERT( r.is_divisible(), "<string>" )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L105) **call_expression** `r.is_divisible()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L106) **binary_expression** `(r.my_end-r.my_begin)/2u`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L106) **binary_expression** `r.my_begin + (r.my_end-r.my_begin)/2u`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L106) **binary_expression** `r.my_end-r.my_begin`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L106) **init_declarator** `middle = r.my_begin + (r.my_end-r.my_begin)/2u`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L107) **assignment_expression** `r.my_end = middle`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L108) **return_statement** `return middle;`

## Call-name cross-reference candidates
- [`__TBB_ASSERT`](../../../../../symbols/3d.md#sym-3d3b0f9b5228c41bb95c45d54533dded6af19ec1): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L57), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L105)
- [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69)
- [`do_split`](../../../../../symbols/57.md#sym-5708a7a939ddab7febd68f18fcae87d9cc880497): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L92)
- [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L69)
- [`is_divisible`](../../../../../symbols/43.md#sym-43b63d81c9aa8f96af28aa5ef5d431fe3b7c5d03): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L105)
- [`size`](../../../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L85)
- [`size_type`](../../../../../symbols/62.md#sym-6271a02cfbb8c1bccf31f0da6289f33fc296e102): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h#L70)
