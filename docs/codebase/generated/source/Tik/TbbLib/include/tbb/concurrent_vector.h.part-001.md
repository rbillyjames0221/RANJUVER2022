# RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h — part 1

[Back to file index](concurrent_vector.h.md)

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L31) `tbb_stddef.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L33) `algorithm` — external/unresolved
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L34) `iterator` — external/unresolved
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L35) `memory` — external/unresolved
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L36) `new` — external/unresolved
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L37) `atomic.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/atomic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/atomic.h)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L38) `cache_aligned_allocator.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L39) `blocked_range.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/blocked_range.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/blocked_range.h)
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L40) `tbb_machine.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_machine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_machine.h)


## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L30-L31) **preproc_def** `#define __TBB_concurrent_vector_H`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L47) **class_specifier** `concurrent_vector`
- [L54–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L54-L188) **class_specifier** `concurrent_vector_base`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L58) **type_definition** `typedef size_t segment_index_t;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L59) **type_definition** `typedef size_t size_type;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L64) **enumerator** `default_initial_segments = 1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L66) **enumerator** `pointers_per_short_table = 4`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L67) **enumerator** `pointers_per_long_table = sizeof(segment_index_t) * 8`
- [L71–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L71-L79) **struct_specifier** `segment_t`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L73) **field_declaration** `void* volatile array;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L84) **field_declaration** `void* (*vector_allocator_ptr)(concurrent_vector_base &, size_t);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L87) **field_declaration** `atomic<size_type> my_first_block;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L90) **field_declaration** `atomic<size_type> my_early_size;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L93) **field_declaration** `atomic<segment_t*> my_segment;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L96) **field_declaration** `segment_t my_storage[pointers_per_short_table];`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L111) **declaration** `~concurrent_vector_base();`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L114) **field_declaration** `static const segment_index_t lg_segments_per_section = 5;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L115) **field_declaration** `static const segment_index_t segments_per_section = segment_index_t(1)<<lg_segments_per_section;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L116) **field_declaration** `static const segment_index_t items_per_section = segment_index_t(1)<<segments_per_section;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L165) **type_definition** `typedef void(*internal_array_op1)(void* begin, size_type n );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L168) **type_definition** `typedef void(*internal_array_op2)(void* dst, const void* src, size_type n );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L170) **field_declaration** `void internal_reserve( size_type n, size_type element_size, size_type max_size );`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L171) **field_declaration** `size_type internal_capacity() const;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L172) **field_declaration** `void internal_grow_to_at_least( size_type new_size, size_type element_size, internal_array_op2 init, const void *src );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L173) **field_declaration** `void internal_grow( size_type start, size_type finish, size_type element_size, internal_array_op2 init, const void *src );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L174) **field_declaration** `size_type internal_grow_by( size_type delta, size_type element_size, internal_array_op2 init, const void *src );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L175) **field_declaration** `void* internal_push_back( size_type element_size, size_type& index );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L176) **field_declaration** `segment_index_t internal_clear( internal_array_op1 destroy );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L177) **field_declaration** `segment_t *internal_compact( size_type element_size, void *table, internal_array_op1 destroy, internal_array_op2 copy );`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L178) **field_declaration** `void internal_copy( const concurrent_vector_base& src, size_type element_size, internal_array_op2 copy );`
- [L179–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L179-L180) **field_declaration** `void internal_assign( const concurrent_vector_base& src, size_type element_size, internal_array_op1 destroy, internal_array_op2 assign, internal_array_op2 copy );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L181) **field_declaration** `void internal_throw_exception(size_type) const;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L182) **field_declaration** `void internal_swap(concurrent_vector_base& v);`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L186) **class_specifier** `helper`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L195) **class_specifier** `vector_iterator`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L202) **declaration** `Container* my_vector;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L205) **declaration** `size_t my_index;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L209) **declaration** `mutable Value* my_item;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L212) **declaration** `bool operator==( const vector_iterator<C,T>& i, const vector_iterator<C,U>& j );`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L215) **declaration** `bool operator<( const vector_iterator<C,T>& i, const vector_iterator<C,U>& j );`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L218) **declaration** `ptrdiff_t operator-( const vector_iterator<C,T>& i, const vector_iterator<C,U>& j );`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L325) **type_definition** `typedef ptrdiff_t difference_type;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L326) **type_definition** `typedef Value value_type;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L327) **type_definition** `typedef Value* pointer;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L328) **type_definition** `typedef Value& reference;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L329) **type_definition** `typedef std::random_access_iterator_tag iterator_category;`
- [L372–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L372-L383) **class_specifier** `allocator_base`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L375) **type_definition** `typedef A allocator_type;`
- [L377–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L377-L378) **type_definition** `typedef typename A::template rebind<T>::other allocator_type;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L380) **field_declaration** `allocator_type allocator;`
- [L391–693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L391-L693) **class_specifier** `concurrent_vector`
- [L395–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L395-L404) **class_specifier** `generic_range_type`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L397) **type_definition** `typedef T value_type;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L398) **type_definition** `typedef T& reference;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L399) **type_definition** `typedef const T& const_reference;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L400) **type_definition** `typedef I iterator;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L401) **type_definition** `typedef ptrdiff_t difference_type;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L412) **type_definition** `typedef internal::concurrent_vector_base::size_type size_type;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L413) **type_definition** `typedef typename internal::allocator_base<T, A>::allocator_type allocator_type;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L415) **type_definition** `typedef T value_type;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L416) **type_definition** `typedef ptrdiff_t difference_type;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L417) **type_definition** `typedef T& reference;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L418) **type_definition** `typedef const T& const_reference;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L419) **type_definition** `typedef T *pointer;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L420) **type_definition** `typedef const T *const_pointer;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L422) **type_definition** `typedef internal::vector_iterator<concurrent_vector,T> iterator;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L423) **type_definition** `typedef internal::vector_iterator<concurrent_vector,const T> const_iterator;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L427) **type_definition** `typedef std::reverse_iterator<iterator> reverse_iterator;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L428) **type_definition** `typedef std::reverse_iterator<const_iterator> const_reverse_iterator;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L431) **type_definition** `typedef std::reverse_iterator<iterator,T,T&,T*> reverse_iterator;`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L432) **type_definition** `typedef std::reverse_iterator<const_iterator,T,const T&,const T*> const_reverse_iterator;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L438) **type_definition** `typedef generic_range_type<iterator> range_type;`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L439) **type_definition** `typedef generic_range_type<const_iterator> const_range_type;`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L594) **field_declaration** `void compact();`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L667) **field_declaration** `void internal_free_segments(segment_t *table, segment_index_t k, segment_index_t first_block);`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L670) **field_declaration** `T& internal_subscript( size_type index ) const;`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L673) **field_declaration** `void internal_assign(size_type n, const_reference t);`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L677) **declaration** `void internal_assign(I first, I last);`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L680) **field_declaration** `static void initialize_array( void* begin, const void*, size_type n );`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L683) **field_declaration** `static void initialize_array_by( void* begin, const void* src, size_type n );`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L686) **field_declaration** `static void copy_array( void* dst, const void* src, size_type n );`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L689) **field_declaration** `static void assign_array( void* dst, const void* src, size_type n );`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L692) **field_declaration** `static void destroy_array( void* begin, size_type n );`


## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L29) `#ifndef __TBB_concurrent_vector_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L30) `#define __TBB_concurrent_vector_H`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L74) `#if TBB_DO_ASSERT`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L78) `#endif`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L102) `#if !TBB_VECTOR_NO_SOLID`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L104) `#else`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L106) `#endif`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L113) `#ifdef TBB_VECTOR_SECTIONS`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L117) `#endif`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L120) `#ifdef TBB_VECTOR_SECTIONS`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L125) `#else`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L127) `#endif`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L131) `#ifdef TBB_VECTOR_SECTIONS`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L136) `#else`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L138) `#endif`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L142) `#ifdef TBB_VECTOR_SECTIONS`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L149) `#else`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L153) `#endif`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L157) `#ifdef TBB_VECTOR_SECTIONS`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L160) `#endif`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L196) `#if defined(_WIN64) && defined(_MSC_VER)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L199) `#endif`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L223) `#if !defined(_MSC_VER) \|\| defined(__INTEL_COMPILER)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L226) `#else`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L228) `#endif`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L367) `#if defined(_WIN64) && !defined(_CPPLIB_VER)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L369) `#endif`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L374) `#if defined(_WIN64) && !defined(_CPPLIB_VER)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L376) `#else`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L379) `#endif`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L425) `#if !defined(_MSC_VER) \|\| _CPPLIB_VER>=300`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L429) `#else`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L433) `#endif`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L469) `#ifdef TBB_VECTOR_NO_SOLID`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L471) `#else`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L476) `#endif`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L647) `#if !TBB_VECTOR_NO_SOLID`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L649) `#else`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L651) `#endif`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L733) `#ifdef TBB_VECTOR_NO_SOLID`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L735) `#else`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L740) `#endif`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L855) `#endif`


