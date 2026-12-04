# RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h

Source: [RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h)

- Encoding: `utf-8-sig`; lines: 137
- Parsed function definitions: 13; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L31) `new` — external/unresolved
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L33) `tbb_stddef.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L30-L31) **preproc_def** `#define __TBB_cache_aligned_allocator_H`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L43) **declaration** `const size_t NFS_MaxLineSize = 128;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L47) **declaration** `size_t NFS_GetLineSize();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L51) **declaration** `void* NFS_Allocate( size_t n_element, size_t element_size, void* hint );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L56) **declaration** `void NFS_Free( void* );`
- [L65–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L65-L114) **class_specifier** `cache_aligned_allocator`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L67) **type_definition** `typedef T* pointer;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L68) **type_definition** `typedef const T* const_pointer;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L69) **type_definition** `typedef T& reference;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L70) **type_definition** `typedef const T& const_reference;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L71) **type_definition** `typedef T value_type;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L72) **type_definition** `typedef size_t size_type;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L73) **type_definition** `typedef ptrdiff_t difference_type;`
- [L74–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L74-L76) **struct_specifier** `rebind`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L75) **type_definition** `typedef cache_aligned_allocator<U> other;`
- [L119–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L119-L127) **class_specifier** `cache_aligned_allocator<void>`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L121) **type_definition** `typedef void* pointer;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L122) **type_definition** `typedef const void* const_pointer;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L123) **type_definition** `typedef void value_type;`
- [L124–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L124-L126) **struct_specifier** `rebind`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L125) **type_definition** `typedef cache_aligned_allocator<U> other;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L29) `#ifndef __TBB_cache_aligned_allocator_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L30) `#define __TBB_cache_aligned_allocator_H`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L78) `#if _WIN64`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L85) `#endif`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L137) `#endif`

## Function list
- [L82–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L82-L84) `char* _Charalloc( size_type size )` → [`_Charalloc`](../../../../../symbols/eb.md#sym-ebcd24f4b2afd83e0b611b13b3c490a511a50f38)
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L87) `cache_aligned_allocator() throw()` → [`cache_aligned_allocator`](../../../../../symbols/90.md#sym-907189569bd237a5301e9d702de9beb9797b57d5)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L88) `cache_aligned_allocator( const cache_aligned_allocator& ) throw()` → [`cache_aligned_allocator`](../../../../../symbols/90.md#sym-907189569bd237a5301e9d702de9beb9797b57d5)
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L89) `cache_aligned_allocator(const cache_aligned_allocator<U>&) throw()` → [`cache_aligned_allocator`](../../../../../symbols/90.md#sym-907189569bd237a5301e9d702de9beb9797b57d5)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L91) `pointer address(reference x) const` → [`address`](../../../../../symbols/c6.md#sym-c662180230cad14787d4ab7e77aa08681ce783fa)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L92) `const_pointer address(const_reference x) const` → [`address`](../../../../../symbols/c6.md#sym-c662180230cad14787d4ab7e77aa08681ce783fa)
- [L95–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L95-L97) `pointer allocate( size_type n, void* hint=0 )` → [`allocate`](../../../../../symbols/7a.md#sym-7a81a830c9c574c6b04f98079cd737902e095291)
- [L100–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L100-L102) `void deallocate( pointer p, size_type )` → [`deallocate`](../../../../../symbols/92.md#sym-92d6d2ba853c8b8950fa67f24450704e95fe6349)
- [L105–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L105-L107) `size_type max_size() const throw()` → [`max_size`](../../../../../symbols/05.md#sym-05e0d4e478aa9a8bf280df8eb594fe5e7c0fc211)
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L110) `void construct( pointer p, const T& value )` → [`construct`](../../../../../symbols/b0.md#sym-b012113a2ee8300b6d1ed3f9b62d06efc19024ba)
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L113) `void destroy( pointer p )` → [`destroy`](../../../../../symbols/68.md#sym-6870010883a79e8b2a508909dc21a05cc8ff73b8)
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L130) `inline bool operator==( const cache_aligned_allocator<T>&, const cache_aligned_allocator<U>& )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L133) `inline bool operator!=( const cache_aligned_allocator<T>&, const cache_aligned_allocator<U>& )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### _Charalloc — [L82–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L82-L84)

`char* _Charalloc( size_type size )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L83) **call_expression** `internal::NFS_Allocate( size, sizeof(T), 0 )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L83) **cast_expression** `(char*)internal::NFS_Allocate( size, sizeof(T), 0 )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L83) **return_statement** `return (char*)internal::NFS_Allocate( size, sizeof(T), 0 );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L83) **sizeof_expression** `sizeof(T)`

### cache_aligned_allocator — [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L87)

`cache_aligned_allocator() throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### cache_aligned_allocator — [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L88)

`cache_aligned_allocator( const cache_aligned_allocator& ) throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### cache_aligned_allocator — [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L89)

`cache_aligned_allocator(const cache_aligned_allocator<U>&) throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### address — [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L91)

`pointer address(reference x) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L91) **return_statement** `return &x;`

