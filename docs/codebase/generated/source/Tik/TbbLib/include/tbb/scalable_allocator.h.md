# RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h

Source: [RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h)

- Encoding: `utf-8-sig`; lines: 140
- Parsed function definitions: 13; syntax errors: 2
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L31) `stddef.h` — external/unresolved
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L59) `new` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L30-L31) **preproc_def** `#define __TBB_scalable_allocator_H`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L40) **declaration** `void * scalable_malloc (size_t size);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L44) **declaration** `void scalable_free (void* ptr);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L48) **declaration** `void * scalable_realloc (void* ptr, size_t size);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L52) **declaration** `void * scalable_calloc (size_t nobj, size_t size);`
- [L69–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L69-L115) **class_specifier** `scalable_allocator`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L71) **type_definition** `typedef T* pointer;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L72) **type_definition** `typedef const T* const_pointer;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L73) **type_definition** `typedef T& reference;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L74) **type_definition** `typedef const T& const_reference;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L75) **type_definition** `typedef T value_type;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L76) **type_definition** `typedef size_t size_type;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L77) **type_definition** `typedef ptrdiff_t difference_type;`
- [L78–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L78-L80) **struct_specifier** `rebind`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L79) **type_definition** `typedef scalable_allocator<U> other;`
- [L120–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L120-L128) **class_specifier** `scalable_allocator<void>`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L122) **type_definition** `typedef void* pointer;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L123) **type_definition** `typedef const void* const_pointer;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L124) **type_definition** `typedef void value_type;`
- [L125–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L125-L127) **struct_specifier** `rebind`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L126) **type_definition** `typedef scalable_allocator<U> other;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L29) `#ifndef __TBB_scalable_allocator_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L30) `#define __TBB_scalable_allocator_H`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L34) `#ifdef __cplusplus`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L36) `#endif`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L54) `#ifdef __cplusplus`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L56) `#endif`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L58) `#ifdef __cplusplus`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L82) `#if _WIN64`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L89) `#endif`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L138) `#endif`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L140) `#endif`

## Function list
- [L86–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L86-L88) `void* _Charalloc( size_type size )` → [`_Charalloc`](../../../../../symbols/eb.md#sym-ebcd24f4b2afd83e0b611b13b3c490a511a50f38)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L91) `scalable_allocator() throw()` → [`scalable_allocator`](../../../../../symbols/f0.md#sym-f07eea79a3f48932e40ecae892db07acfa6ceff0)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L92) `scalable_allocator( const scalable_allocator& ) throw()` → [`scalable_allocator`](../../../../../symbols/f0.md#sym-f07eea79a3f48932e40ecae892db07acfa6ceff0)
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L93) `scalable_allocator(const scalable_allocator<U>&) throw()` → [`scalable_allocator`](../../../../../symbols/f0.md#sym-f07eea79a3f48932e40ecae892db07acfa6ceff0)
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L95) `pointer address(reference x) const` → [`address`](../../../../../symbols/c6.md#sym-c662180230cad14787d4ab7e77aa08681ce783fa)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L96) `const_pointer address(const_reference x) const` → [`address`](../../../../../symbols/c6.md#sym-c662180230cad14787d4ab7e77aa08681ce783fa)
- [L99–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L99-L101) `pointer allocate( size_type n, void* hint=0 )` → [`allocate`](../../../../../symbols/7a.md#sym-7a81a830c9c574c6b04f98079cd737902e095291)
- [L104–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L104-L106) `void deallocate( pointer p, size_type )` → [`deallocate`](../../../../../symbols/92.md#sym-92d6d2ba853c8b8950fa67f24450704e95fe6349)
- [L109–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L109-L112) `size_type max_size() const throw()` → [`max_size`](../../../../../symbols/05.md#sym-05e0d4e478aa9a8bf280df8eb594fe5e7c0fc211)
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L113) `void construct( pointer p, const T& val )` → [`construct`](../../../../../symbols/b0.md#sym-b012113a2ee8300b6d1ed3f9b62d06efc19024ba)
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L114) `void destroy( pointer p )` → [`destroy`](../../../../../symbols/68.md#sym-6870010883a79e8b2a508909dc21a05cc8ff73b8)
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L131) `inline bool operator==( const scalable_allocator<T>&, const scalable_allocator<U>& )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L134) `inline bool operator!=( const scalable_allocator<T>&, const scalable_allocator<U>& )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### _Charalloc — [L86–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L86-L88)

`void* _Charalloc( size_type size )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L87) **call_expression** `scalable_malloc( size )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L87) **return_statement** `return scalable_malloc( size );`

### scalable_allocator — [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L91)

`scalable_allocator() throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### scalable_allocator — [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L92)

`scalable_allocator( const scalable_allocator& ) throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### scalable_allocator — [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L93)

`scalable_allocator(const scalable_allocator<U>&) throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### address — [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L95)

`pointer address(reference x) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L95) **return_statement** `return &x;`

### address — [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L96)

`const_pointer address(const_reference x) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L96) **return_statement** `return &x;`

### allocate — [L99–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L99-L101)

`pointer allocate( size_type n, void* hint=0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L100) **binary_expression** `n * sizeof(value_type)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L100) **call_expression** `scalable_malloc( n * sizeof(value_type) )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L100) **call_expression** `static_cast<pointer>( scalable_malloc( n * sizeof(value_type) ) )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L100) **return_statement** `return static_cast<pointer>( scalable_malloc( n * sizeof(value_type) ) );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L100) **sizeof_expression** `sizeof(value_type)`