## Function list
- [L75–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L75-L77) `~segment_t()` → [`~segment_t`](../../../../../symbols/8d.md#sym-8dd125b1a4b856d1ef4e74fb3ca6d1eb395e1659)
- [L100–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L100-L110) `concurrent_vector_base()` → [`concurrent_vector_base`](../../../../../symbols/18.md#sym-18f391f545276e002249f54306dc59c839918e52)
- [L119–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L119-L128) `static segment_index_t segment_index_of( size_type index )` → [`segment_index_of`](../../../../../symbols/1d.md#sym-1da0df0ff5a1c4033cbb097979aaf327b0f5f9e5)
- [L130–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L130-L139) `static segment_index_t segment_base( segment_index_t k )` → [`segment_base`](../../../../../symbols/2e.md#sym-2e4198ac1bb35b29b059e792ed2578111769a5df)
- [L141–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L141-L154) `static inline segment_index_t segment_base_index_of( segment_index_t &index )` → [`segment_base_index_of`](../../../../../symbols/55.md#sym-554e9f03952d9ab4e97dc3237adac6ae2c827421)
- [L156–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L156-L162) `static size_type segment_size( segment_index_t k )` → [`segment_size`](../../../../../symbols/8c.md#sym-8c99323af85efe4553a81f999c9fa2273e042e9f)
- [L230–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L230-L234) `vector_iterator( const Container& vector, size_t index ) : my_vector(const_cast<Container*>(&vector)), my_index(index), my_item(NULL)` → [`vector_iterator`](../../../../../symbols/74.md#sym-74c57c282d158e72dca4e3cbbe635923332baa39)
- [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L240-L244) `vector_iterator( const vector_iterator<Container,typename Container::value_type>& other ) : my_vector(other.my_vector), my_index(other.my_index), my_item(other.my_item)` → [`vector_iterator`](../../../../../symbols/74.md#sym-74c57c282d158e72dca4e3cbbe635923332baa39)
- [L246–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L246-L248) `vector_iterator operator+( ptrdiff_t offset ) const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L249-L251) `friend vector_iterator operator+( ptrdiff_t offset, const vector_iterator& v )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L252–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L252-L256) `vector_iterator operator+=( ptrdiff_t offset )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L257–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L257-L259) `vector_iterator operator-( ptrdiff_t offset ) const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L260–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L260-L264) `vector_iterator operator-=( ptrdiff_t offset )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L265–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L265-L272) `Value& operator*() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L273–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L273-L275) `Value& operator[]( ptrdiff_t k ) const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L276) `Value* operator->() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L279–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L279-L291) `vector_iterator& operator++()` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L294–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L294-L307) `vector_iterator& operator--()` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L310–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L310-L314) `vector_iterator operator++(int)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L317–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L317-L321) `vector_iterator operator--(int)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L333–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L333-L335) `bool operator==( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L338–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L338-L340) `bool operator!=( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L343–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L343-L345) `bool operator<( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L348–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L348-L350) `bool operator>( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L353–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L353-L355) `bool operator>=( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L358–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L358-L360) `bool operator<=( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L363–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L363-L365) `ptrdiff_t operator-( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L382) `allocator_base(const allocator_type &a = allocator_type() ) : allocator(a)` → [`allocator_base`](../../../../../symbols/9b.md#sym-9b66679e8712ab1116ac8869e79615af9318dbd7)
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L402) `generic_range_type( I begin_, I end_, size_t grainsize = 1) : blocked_range<I>(begin_,end_,grainsize)` → [`generic_range_type`](../../../../../symbols/f6.md#sym-f6ce25b7c94c3363a1098afe27ab0361e4158b7b)
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L403) `generic_range_type( generic_range_type& r, split ) : blocked_range<I>(r,split())` → [`generic_range_type`](../../../../../symbols/f6.md#sym-f6ce25b7c94c3363a1098afe27ab0361e4158b7b)
- [L446–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L446-L450) `concurrent_vector(const allocator_type &a = allocator_type()) : internal::allocator_base<T, A>(a)` → [`concurrent_vector`](../../../../../symbols/99.md#sym-99cc222dbc365e54177b9288ea9b875f815b5020)
- [L453–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L453-L456) `concurrent_vector( const concurrent_vector& vector )` → [`concurrent_vector`](../../../../../symbols/99.md#sym-99cc222dbc365e54177b9288ea9b875f815b5020)
- [L460–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L460-L463) `concurrent_vector( const concurrent_vector<T, M>& vector )` → [`concurrent_vector`](../../../../../symbols/99.md#sym-99cc222dbc365e54177b9288ea9b875f815b5020)
- [L466–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L466-L477) `explicit concurrent_vector(size_type n)` → [`concurrent_vector`](../../../../../symbols/99.md#sym-99cc222dbc365e54177b9288ea9b875f815b5020)
- [L480–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L480-L485) `explicit concurrent_vector(size_type n, const_reference t, const allocator_type& a = allocator_type()) : internal::allocator_base<T, A>(a)` → [`concurrent_vector`](../../../../../symbols/99.md#sym-99cc222dbc365e54177b9288ea9b875f815b5020)
- [L489–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L489-L494) `concurrent_vector(I first, I last, const allocator_type &a = allocator_type()) : internal::allocator_base<T, A>(a)` → [`concurrent_vector`](../../../../../symbols/99.md#sym-99cc222dbc365e54177b9288ea9b875f815b5020)
- [L497–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L497-L501) `concurrent_vector& operator=( const concurrent_vector& vector )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L505–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L505-L510) `concurrent_vector& operator=( const concurrent_vector<T, M>& vector )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L517–519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L517-L519) `size_type grow_by( size_type delta )` → [`grow_by`](../../../../../symbols/03.md#sym-03d15b9ddd7cd045edc0266d47b41ce5908e9a7f)
- [L523–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L523-L525) `size_type grow_by( size_type delta, const_reference t )` → [`grow_by`](../../../../../symbols/03.md#sym-03d15b9ddd7cd045edc0266d47b41ce5908e9a7f)
- [L528–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L528-L531) `void grow_to_at_least( size_type n )` → [`grow_to_at_least`](../../../../../symbols/d2.md#sym-d2c43920f57757f93324547ffd0ab41a6600fb99)
- [L534–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L534-L538) `size_type push_back( const_reference item )` → [`push_back`](../../../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0)
- [L543–545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L543-L545) `reference operator[]( size_type index )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L548–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L548-L550) `const_reference operator[]( size_type index ) const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L553–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L553-L557) `reference at( size_type index )` → [`at`](../../../../../symbols/27.md#sym-27e90dfa57c358acfaf470860f6f72c9282ce995)
- [L560–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L560-L564) `const_reference at( size_type index ) const` → [`at`](../../../../../symbols/27.md#sym-27e90dfa57c358acfaf470860f6f72c9282ce995)
- [L566–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L566-L568) `range_type range( size_t grainsize = 1)` → [`range`](../../../../../symbols/4d.md#sym-4d55af37dbbb6a42088d917caa1ca25428ec42c9)
- [L570–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L570-L572) `const_range_type range( size_t grainsize = 1 ) const` → [`range`](../../../../../symbols/4d.md#sym-4d55af37dbbb6a42088d917caa1ca25428ec42c9)
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L577) `size_type size() const` → [`size`](../../../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3)
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L580) `bool empty() const` → [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea)
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L583) `size_type capacity() const` → [`capacity`](../../../../../symbols/7c.md#sym-7cb1f56d3fbe09e809244fc8e13671cd876e3860)
- [L588–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L588-L591) `void reserve( size_type n )` → [`reserve`](../../../../../symbols/5b.md#sym-5bac43c0231290341c42a3cef48b789922d02b35)
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L597) `size_type max_size() const` → [`max_size`](../../../../../symbols/05.md#sym-05e0d4e478aa9a8bf280df8eb594fe5e7c0fc211)
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L604) `iterator begin()` → [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6)
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L606) `iterator end()` → [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f)
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L608) `const_iterator begin() const` → [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6)
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L610) `const_iterator end() const` → [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f)
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L612) `reverse_iterator rbegin()` → [`rbegin`](../../../../../symbols/64.md#sym-64ed3873f47fcb5725820b6e94039c3144e22009)
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L614) `reverse_iterator rend()` → [`rend`](../../../../../symbols/c8.md#sym-c810c92e2e651ecd9f907d2df388b7d790c13a71)
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L616) `const_reverse_iterator rbegin() const` → [`rbegin`](../../../../../symbols/64.md#sym-64ed3873f47fcb5725820b6e94039c3144e22009)
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L618) `const_reverse_iterator rend() const` → [`rend`](../../../../../symbols/c8.md#sym-c810c92e2e651ecd9f907d2df388b7d790c13a71)
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L620) `reference front()` → [`front`](../../../../../symbols/1b.md#sym-1b78eb3be0ae3f0e1963a6a98ad72bdc7365d924)
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L622) `const_reference front() const` → [`front`](../../../../../symbols/1b.md#sym-1b78eb3be0ae3f0e1963a6a98ad72bdc7365d924)
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L624) `reference back()` → [`back`](../../../../../symbols/61.md#sym-61bb8d29b5be7db307cb29005bff087ebe300454)
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L626) `const_reference back() const` → [`back`](../../../../../symbols/61.md#sym-61bb8d29b5be7db307cb29005bff087ebe300454)
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L628) `allocator_type get_allocator() const` → [`get_allocator`](../../../../../symbols/27.md#sym-2790d199b4cbcee2caa5ddb8e18eb3fb3d85e863)
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L631) `void assign(size_type n, const_reference t)` → [`assign`](../../../../../symbols/90.md#sym-9009b730f26e909d049a4a0c3612e3c61160f37f)
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L634) `void assign(I first, I last)` → [`assign`](../../../../../symbols/90.md#sym-9009b730f26e909d049a4a0c3612e3c61160f37f)
- [L637–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L637-L642) `void swap(concurrent_vector &vector)` → [`swap`](../../../../../symbols/ad.md#sym-ade3217578be1546a1b2a6827e4b13aa6d48d141)
- [L645–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L645-L652) `void clear()` → [`clear`](../../../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99)
- [L655–658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L655-L658) `~concurrent_vector()` → [`~concurrent_vector`](../../../../../symbols/4e.md#sym-4e07dd69b8fe65c4263b4386863af5cb39de0c61)
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L660) `inline const internal::concurrent_vector_base &internal_vector_base() const` → [`internal_vector_base`](../../../../../symbols/a5.md#sym-a5d740a763308c8171fce43ec4cf6c4c50a5ea7f)
- [L663–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L663-L665) `static void *internal_allocator(internal::concurrent_vector_base &vb, size_t k)` → [`internal_allocator`](../../../../../symbols/36.md#sym-3694369a1b4bf0f82268e692cd8ea455c2419541)
- [L696–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L696-L702) `void concurrent_vector<T, A>::compact()` → [`compact`](../../../../../symbols/4f.md#sym-4f44e2cffa8f7b516c9e499285c951d788431a28)
- [L705–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L705-L720) `void concurrent_vector<T, A>::internal_free_segments(segment_t *table, segment_index_t k, segment_index_t first_block)` → [`internal_free_segments`](../../../../../symbols/8d.md#sym-8db551d60a3197eead3d2dee14cecdbe500ee7d7)
- [L723–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L723-L728) `T& concurrent_vector<T, A>::internal_subscript( size_type index ) const` → [`internal_subscript`](../../../../../symbols/36.md#sym-365acfc1d038fee501b68a40bd1e29bea28f0c42)
- [L731–741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L731-L741) `void concurrent_vector<T, A>::internal_assign(size_type n, const_reference t)` → [`internal_assign`](../../../../../symbols/24.md#sym-246023c80aecbc762c6b60b426e966f7df049065)
- [L744–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L744-L752) `void concurrent_vector<T, A>::internal_assign(I first, I last)` → [`internal_assign`](../../../../../symbols/24.md#sym-246023c80aecbc762c6b60b426e966f7df049065)
- [L755–759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L755-L759) `void concurrent_vector<T, A>::initialize_array( void* begin, const void *, size_type n )` → [`initialize_array`](../../../../../symbols/b9.md#sym-b90931d93c14cd47446b42a96a89d0ec5e444d27)
- [L762–767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L762-L767) `void concurrent_vector<T, A>::initialize_array_by( void* begin, const void *src, size_type n )` → [`initialize_array_by`](../../../../../symbols/78.md#sym-78887edcb317512fb3edbe3ff982cc344cc2f4e4)
- [L770–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L770-L775) `void concurrent_vector<T, A>::copy_array( void* dst, const void* src, size_type n )` → [`copy_array`](../../../../../symbols/5e.md#sym-5eaf47d723c365ca1bc333617e6d29105abc764a)
- [L778–783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L778-L783) `void concurrent_vector<T, A>::assign_array( void* dst, const void* src, size_type n )` → [`assign_array`](../../../../../symbols/bc.md#sym-bc858902de651e3032f71b61f5d19058574d85c8)
- [L786–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L786-L790) `void concurrent_vector<T, A>::destroy_array( void* begin, size_type n )` → [`destroy_array`](../../../../../symbols/ac.md#sym-acb0899323919b9badaf9438a2fafdfa7c769dbb)
- [L794–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L794-L803) `inline bool operator==(const concurrent_vector<T, A1> &a, const concurrent_vector<T, A2> &b)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L806–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L806-L807) `inline bool operator!=(const concurrent_vector<T, A1> &a, const concurrent_vector<T, A2> &b)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L810–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L810-L811) `inline bool operator<(const concurrent_vector<T, A1> &a, const concurrent_vector<T, A2> &b)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L814–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L814-L815) `inline bool operator>(const concurrent_vector<T, A1> &a, const concurrent_vector<T, A2> &b)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L818–819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L818-L819) `inline bool operator<=(const concurrent_vector<T, A1> &a, const concurrent_vector<T, A2> &b)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L822–823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L822-L823) `inline bool operator>=(const concurrent_vector<T, A1> &a, const concurrent_vector<T, A2> &b)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L826–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L826-L827) `inline void swap(concurrent_vector<T, A> &a, concurrent_vector<T, A> &b)` → [`swap`](../../../../../symbols/ad.md#sym-ade3217578be1546a1b2a6827e4b13aa6d48d141)


### ~segment_t — [L75–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L75-L77)

`~segment_t()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L76) **call_expression** `__TBB_ASSERT( !array, "<string>" )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L76) **unary_expression** `!array`


### concurrent_vector_base — [L100–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L100-L110)

`concurrent_vector_base()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L101) **assignment_expression** `my_early_size = 0`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L102) **unary_expression** `!TBB_VECTOR_NO_SOLID`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L103) **assignment_expression** `my_first_block = 0`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L105) **assignment_expression** `my_first_block = default_initial_segments`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L107) **binary_expression** `i < pointers_per_short_table`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L107) **for_statement** `for( segment_index_t i = 0; i < pointers_per_short_table; i++)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L107) **init_declarator** `i = 0`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L107) **update_expression** `i++`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L108) **assignment_expression** `my_storage[i].array = NULL`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L109) **assignment_expression** `my_segment = my_storage`


### segment_index_of — [L119–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L119-L128)

`static segment_index_t segment_index_of( size_type index )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L121) **binary_expression** `index >> segments_per_section`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L121) **init_declarator** `section = index >> segments_per_section`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L122) **assignment_expression** `index &= items_per_section-1`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L122) **binary_expression** `items_per_section-1`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L123) **binary_expression** `section * segments_per_section`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L123) **init_declarator** `segment_base = section * segments_per_section`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L124) **binary_expression** `__TBB_Log2( index\|1 ) + segment_base`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L124) **binary_expression** `index\|1`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L124) **call_expression** `__TBB_Log2( index\|1 )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L124) **call_expression** `segment_index_t( __TBB_Log2( index\|1 ) + segment_base)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L124) **return_statement** `return segment_index_t( __TBB_Log2( index\|1 ) + segment_base);`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L126) **binary_expression** `index\|1`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L126) **call_expression** `__TBB_Log2( index\|1 )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L126) **call_expression** `segment_index_t( __TBB_Log2( index\|1 ) )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L126) **return_statement** `return segment_index_t( __TBB_Log2( index\|1 ) );`