### address — [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L92)

`const_pointer address(const_reference x) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L92) **return_statement** `return &x;`

### allocate — [L95–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L95-L97)

`pointer allocate( size_type n, void* hint=0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L96) **call_expression** `internal::NFS_Allocate( n, sizeof(T), hint )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L96) **call_expression** `pointer(internal::NFS_Allocate( n, sizeof(T), hint ))`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L96) **return_statement** `return pointer(internal::NFS_Allocate( n, sizeof(T), hint ));`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L96) **sizeof_expression** `sizeof(T)`

### deallocate — [L100–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L100-L102)

`void deallocate( pointer p, size_type )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L101) **call_expression** `internal::NFS_Free(p)`

### max_size — [L105–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L105-L107)

`size_type max_size() const throw()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L106) **binary_expression** `(~size_t(0)-internal::NFS_MaxLineSize)/sizeof(T)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L106) **binary_expression** `~size_t(0)-internal::NFS_MaxLineSize`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L106) **call_expression** `size_t(0)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L106) **return_statement** `return (~size_t(0)-internal::NFS_MaxLineSize)/sizeof(T);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L106) **sizeof_expression** `sizeof(T)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L106) **unary_expression** `~size_t(0)`

### construct — [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L110)

`void construct( pointer p, const T& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L110) **call_expression** `static_cast<void*>(p)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L110) **new_expression** `new(static_cast<void*>(p)) T(value)`

### destroy — [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L113)

`void destroy( pointer p )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L113) **call_expression** `p->~T()`

### operator== — [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L130)

`inline bool operator==( const cache_aligned_allocator<T>&, const cache_aligned_allocator<U>& )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L130) **return_statement** `return true;`

### operator!= — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L133)

`inline bool operator!=( const cache_aligned_allocator<T>&, const cache_aligned_allocator<U>& )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L133) **return_statement** `return false;`

## Global, member initializer and inline expression evidence
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L43) **init_declarator** `NFS_MaxLineSize = 128`

## Call-name cross-reference candidates
- [`NFS_Allocate`](../../../../../symbols/3b.md#sym-3bc98ab787a42c9cf3ee2d53a9d46c8b5251f592): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L83), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L96)
- [`NFS_Free`](../../../../../symbols/f6.md#sym-f6589e6187f56698a4a1aaa8f02a6ed929daa7bd): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L101)
- [`pointer`](../../../../../symbols/b3.md#sym-b35bb38df9605e4c5858316b7853a16e42ea6997): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L96)
- [`size_t`](../../../../../symbols/14.md#sym-1470d06edb2dd960d7ab186213477f79df7bb92d): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L106)
- [`static_cast`](../../../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L110)
- [`~T`](../../../../../symbols/33.md#sym-33b7eb8eb98204e781f4f8f71964ebf04a15bd57): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L113)

## Lexical fallback (review macro or parser coverage)
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L51) `void* NFS_Allocate( size_t n_element, size_t element_size, void* hint );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L56) `void NFS_Free( void* );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L67) `typedef T* pointer;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L68) `typedef const T* const_pointer;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L82) `char* _Charalloc( size_type size ) {`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L87) `cache_aligned_allocator() throw() {}`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L88) `cache_aligned_allocator( const cache_aligned_allocator& ) throw() {}`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L89) `template<typename U> cache_aligned_allocator(const cache_aligned_allocator<U>&) throw() {}`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L95) `pointer allocate( size_type n, void* hint=0 ) {`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L105) `size_type max_size() const throw() {`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L121) `typedef void* pointer;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h#L122) `typedef const void* const_pointer;`