### deallocate — [L104–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L104-L106)

`void deallocate( pointer p, size_type )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L105) **call_expression** `scalable_free( p )`

### max_size — [L109–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L109-L112)

`size_type max_size() const throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L110) **binary_expression** `static_cast<size_type>(-1) / sizeof (T)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L110) **call_expression** `static_cast<size_type>(-1)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L110) **init_declarator** `absolutemax = static_cast<size_type>(-1) / sizeof (T)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L110) **sizeof_expression** `sizeof (T)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L111) **binary_expression** `absolutemax > 0`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L111) **conditional_expression** `absolutemax > 0 ? absolutemax : 1`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L111) **return_statement** `return (absolutemax > 0 ? absolutemax : 1);`

### construct — [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L113)

`void construct( pointer p, const T& val )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L113) **call_expression** `static_cast<void*>(p)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L113) **new_expression** `new(static_cast<void*>(p)) T(val)`

### destroy — [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L114)

`void destroy( pointer p )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L114) **call_expression** `(static_cast<T*>(p))->~T()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L114) **call_expression** `static_cast<T*>(p)`

### operator== — [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L131)

`inline bool operator==( const scalable_allocator<T>&, const scalable_allocator<U>& )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L131) **return_statement** `return true;`

### operator!= — [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L134)

`inline bool operator!=( const scalable_allocator<T>&, const scalable_allocator<U>& )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L134) **return_statement** `return false;`

## Call-name cross-reference candidates
- [`scalable_free`](../../../../../symbols/a8.md#sym-a8b418225d9184d2ca83052d1520e7e11943608a): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L105)
- [`scalable_malloc`](../../../../../symbols/d2.md#sym-d2d02c685b4b650e2aa36ac7fc329e4a5de1c6ca): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L87), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L100)
- [`static_cast`](../../../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L100), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L110), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L114)
- [`~T`](../../../../../symbols/33.md#sym-33b7eb8eb98204e781f4f8f71964ebf04a15bd57): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L114)

## Lexical fallback (review macro or parser coverage)
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L40) `void * scalable_malloc (size_t size);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L44) `void scalable_free (void* ptr);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L48) `void * scalable_realloc (void* ptr, size_t size);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L52) `void * scalable_calloc (size_t nobj, size_t size);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L71) `typedef T* pointer;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L72) `typedef const T* const_pointer;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L86) `void* _Charalloc( size_type size ) {`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L91) `scalable_allocator() throw() {}`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L92) `scalable_allocator( const scalable_allocator& ) throw() {}`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L93) `template<typename U> scalable_allocator(const scalable_allocator<U>&) throw() {}`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L99) `pointer allocate( size_type n, void* hint=0 ) {`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L109) `size_type max_size() const throw() {`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L122) `typedef void* pointer;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L123) `typedef const void* const_pointer;`

## Parser issue locations
- [L29–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L29-L141) ERROR
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/scalable_allocator.h#L55) ERROR