### segment_base — [L130–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L130-L139)

`static segment_index_t segment_base( segment_index_t k )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L132) **binary_expression** `k / segments_per_section`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L132) **init_declarator** `section = k / segments_per_section`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L133) **assignment_expression** `k %= segments_per_section`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L134) **binary_expression** `section << segments_per_section`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L134) **init_declarator** `items_base = section << segments_per_section`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L135) **binary_expression** `(segment_index_t(1)<<k & ~segment_index_t(1)) + items_base`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L135) **binary_expression** `segment_index_t(1)<<k`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L135) **binary_expression** `segment_index_t(1)<<k & ~segment_index_t(1)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L135) **call_expression** `segment_index_t(1)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L135) **return_statement** `return (segment_index_t(1)<<k & ~segment_index_t(1)) + items_base;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L135) **unary_expression** `~segment_index_t(1)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L137) **binary_expression** `segment_index_t(1)<<k`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L137) **binary_expression** `segment_index_t(1)<<k & ~segment_index_t(1)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L137) **call_expression** `segment_index_t(1)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L137) **return_statement** `return (segment_index_t(1)<<k & ~segment_index_t(1));`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L137) **unary_expression** `~segment_index_t(1)`


### segment_base_index_of — [L141–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L141-L154)

`static inline segment_index_t segment_base_index_of( segment_index_t &index )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L143) **binary_expression** `index >> segments_per_section`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L143) **init_declarator** `section = index >> segments_per_section`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L144) **assignment_expression** `index &= items_per_section-1`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L144) **binary_expression** `items_per_section-1`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L145) **binary_expression** `section * segments_per_section`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L145) **init_declarator** `segment_base = section * segments_per_section`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L146) **binary_expression** `index\|1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L146) **call_expression** `__TBB_Log2( index\|1 )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L146) **call_expression** `segment_index_t( __TBB_Log2( index\|1 ) )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L146) **init_declarator** `k = segment_index_t( __TBB_Log2( index\|1 ) )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L147) **assignment_expression** `index -= segment_index_t(1) << k & ~segment_index_t(1)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L147) **binary_expression** `segment_index_t(1) << k`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L147) **binary_expression** `segment_index_t(1) << k & ~segment_index_t(1)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L147) **call_expression** `segment_index_t(1)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L147) **unary_expression** `~segment_index_t(1)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L148) **binary_expression** `k + segment_base`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L148) **return_statement** `return k + segment_base;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L150) **call_expression** `segment_index_of( index )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L150) **init_declarator** `k = segment_index_of( index )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L151) **assignment_expression** `index -= segment_base(k)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L151) **call_expression** `segment_base(k)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L152) **return_statement** `return k;`


### segment_size — [L156–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L156-L162)

`static size_type segment_size( segment_index_t k )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L158) **assignment_expression** `k %= segments_per_section`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L159) **call_expression** `segment_index_t(2)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L159) **if_statement** `if(!k)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L159) **return_statement** `return segment_index_t(2);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L159) **unary_expression** `!k`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L161) **binary_expression** `segment_index_t(1)<<k`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L161) **call_expression** `segment_index_t(1)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L161) **return_statement** `return segment_index_t(1)<<k;`


### vector_iterator — [L230–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L230-L234)

`vector_iterator( const Container& vector, size_t index ) : my_vector(const_cast<Container*>(&vector)), my_index(index), my_item(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L231) **call_expression** `const_cast<Container*>(&vector)`


### vector_iterator — [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L240-L244)

`vector_iterator( const vector_iterator<Container,typename Container::value_type>& other ) : my_vector(other.my_vector), my_index(other.my_index), my_item(other.my_item)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### operator+ — [L246–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L246-L248)

`vector_iterator operator+( ptrdiff_t offset ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L247) **binary_expression** `my_index+offset`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L247) **call_expression** `vector_iterator( *my_vector, my_index+offset )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L247) **return_statement** `return vector_iterator( *my_vector, my_index+offset );`


### vector_iterator operator+ — [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L249-L251)

`friend vector_iterator operator+( ptrdiff_t offset, const vector_iterator& v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L250) **binary_expression** `v.my_index+offset`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L250) **call_expression** `vector_iterator( *v.my_vector, v.my_index+offset )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L250) **return_statement** `return vector_iterator( *v.my_vector, v.my_index+offset );`


### operator+= — [L252–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L252-L256)

`vector_iterator operator+=( ptrdiff_t offset )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L253) **assignment_expression** `my_index+=offset`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L254) **assignment_expression** `my_item = NULL`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L255) **return_statement** `return *this;`


### operator- — [L257–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L257-L259)

`vector_iterator operator-( ptrdiff_t offset ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L258) **binary_expression** `my_index-offset`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L258) **call_expression** `vector_iterator( *my_vector, my_index-offset )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L258) **return_statement** `return vector_iterator( *my_vector, my_index-offset );`


### operator-= — [L260–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L260-L264)

`vector_iterator operator-=( ptrdiff_t offset )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L261) **assignment_expression** `my_index-=offset`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L262) **assignment_expression** `my_item = NULL`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L263) **return_statement** `return *this;`


### operator* — [L265–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L265-L272)

`Value& operator*() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L266) **init_declarator** `* item = my_item`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L267) **if_statement** `if( !item )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L267) **unary_expression** `!item`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L268) **assignment_expression** `item = my_item = &my_vector->internal_subscript(my_index)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L268) **assignment_expression** `my_item = &my_vector->internal_subscript(my_index)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L268) **call_expression** `my_vector->internal_subscript(my_index)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L270) **binary_expression** `item==&my_vector->internal_subscript(my_index)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L270) **call_expression** `__TBB_ASSERT( item==&my_vector->internal_subscript(my_index), "<string>" )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L270) **call_expression** `my_vector->internal_subscript(my_index)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L271) **return_statement** `return *item;`


### operator[] — [L273–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L273-L275)

`Value& operator[]( ptrdiff_t k ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L274) **binary_expression** `my_index+k`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L274) **call_expression** `my_vector->internal_subscript(my_index+k)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L274) **return_statement** `return my_vector->internal_subscript(my_index+k);`


### operator-> — [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L276)

`Value* operator->() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L276) **binary_expression** `&operator*()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L276) **return_statement** `return &operator*();`


### operator++ — [L279–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L279-L291)

`vector_iterator& operator++()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L280) **init_declarator** `k = ++my_index`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L280) **update_expression** `++my_index`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L281) **if_statement** `if( my_item )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L283) **binary_expression** `(k& k-2)==0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L283) **binary_expression** `k& k-2`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L283) **binary_expression** `k-2`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L283) **if_statement** `if( (k& k-2)==0 )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L285) **assignment_expression** `my_item= NULL`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L287) **update_expression** `++my_item`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L290) **return_statement** `return *this;`


### operator-- — [L294–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L294-L307)

`vector_iterator& operator--()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L295) **binary_expression** `my_index>0`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L295) **call_expression** `__TBB_ASSERT( my_index>0, "<string>" )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L296) **init_declarator** `k = my_index--`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L296) **update_expression** `my_index--`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L297) **if_statement** `if( my_item )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L299) **binary_expression** `(k& k-2)==0`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L299) **binary_expression** `k& k-2`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L299) **binary_expression** `k-2`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L299) **if_statement** `if( (k& k-2)==0 )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L301) **assignment_expression** `my_item= NULL`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L303) **update_expression** `--my_item`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L306) **return_statement** `return *this;`


### operator++ — [L310–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L310-L314)

`vector_iterator operator++(int)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L311) **init_declarator** `result = *this`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L313) **return_statement** `return result;`


### operator-- — [L317–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L317-L321)

`vector_iterator operator--(int)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L318) **init_declarator** `result = *this`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L320) **return_statement** `return result;`


### operator== — [L333–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L333-L335)

`bool operator==( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L334) **binary_expression** `i.my_index==j.my_index`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L334) **return_statement** `return i.my_index==j.my_index;`


### operator!= — [L338–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L338-L340)

`bool operator!=( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L339) **binary_expression** `i==j`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L339) **return_statement** `return !(i==j);`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L339) **unary_expression** `!(i==j)`


### operator< — [L343–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L343-L345)

`bool operator<( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L344) **binary_expression** `i.my_index<j.my_index`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L344) **return_statement** `return i.my_index<j.my_index;`


### operator> — [L348–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L348-L350)

`bool operator>( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L349) **binary_expression** `j<i`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L349) **return_statement** `return j<i;`


### operator>= — [L353–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L353-L355)

`bool operator>=( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L354) **binary_expression** `i<j`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L354) **return_statement** `return !(i<j);`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L354) **unary_expression** `!(i<j)`


### operator<= — [L358–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L358-L360)

`bool operator<=( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L359) **binary_expression** `j<i`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L359) **return_statement** `return !(j<i);`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L359) **unary_expression** `!(j<i)`


### operator- — [L363–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L363-L365)

`ptrdiff_t operator-( const vector_iterator<Container,T>& i, const vector_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L364) **binary_expression** `ptrdiff_t(i.my_index)-ptrdiff_t(j.my_index)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L364) **call_expression** `ptrdiff_t(i.my_index)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L364) **call_expression** `ptrdiff_t(j.my_index)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L364) **return_statement** `return ptrdiff_t(i.my_index)-ptrdiff_t(j.my_index);`


### allocator_base — [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L382)

`allocator_base(const allocator_type &a = allocator_type() ) : allocator(a)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L382) **call_expression** `allocator_type()`


### generic_range_type — [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L402)

`generic_range_type( I begin_, I end_, size_t grainsize = 1) : blocked_range<I>(begin_,end_,grainsize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### generic_range_type — [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L403)

`generic_range_type( generic_range_type& r, split ) : blocked_range<I>(r,split())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L403) **call_expression** `split()`


### concurrent_vector — [L446–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L446-L450)

`concurrent_vector(const allocator_type &a = allocator_type()) : internal::allocator_base<T, A>(a)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L446) **call_expression** `allocator_type()`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L449) **assignment_expression** `vector_allocator_ptr = &internal_allocator`


### concurrent_vector — [L453–456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L453-L456)

`concurrent_vector( const concurrent_vector& vector )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L454) **assignment_expression** `vector_allocator_ptr = &internal_allocator`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L455) **call_expression** `internal_copy(vector, sizeof(T), &copy_array)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L455) **sizeof_expression** `sizeof(T)`


### concurrent_vector — [L460–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L460-L463)

`concurrent_vector( const concurrent_vector<T, M>& vector )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L461) **assignment_expression** `vector_allocator_ptr = &internal_allocator`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L462) **call_expression** `internal_copy(vector.internal_vector_base(), sizeof(T), &copy_array)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L462) **call_expression** `vector.internal_vector_base()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L462) **sizeof_expression** `sizeof(T)`


### concurrent_vector — [L466–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L466-L477)

`explicit concurrent_vector(size_type n)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L468) **assignment_expression** `vector_allocator_ptr = &internal_allocator`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L470) **call_expression** `grow_by( n )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L472) **if_statement** `if ( !n )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L472) **return_statement** `return;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L472) **unary_expression** `!n`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L473) **assignment_expression** `my_early_size = n`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L473) **call_expression** `internal_reserve(n, sizeof(T), max_size())`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L473) **call_expression** `max_size()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L473) **sizeof_expression** `sizeof(T)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L474) **binary_expression** `my_first_block == segment_index_of(n)+1`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L474) **binary_expression** `segment_index_of(n)+1`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L474) **call_expression** `__TBB_ASSERT( my_first_block == segment_index_of(n)+1, NULL )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L474) **call_expression** `segment_index_of(n)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L475) **call_expression** `initialize_array(static_cast<T*>(my_segment[0].array), NULL, n)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L475) **call_expression** `static_cast<T*>(my_segment[0].array)`


### concurrent_vector — [L480–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L480-L485)

`explicit concurrent_vector(size_type n, const_reference t, const allocator_type& a = allocator_type()) : internal::allocator_base<T, A>(a)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L480) **call_expression** `allocator_type()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L483) **assignment_expression** `vector_allocator_ptr = &internal_allocator`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L484) **call_expression** `internal_assign( n, t )`


### concurrent_vector — [L489–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L489-L494)

`concurrent_vector(I first, I last, const allocator_type &a = allocator_type()) : internal::allocator_base<T, A>(a)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L489) **call_expression** `allocator_type()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L492) **assignment_expression** `vector_allocator_ptr = &internal_allocator`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L493) **call_expression** `internal_assign(first, last)`


### operator= — [L497–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L497-L501)

`concurrent_vector& operator=( const concurrent_vector& vector )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L498) **binary_expression** `this != &vector`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L498) **if_statement** `if( this != &vector )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L499) **call_expression** `concurrent_vector_base::internal_assign(vector, sizeof(T), &destroy_array, &assign_array, &copy_array)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L499) **sizeof_expression** `sizeof(T)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L500) **return_statement** `return *this;`


### operator= — [L505–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L505-L510)

`concurrent_vector& operator=( const concurrent_vector<T, M>& vector )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L506) **binary_expression** `reinterpret_cast<void*>( this ) != reinterpret_cast<const void*>( &vector )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L506) **call_expression** `reinterpret_cast<const void*>( &vector )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L506) **call_expression** `reinterpret_cast<void*>( this )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L506) **if_statement** `if( reinterpret_cast<void*>( this ) != reinterpret_cast<const void*>( &vector ) )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L507) **call_expression** `vector.internal_vector_base()`
- [L507–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L507-L508) **call_expression** `concurrent_vector_base::internal_assign(vector.internal_vector_base(), sizeof(T), &destroy_array, &assign_array, &copy_array)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L508) **sizeof_expression** `sizeof(T)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L509) **return_statement** `return *this;`


### grow_by — [L517–519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L517-L519)

`size_type grow_by( size_type delta )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L518) **call_expression** `internal_grow_by( delta, sizeof(T), &initialize_array, NULL )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L518) **conditional_expression** `delta ? internal_grow_by( delta, sizeof(T), &initialize_array, NULL ) : my_early_size`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L518) **return_statement** `return delta ? internal_grow_by( delta, sizeof(T), &initialize_array, NULL ) : my_early_size;`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L518) **sizeof_expression** `sizeof(T)`


### grow_by — [L523–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L523-L525)

`size_type grow_by( size_type delta, const_reference t )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L524) **call_expression** `internal_grow_by( delta, sizeof(T), &initialize_array_by, static_cast<const void*>(&t) )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L524) **call_expression** `static_cast<const void*>(&t)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L524) **conditional_expression** `delta ? internal_grow_by( delta, sizeof(T), &initialize_array_by, static_cast<const void*>(&t) ) : my_early_size`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L524) **return_statement** `return delta ? internal_grow_by( delta, sizeof(T), &initialize_array_by, static_cast<const void*>(&t) ) : my_early_size;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L524) **sizeof_expression** `sizeof(T)`


### grow_to_at_least — [L528–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L528-L531)

`void grow_to_at_least( size_type n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L529) **binary_expression** `my_early_size<n`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L529) **if_statement** `if( my_early_size<n )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L530) **call_expression** `internal_grow_to_at_least( n, sizeof(T), &initialize_array, NULL )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L530) **sizeof_expression** `sizeof(T)`


### push_back — [L534–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L534-L538)

`size_type push_back( const_reference item )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L536) **call_expression** `internal_push_back(sizeof(T),k)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L536) **new_expression** `new( internal_push_back(sizeof(T),k) ) T(item)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L536) **sizeof_expression** `sizeof(T)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L537) **return_statement** `return k;`


### operator[] — [L543–545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L543-L545)

`reference operator[]( size_type index )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L544) **call_expression** `internal_subscript(index)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L544) **return_statement** `return internal_subscript(index);`


### operator[] — [L548–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L548-L550)

`const_reference operator[]( size_type index ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L549) **call_expression** `internal_subscript(index)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L549) **return_statement** `return internal_subscript(index);`


### at — [L553–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L553-L557)

`reference at( size_type index )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L554) **binary_expression** `index >= size()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L554) **call_expression** `size()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L554) **if_statement** `if( index >= size() )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L555) **call_expression** `internal_throw_exception(0)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L556) **call_expression** `internal_subscript(index)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L556) **return_statement** `return internal_subscript(index);`


### at — [L560–564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L560-L564)

`const_reference at( size_type index ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L561) **binary_expression** `index >= size()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L561) **call_expression** `size()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L561) **if_statement** `if( index >= size() )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L562) **call_expression** `internal_throw_exception(0)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L563) **call_expression** `internal_subscript(index)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L563) **return_statement** `return internal_subscript(index);`


### range — [L566–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L566-L568)

`range_type range( size_t grainsize = 1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L567) **call_expression** `begin()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L567) **call_expression** `end()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L567) **call_expression** `range_type( begin(), end(), grainsize )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L567) **return_statement** `return range_type( begin(), end(), grainsize );`


### range — [L570–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L570-L572)

`const_range_type range( size_t grainsize = 1 ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L571) **call_expression** `begin()`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L571) **call_expression** `const_range_type( begin(), end(), grainsize )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L571) **call_expression** `end()`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L571) **return_statement** `return const_range_type( begin(), end(), grainsize );`


### size — [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L577)

`size_type size() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L577) **return_statement** `return my_early_size;`


### empty — [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L580)

`bool empty() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L580) **return_statement** `return !my_early_size;`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L580) **unary_expression** `!my_early_size`


### capacity — [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L583)

`size_type capacity() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L583) **call_expression** `internal_capacity()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L583) **return_statement** `return internal_capacity();`


### reserve — [L588–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L588-L591)

`void reserve( size_type n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L589) **if_statement** `if( n )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L590) **call_expression** `internal_reserve(n, sizeof(T), max_size())`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L590) **call_expression** `max_size()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L590) **sizeof_expression** `sizeof(T)`


### max_size — [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L597)

`size_type max_size() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L597) **binary_expression** `(~size_type(0))/sizeof(T)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L597) **call_expression** `size_type(0)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L597) **return_statement** `return (~size_type(0))/sizeof(T);`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L597) **sizeof_expression** `sizeof(T)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L597) **unary_expression** `~size_type(0)`


### begin — [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L604)

`iterator begin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L604) **call_expression** `iterator(*this,0)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L604) **return_statement** `return iterator(*this,0);`


### end — [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L606)

`iterator end()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L606) **call_expression** `iterator(*this,size())`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L606) **call_expression** `size()`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L606) **return_statement** `return iterator(*this,size());`


### begin — [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L608)

`const_iterator begin() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L608) **call_expression** `const_iterator(*this,0)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L608) **return_statement** `return const_iterator(*this,0);`


### end — [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L610)

`const_iterator end() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L610) **call_expression** `const_iterator(*this,size())`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L610) **call_expression** `size()`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L610) **return_statement** `return const_iterator(*this,size());`


### rbegin — [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L612)

`reverse_iterator rbegin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L612) **call_expression** `end()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L612) **call_expression** `reverse_iterator(end())`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L612) **return_statement** `return reverse_iterator(end());`


### rend — [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L614)

`reverse_iterator rend()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L614) **call_expression** `begin()`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L614) **call_expression** `reverse_iterator(begin())`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L614) **return_statement** `return reverse_iterator(begin());`


### rbegin — [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L616)

`const_reverse_iterator rbegin() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L616) **call_expression** `const_reverse_iterator(end())`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L616) **call_expression** `end()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L616) **return_statement** `return const_reverse_iterator(end());`


### rend — [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L618)

`const_reverse_iterator rend() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L618) **call_expression** `begin()`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L618) **call_expression** `const_reverse_iterator(begin())`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L618) **return_statement** `return const_reverse_iterator(begin());`


### front — [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L620)

`reference front()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L620) **call_expression** `begin()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L620) **return_statement** `return *begin();`


### front — [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L622)

`const_reference front() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L622) **call_expression** `begin()`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L622) **return_statement** `return *begin();`


### back — [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L624)

`reference back()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L624) **call_expression** `end()`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L624) **return_statement** `return *--end();`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L624) **update_expression** `--end()`


### back — [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L626)

`const_reference back() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L626) **call_expression** `end()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L626) **return_statement** `return *--end();`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L626) **update_expression** `--end()`


### get_allocator — [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L628)

`allocator_type get_allocator() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L628) **return_statement** `return this->allocator;`


### assign — [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L631)

`void assign(size_type n, const_reference t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L631) **call_expression** `clear()`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L631) **call_expression** `internal_assign( n, t )`


### assign — [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L634)

`void assign(I first, I last)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L634) **call_expression** `clear()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L634) **call_expression** `internal_assign( first, last )`


### swap — [L637–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L637-L642)

`void swap(concurrent_vector &vector)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L638) **binary_expression** `this != &vector`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L638) **if_statement** `if( this != &vector )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L639) **call_expression** `concurrent_vector_base::internal_swap(static_cast<concurrent_vector_base&>(vector))`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L639) **call_expression** `static_cast<concurrent_vector_base&>(vector)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L640) **call_expression** `std::swap(this->allocator, vector.allocator)`


### clear — [L645–652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L645-L652)

`void clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L646) **call_expression** `internal_clear(&destroy_array)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L646) **call_expression** `internal_free_segments( my_segment, internal_clear(&destroy_array), my_first_block )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L647) **unary_expression** `!TBB_VECTOR_NO_SOLID`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L648) **assignment_expression** `my_first_block = 0`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L650) **assignment_expression** `my_first_block = default_initial_segments`


### ~concurrent_vector — [L655–658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L655-L658)

`~concurrent_vector()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L656) **call_expression** `clear()`


### internal_vector_base — [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L660)

`inline const internal::concurrent_vector_base &internal_vector_base() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L660) **return_statement** `return *this;`


### internal_allocator — [L663–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L663-L665)

`static void *internal_allocator(internal::concurrent_vector_base &vb, size_t k)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L664) **call_expression** `static_cast<concurrent_vector<T, A>&>(vb)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L664) **call_expression** `static_cast<concurrent_vector<T, A>&>(vb).allocator.allocate(k)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L664) **return_statement** `return static_cast<concurrent_vector<T, A>&>(vb).allocator.allocate(k);`


### concurrent_vector<T, A>::compact — [L696–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L696-L702)

`void concurrent_vector<T, A>::compact()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L697) **init_declarator** `old_first_block = my_first_block`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L698) **binary_expression** `sizeof(segment_t) * pointers_per_long_table`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L698) **sizeof_expression** `sizeof(segment_t)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L699) **call_expression** `internal_compact( sizeof(T), reinterpret_cast<void*>(table_space), &destroy_array, &copy_array )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L699) **call_expression** `reinterpret_cast<void*>(table_space)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L699) **init_declarator** `*old_table = internal_compact( sizeof(T), reinterpret_cast<void*>(table_space), &destroy_array, &copy_array )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L699) **sizeof_expression** `sizeof(T)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L700) **if_statement** `if( old_table )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L701) **call_expression** `internal_free_segments( old_table, my_first_block, old_first_block )`


### concurrent_vector<T, A>::internal_free_segments — [L705–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L705-L720)

`void concurrent_vector<T, A>::internal_free_segments(segment_t *table, segment_index_t k, segment_index_t first_block)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L707) **binary_expression** `k > first_block`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L707) **while_statement** `while( k > first_block )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L708) **update_expression** `--k`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L709) **init_declarator** `& s = table[k]`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L710) **call_expression** `reinterpret_cast<T*>(s.array)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L710) **init_declarator** `* array = reinterpret_cast<T*>(s.array)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L711) **assignment_expression** `s.array = NULL`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L712) **call_expression** `segment_size(k)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L712) **call_expression** `this->allocator.deallocate( array, segment_size(k) )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L714) **call_expression** `reinterpret_cast<T*>(table[0].array)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L714) **init_declarator** `* array = reinterpret_cast<T*>(table[0].array)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L715) **if_statement** `if( array )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L716) **binary_expression** `first_block > 0`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L716) **call_expression** `__TBB_ASSERT( first_block > 0, NULL )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L717) **assignment_expression** `table[--k].array = 0`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L717) **binary_expression** `k > 0`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L717) **update_expression** `--k`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L717) **while_statement** `while(k > 0)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L718) **call_expression** `segment_size(first_block)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L718) **call_expression** `this->allocator.deallocate( array, segment_size(first_block) )`


### concurrent_vector<T, A>::internal_subscript — [L723–728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L723-L728)

`T& concurrent_vector<T, A>::internal_subscript( size_type index ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L724) **binary_expression** `index<size()`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L724) **call_expression** `__TBB_ASSERT( index<size(), "<string>" )`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L724) **call_expression** `size()`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L725) **init_declarator** `j = index`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L726) **call_expression** `segment_base_index_of( j )`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L726) **init_declarator** `k = segment_base_index_of( j )`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L727) **call_expression** `static_cast<T*>(my_segment[k].array)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L727) **return_statement** `return static_cast<T*>(my_segment[k].array)[j];`


### concurrent_vector<T, A>::internal_assign — [L731–741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L731-L741)

`void concurrent_vector<T, A>::internal_assign(size_type n, const_reference t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L734) **call_expression** `grow_by( n, t )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L736) **if_statement** `if( !n )`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L736) **return_statement** `return;`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L736) **unary_expression** `!n`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L737) **assignment_expression** `my_early_size = n`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L737) **call_expression** `internal_reserve(n, sizeof(T), max_size())`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L737) **call_expression** `max_size()`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L737) **sizeof_expression** `sizeof(T)`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L738) **binary_expression** `my_first_block == segment_index_of(n)+1`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L738) **binary_expression** `segment_index_of(n)+1`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L738) **call_expression** `__TBB_ASSERT( my_first_block == segment_index_of(n)+1, NULL )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L738) **call_expression** `segment_index_of(n)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L739) **call_expression** `initialize_array_by(static_cast<T*>(my_segment[0].array), static_cast<const void*>(&t), n)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L739) **call_expression** `static_cast<T*>(my_segment[0].array)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L739) **call_expression** `static_cast<const void*>(&t)`


### concurrent_vector<T, A>::internal_assign — [L744–752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L744-L752)

`void concurrent_vector<T, A>::internal_assign(I first, I last)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L745) **call_expression** `std::distance(first, last)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L745) **init_declarator** `n = std::distance(first, last)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L746) **if_statement** `if( !n )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L746) **return_statement** `return;`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L746) **unary_expression** `!n`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L747) **assignment_expression** `my_early_size = n`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L747) **call_expression** `internal_reserve(n, sizeof(T), max_size())`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L747) **call_expression** `max_size()`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L747) **sizeof_expression** `sizeof(T)`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L748) **binary_expression** `my_first_block == segment_index_of(n)+1`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L748) **binary_expression** `segment_index_of(n)+1`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L748) **call_expression** `__TBB_ASSERT( my_first_block == segment_index_of(n)+1, NULL )`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L748) **call_expression** `segment_index_of(n)`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L749) **call_expression** `static_cast<T*>(my_segment[0].array)`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L749) **init_declarator** `* array = static_cast<T*>(my_segment[0].array)`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L750) **binary_expression** `j < n`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L750) **for_statement** `for( size_type j = 0; j < n; ++j, ++first )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L750) **init_declarator** `j = 0`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L750) **update_expression** `++first`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L750) **update_expression** `++j`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L751) **new_expression** `new( &array[j] ) T( *first )`


### concurrent_vector<T, A>::initialize_array — [L755–759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L755-L759)

`void concurrent_vector<T, A>::initialize_array( void* begin, const void *, size_type n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L756) **call_expression** `static_cast<T*>(begin)`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L756) **init_declarator** `* array = static_cast<T*>(begin)`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L757) **binary_expression** `j<n`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L757) **for_statement** `for( size_type j=0; j<n; ++j )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L757) **init_declarator** `j=0`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L757) **update_expression** `++j`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L758) **new_expression** `new( &array[j] ) T()`


### concurrent_vector<T, A>::initialize_array_by — [L762–767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L762-L767)

`void concurrent_vector<T, A>::initialize_array_by( void* begin, const void *src, size_type n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L763) **call_expression** `static_cast<T*>(begin)`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L763) **init_declarator** `* array = static_cast<T*>(begin)`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L764) **call_expression** `static_cast<const T*>(src)`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L764) **init_declarator** `&s = *static_cast<const T*>(src)`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L765) **binary_expression** `j<n`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L765) **for_statement** `for( size_type j=0; j<n; ++j )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L765) **init_declarator** `j=0`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L765) **update_expression** `++j`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L766) **new_expression** `new( &array[j] ) T(s)`


### concurrent_vector<T, A>::copy_array — [L770–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L770-L775)

`void concurrent_vector<T, A>::copy_array( void* dst, const void* src, size_type n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L771) **call_expression** `static_cast<T*>(dst)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L771) **init_declarator** `* d = static_cast<T*>(dst)`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L772) **call_expression** `static_cast<const T*>(src)`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L772) **init_declarator** `* s = static_cast<const T*>(src)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L773) **binary_expression** `j<n`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L773) **for_statement** `for( size_type j=0; j<n; ++j )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L773) **init_declarator** `j=0`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L773) **update_expression** `++j`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L774) **new_expression** `new( &d[j] ) T(s[j])`


### concurrent_vector<T, A>::assign_array — [L778–783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L778-L783)

`void concurrent_vector<T, A>::assign_array( void* dst, const void* src, size_type n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L779) **call_expression** `static_cast<T*>(dst)`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L779) **init_declarator** `* d = static_cast<T*>(dst)`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L780) **call_expression** `static_cast<const T*>(src)`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L780) **init_declarator** `* s = static_cast<const T*>(src)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L781) **binary_expression** `j<n`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L781) **for_statement** `for( size_type j=0; j<n; ++j )`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L781) **init_declarator** `j=0`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L781) **update_expression** `++j`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L782) **assignment_expression** `d[j] = s[j]`


### concurrent_vector<T, A>::destroy_array — [L786–790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L786-L790)

`void concurrent_vector<T, A>::destroy_array( void* begin, size_type n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L787) **call_expression** `static_cast<T*>(begin)`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L787) **init_declarator** `* array = static_cast<T*>(begin)`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L788) **binary_expression** `j>0`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L788) **for_statement** `for( size_type j=n; j>0; --j )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L788) **init_declarator** `j=n`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L788) **update_expression** `--j`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L789) **binary_expression** `j-1`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L789) **call_expression** `array[j-1].~T()`


### operator== — [L794–803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L794-L803)

`inline bool operator==(const concurrent_vector<T, A1> &a, const concurrent_vector<T, A2> &b)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L797) **binary_expression** `a.size() != b.size()`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L797) **call_expression** `a.size()`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L797) **call_expression** `b.size()`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L797) **if_statement** `if(a.size() != b.size())`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L797) **return_statement** `return false;`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L798) **call_expression** `a.begin()`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L798) **init_declarator** `i(a.begin())`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L799) **call_expression** `b.begin()`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L799) **init_declarator** `j(b.begin())`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L800) **binary_expression** `i != a.end()`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L800) **call_expression** `a.end()`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L800) **for_statement** `for(; i != a.end(); ++i, ++j)`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L800) **update_expression** `++i`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L800) **update_expression** `++j`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L801) **binary_expression** `*i == *j`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L801) **if_statement** `if( !(*i == *j) )`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L801) **return_statement** `return false;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_vector.h#L801) **unary_expression** `!(*i == *j)`
