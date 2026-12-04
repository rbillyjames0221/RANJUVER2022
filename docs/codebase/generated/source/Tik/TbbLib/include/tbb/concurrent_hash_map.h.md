# RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h

Source: [RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h)

- Encoding: `utf-8-sig`; lines: 714
- Parsed function definitions: 57; syntax errors: 5
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L31) `tbb_stddef.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L33) `cache_aligned_allocator.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/cache_aligned_allocator.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L34) `spin_rw_mutex.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L35) `atomic.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/atomic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/atomic.h)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L36) `iterator` — external/unresolved
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L37) `utility` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L30-L31) **preproc_def** `#define __TBB_concurrent_hash_map_H`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L44) **class_specifier** `hash_map_range`
- [L46–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L46-L60) **struct_specifier** `hash_map_segment_base`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L48) **field_declaration** `spin_rw_mutex my_mutex;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L51) **field_declaration** `atomic<size_t> my_logical_size;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L55) **field_declaration** `size_t my_physical_size;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L59) **field_declaration** `bool internal_grow_predicate() const;`
- [L66–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L66-L141) **class_specifier** `hash_map_iterator`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L67) **type_definition** `typedef typename Container::bucket bucket;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L68) **type_definition** `typedef typename Container::chain chain;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L71) **field_declaration** `Container* my_table;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L74) **field_declaration** `bucket* my_bucket;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L77) **field_declaration** `size_t my_array_index;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L80) **field_declaration** `size_t my_segment_index;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L83) **declaration** `bool operator==( const hash_map_iterator<C,T>& i, const hash_map_iterator<C,U>& j );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L86) **declaration** `bool operator!=( const hash_map_iterator<C,T>& i, const hash_map_iterator<C,U>& j );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L89) **declaration** `ptrdiff_t operator-( const hash_map_iterator<C,T>& i, const hash_map_iterator<C,U>& j );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L113) **declaration** `hash_map_iterator( const Container& table, size_t segment_index, size_t array_index=0 );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L125) **field_declaration** `hash_map_iterator& operator++();`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L136) **type_definition** `typedef ptrdiff_t difference_type;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L137) **type_definition** `typedef Value value_type;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L138) **type_definition** `typedef Value* pointer;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L139) **type_definition** `typedef Value& reference;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L140) **type_definition** `typedef std::forward_iterator_tag iterator_category;`
- [L177–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L177-L218) **class_specifier** `hash_map_range`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L179) **field_declaration** `Iterator my_begin;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L180) **field_declaration** `Iterator my_end;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L181) **field_declaration** `mutable Iterator my_midpoint;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L182) **field_declaration** `size_t my_grainsize;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L184) **field_declaration** `void set_midpoint() const;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L186) **type_definition** `typedef Value value_type;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L187) **type_definition** `typedef Value& reference;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L188) **type_definition** `typedef const Value& const_reference;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L189) **type_definition** `typedef Iterator iterator;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L190) **type_definition** `typedef ptrdiff_t difference_type;`
- [L243–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L243-L544) **class_specifier** `concurrent_hash_map`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L245) **class_specifier** `const_accessor`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L246) **class_specifier** `accessor`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L248) **type_definition** `typedef Key key_type;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L249) **type_definition** `typedef T mapped_type;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L250) **type_definition** `typedef std::pair<const Key,T> value_type;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L251) **type_definition** `typedef size_t size_type;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L252) **type_definition** `typedef ptrdiff_t difference_type;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L261) **type_definition** `typedef spin_rw_mutex bucket_mutex_t;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L262) **type_definition** `typedef spin_rw_mutex chain_mutex_t;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L263) **type_definition** `typedef spin_rw_mutex segment_mutex_t;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L266) **type_definition** `typedef size_t hashcode_t;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L268) **struct_specifier** `bucket`
- [L272–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L272-L279) **struct_specifier** `bucket`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L274) **field_declaration** `bucket* next;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L275) **field_declaration** `bucket_mutex_t mutex;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L276) **field_declaration** `value_type item;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L281) **struct_specifier** `chain`
- [L286–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L286-L293) **struct_specifier** `chain`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L291) **field_declaration** `chain_mutex_t mutex;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L292) **field_declaration** `bucket* bucket_list;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L295) **struct_specifier** `segment`
- [L301–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L301-L328) **struct_specifier** `segment`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L309) **field_declaration** `chain* my_array;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L334) **field_declaration** `HashCompare my_hash_compare;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L338) **field_declaration** `unsigned char n_segment_bits;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L341) **field_declaration** `size_t n_segment;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L343) **field_declaration** `segment* my_segment;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L365) **field_declaration** `void grow_segment( segment_mutex_t::scoped_lock& segment_lock, segment& s );`
- [L367–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L367-L371) **enum_specifier** `operation`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L368) **enumerator** `op_insert`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L369) **enumerator** `op_find`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L370) **enumerator** `op_remove`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L374) **field_declaration** `bool lookup( const_accessor* result, const Key& key, bool write, operation op );`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L385) **field_declaration** `void internal_copy( const concurrent_hash_map& source );`
- [L390–431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L390-L431) **class_specifier** `const_accessor`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L393) **field_declaration** `void operator=( const accessor& ) const;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L394) **declaration** `const_accessor( const accessor& );`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L397) **type_definition** `typedef const std::pair<const Key,T> value_type;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L429) **field_declaration** `bucket* my_bucket;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L430) **field_declaration** `bucket_mutex_t::scoped_lock my_lock;`
- [L434–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L434-L449) **class_specifier** `accessor`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L437) **type_definition** `typedef std::pair<const Key,T> value_type;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L452) **declaration** `concurrent_hash_map();`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L470) **field_declaration** `void clear();`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L473) **declaration** `~concurrent_hash_map();`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L512) **type_definition** `typedef internal::hash_map_iterator<concurrent_hash_map,value_type> iterator;`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L513) **type_definition** `typedef internal::hash_map_iterator<concurrent_hash_map,const value_type> const_iterator;`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L515) **type_definition** `typedef internal::hash_map_range<value_type,iterator> range_type;`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L516) **type_definition** `typedef internal::hash_map_range<const value_type,const_iterator> const_range_type;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L537) **field_declaration** `size_type size() const;`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L540) **field_declaration** `bool empty() const;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L29) `#ifndef __TBB_concurrent_hash_map_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L30) `#define __TBB_concurrent_hash_map_H`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L302) `#if TBB_DO_ASSERT`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L306) `#endif`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L572) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L574) `#else`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L576) `#endif`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L714) `#endif`

## Function list
- [L97–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L97-L109) `void advance_to_next_bucket()` → [`advance_to_next_bucket`](../../../../../symbols/67.md#sym-670331dc7963bfcd02910c29c5078c7c90fd40cc)
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L112) `hash_map_iterator()` → [`hash_map_iterator`](../../../../../symbols/b5.md#sym-b5aecdebbf072a62509c5038bed824cda058790d)
- [L114–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L114-L119) `hash_map_iterator( const hash_map_iterator<Container,const Value>& other ) : my_table(other.my_table), my_bucket(other.my_bucket), my_array_index(other.my_array_index), my_segment_index(other.my_segment_index)` → [`hash_map_iterator`](../../../../../symbols/b5.md#sym-b5aecdebbf072a62509c5038bed824cda058790d)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L120-L123) `Value& operator*() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L124) `Value* operator->() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L128-L132) `Value* operator++(int)` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L144–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L144-L155) `hash_map_iterator<Container,Value>::hash_map_iterator( const Container& table, size_t segment_index, size_t array_index ) : my_table(const_cast<Container*>(&table)), my_bucket(NULL), my_array_index(array_index), my_segment_index(segment_index)` → [`hash_map_iterator`](../../../../../symbols/b5.md#sym-b5aecdebbf072a62509c5038bed824cda058790d)
- [L158–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L158-L162) `hash_map_iterator<Container,Value>& hash_map_iterator<Container,Value>::operator++()` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L165–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L165-L167) `bool operator==( const hash_map_iterator<Container,T>& i, const hash_map_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L170–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L170-L172) `bool operator!=( const hash_map_iterator<Container,T>& i, const hash_map_iterator<Container,U>& j )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L193) `bool empty() const` → [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea)
- [L196–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L196-L198) `bool is_divisible() const` → [`is_divisible`](../../../../../symbols/43.md#sym-43b63d81c9aa8f96af28aa5ef5d431fe3b7c5d03)
- [L200–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L200-L207) `hash_map_range( hash_map_range& r, split ) : my_end(r.my_end), my_grainsize(r.my_grainsize)` → [`hash_map_range`](../../../../../symbols/1d.md#sym-1d8a53e2b14294e756028b2bd8414d6e134e0d33)
- [L208–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L208-L215) `hash_map_range( const Iterator& begin_, const Iterator& end_, size_t grainsize ) : my_begin(begin_), my_end(end_), my_grainsize(grainsize)` → [`hash_map_range`](../../../../../symbols/1d.md#sym-1d8a53e2b14294e756028b2bd8414d6e134e0d33)
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L216) `const Iterator& begin() const` → [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6)
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L217) `const Iterator& end() const` → [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f)
- [L221–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L221-L236) `void hash_map_range<Value,Iterator>::set_midpoint() const` → [`set_midpoint`](../../../../../symbols/7e.md#sym-7e1f400d123dc66aa9a3de5dbb81131bd7065f1a)
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L277) `bucket( const Key& key ) : item(key,T())` → [`bucket`](../../../../../symbols/82.md#sym-827b8276dd99a8a945b710d5e1f7ccb6d9c39b16)
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L278) `bucket( const Key& key, const T& t ) : item(key,t)` → [`bucket`](../../../../../symbols/82.md#sym-827b8276dd99a8a945b710d5e1f7ccb6d9c39b16)
- [L287–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L287-L290) `void push_front( bucket& b )` → [`push_front`](../../../../../symbols/74.md#sym-74452b670910ae7072a6dbe6c119d2de83795718)
- [L303–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L303-L305) `~segment()` → [`~segment`](../../../../../symbols/01.md#sym-019dce20f6e66cb42b52ea6f6a680a17ed1ed7ee)
- [L312–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L312-L314) `chain& get_chain( hashcode_t hashcode, size_t n_segment_bits )` → [`get_chain`](../../../../../symbols/c4.md#sym-c42ad233a24e59b9a117ee06f9794cf53ffb9c0b)
- [L319–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L319-L327) `void allocate_array( size_t new_size )` → [`allocate_array`](../../../../../symbols/41.md#sym-410d5deeb4a1120e43099932528b1e7a64d19eec)
- [L330–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L330-L332) `segment& get_segment( hashcode_t hashcode )` → [`get_segment`](../../../../../symbols/24.md#sym-2443e393696596c1dd9f0b37729d9479793c7fa6)
- [L345–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L345-L350) `bucket* search_list( const Key& key, chain& c )` → [`search_list`](../../../../../symbols/fe.md#sym-fef4be995bb6ae20f0730f65a2087f65937b46f2)
- [L352–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L352-L362) `bucket* remove_from_list( const Key& key, chain& c )` → [`remove_from_list`](../../../../../symbols/80.md#sym-80e7c8345fee2b825f0e06a29d9891f81d492174)
- [L377–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L377-L382) `void initialize()` → [`initialize`](../../../../../symbols/47.md#sym-4728f278b1371bfd6c3804c60f121bb5b72b9089)
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L400) `bool empty() const` → [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea)
- [L403–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L403-L408) `void release()` → [`release`](../../../../../symbols/01.md#sym-01f561ac4ab15d6a23a57976bba4dbcc423b9cbb)
- [L411–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L411-L414) `const value_type& operator*() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L417–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L417-L419) `const value_type* operator->() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L422) `const_accessor() : my_bucket(NULL)` → [`const_accessor`](../../../../../symbols/33.md#sym-33b2083717e79d6d4676731f3362b841100c2d50)
- [L425–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L425-L427) `~const_accessor()` → [`~const_accessor`](../../../../../symbols/09.md#sym-092bfab2af97b909a8e39bebcdd2706a668707f7)
- [L440–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L440-L443) `value_type& operator*() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L446–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L446-L448) `value_type* operator->() const` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L455–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L455-L458) `concurrent_hash_map( const concurrent_hash_map& table )` → [`concurrent_hash_map`](../../../../../symbols/c9.md#sym-c9e1294aebb04af7967d58a38d0d426e47838840)
- [L461–467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L461-L467) `concurrent_hash_map& operator=( const concurrent_hash_map& table )` → [`operator`](../../../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L481–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L481-L483) `bool find( const_accessor& result, const Key& key ) const` → [`find`](../../../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11)
- [L487–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L487-L489) `bool find( accessor& result, const Key& key )` → [`find`](../../../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11)
- [L493–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L493-L495) `bool insert( const_accessor& result, const Key& key )` → [`insert`](../../../../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b)
- [L499–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L499-L501) `bool insert( accessor& result, const Key& key )` → [`insert`](../../../../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b)
- [L505–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L505-L507) `bool erase( const Key& key )` → [`erase`](../../../../../symbols/f9.md#sym-f9423825bbdc0bb8f4adc5b2b82bf13d7b5a9d50)
- [L518–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L518-L520) `range_type range( size_type grainsize )` → [`range`](../../../../../symbols/4d.md#sym-4d55af37dbbb6a42088d917caa1ca25428ec42c9)
- [L522–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L522-L524) `const_range_type range( size_type grainsize ) const` → [`range`](../../../../../symbols/4d.md#sym-4d55af37dbbb6a42088d917caa1ca25428ec42c9)
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L529) `iterator begin()` → [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6)
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L530) `iterator end()` → [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f)
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L531) `const_iterator begin() const` → [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6)
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L532) `const_iterator end() const` → [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f)
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543) `size_type max_size() const` → [`max_size`](../../../../../symbols/05.md#sym-05e0d4e478aa9a8bf280df8eb594fe5e7c0fc211)
- [L547–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L547-L552) `typename concurrent_hash_map<Key,T,HashCompare>::size_type concurrent_hash_map<Key,T,HashCompare>::size() const` → [`size`](../../../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3)
- [L555–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L555-L560) `bool concurrent_hash_map<Key,T,HashCompare>::empty() const` → [`empty`](../../../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea)
- [L563–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L563-L637) `bool concurrent_hash_map<Key,T,HashCompare>::lookup( const_accessor* result, const Key& key, bool write, operation op )` → [`lookup`](../../../../../symbols/11.md#sym-11d843b5c5207a022c5c8b4c70595ef33cda833d)
- [L640–657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L640-L657) `void concurrent_hash_map<Key,T,HashCompare>::clear()` → [`clear`](../../../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99)
- [L660–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L660-L676) `void concurrent_hash_map<Key,T,HashCompare>::grow_segment( segment_mutex_t::scoped_lock& segment_lock, segment& s )` → [`grow_segment`](../../../../../symbols/78.md#sym-78d1ca2737bdcc1f8de1c4fa7e1a5a3deb78673d)
- [L679–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L679-L699) `void concurrent_hash_map<Key,T,HashCompare>::internal_copy( const concurrent_hash_map<Key,T,HashCompare>& source )` → [`internal_copy`](../../../../../symbols/23.md#sym-23d248886ca17ac3787d29f67e59eabdcb527008)
- [L702–704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L702-L704) `concurrent_hash_map<Key,T,HashCompare>::concurrent_hash_map()` → [`concurrent_hash_map`](../../../../../symbols/c9.md#sym-c9e1294aebb04af7967d58a38d0d426e47838840)
- [L707–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L707-L710) `concurrent_hash_map<Key,T,HashCompare>::~concurrent_hash_map()` → [`~concurrent_hash_map`](../../../../../symbols/9c.md#sym-9c501d4d4c68b76a77bf71f8b7cdb26144b1c6a3)

### advance_to_next_bucket — [L97–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L97-L109)

`void advance_to_next_bucket()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L98) **binary_expression** `my_array_index+1`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L98) **init_declarator** `i = my_array_index+1`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L99) **do_statement** `do`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L100) **binary_expression** `i<my_table->my_segment[my_segment_index].my_physical_size`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L100) **while_statement** `while( i<my_table->my_segment[my_segment_index].my_physical_size )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L101) **assignment_expression** `my_bucket = my_table->my_segment[my_segment_index].my_array[i].bucket_list`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L102) **goto_statement** `goto done;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L102) **if_statement** `if( my_bucket )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L103) **update_expression** `++i`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L105) **assignment_expression** `i = 0`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L106) **binary_expression** `++my_segment_index<my_table->n_segment`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L106) **update_expression** `++my_segment_index`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L108) **assignment_expression** `my_array_index = i`

### hash_map_iterator — [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L112)

`hash_map_iterator()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### hash_map_iterator — [L114–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L114-L119)

`hash_map_iterator( const hash_map_iterator<Container,const Value>& other ) : my_table(other.my_table), my_bucket(other.my_bucket), my_array_index(other.my_array_index), my_segment_index(other.my_segment_index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator* — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L120-L123)

`Value& operator*() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L121) **call_expression** `__TBB_ASSERT( my_bucket, "<string>" )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L122) **return_statement** `return my_bucket->item;`

### operator-> — [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L124)

`Value* operator->() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L124) **binary_expression** `&operator*()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L124) **return_statement** `return &operator*();`

### operator++ — [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L128-L132)

`Value* operator++(int)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L129) **binary_expression** `&operator*()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L129) **init_declarator** `* result = &operator*()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L131) **return_statement** `return result;`

### hash_map_iterator<Container,Value>::hash_map_iterator — [L144–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L144-L155)

`hash_map_iterator<Container,Value>::hash_map_iterator( const Container& table, size_t segment_index, size_t array_index ) : my_table(const_cast<Container*>(&table)), my_bucket(NULL), my_array_index(array_index), my_segment_index(segment_index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L145) **call_expression** `const_cast<Container*>(&table)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L150) **binary_expression** `segment_index<my_table->n_segment`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L150) **if_statement** `if( segment_index<my_table->n_segment )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L151) **init_declarator** `* first_chain = my_table->my_segment[segment_index].my_array`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L152) **assignment_expression** `my_bucket = first_chain ? first_chain[my_array_index].bucket_list : NULL`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L152) **conditional_expression** `first_chain ? first_chain[my_array_index].bucket_list : NULL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L153) **call_expression** `advance_to_next_bucket()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L153) **if_statement** `if( !my_bucket )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L153) **unary_expression** `!my_bucket`

### hash_map_iterator<Container,Value>::operator++ — [L158–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L158-L162)

`hash_map_iterator<Container,Value>& hash_map_iterator<Container,Value>::operator++()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L159) **assignment_expression** `my_bucket=my_bucket->next`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L160) **call_expression** `advance_to_next_bucket()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L160) **if_statement** `if( !my_bucket )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L160) **unary_expression** `!my_bucket`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L161) **return_statement** `return *this;`

### operator== — [L165–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L165-L167)

`bool operator==( const hash_map_iterator<Container,T>& i, const hash_map_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L166) **binary_expression** `i.my_bucket==j.my_bucket`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L166) **return_statement** `return i.my_bucket==j.my_bucket;`

### operator!= — [L170–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L170-L172)

`bool operator!=( const hash_map_iterator<Container,T>& i, const hash_map_iterator<Container,U>& j )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L171) **binary_expression** `i.my_bucket!=j.my_bucket`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L171) **return_statement** `return i.my_bucket!=j.my_bucket;`

### empty — [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L193)

`bool empty() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L193) **binary_expression** `my_begin==my_end`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L193) **return_statement** `return my_begin==my_end;`

### is_divisible — [L196–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L196-L198)

`bool is_divisible() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L197) **binary_expression** `my_midpoint!=my_end`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L197) **return_statement** `return my_midpoint!=my_end;`

### hash_map_range — [L200–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L200-L207)

`hash_map_range( hash_map_range& r, split ) : my_end(r.my_end), my_grainsize(r.my_grainsize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L204) **assignment_expression** `my_begin = r.my_midpoint`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L204) **assignment_expression** `r.my_end = my_begin = r.my_midpoint`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L205) **call_expression** `set_midpoint()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L206) **call_expression** `r.set_midpoint()`

### hash_map_range — [L208–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L208-L215)

`hash_map_range( const Iterator& begin_, const Iterator& end_, size_t grainsize ) : my_begin(begin_), my_end(end_), my_grainsize(grainsize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L213) **call_expression** `set_midpoint()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L214) **binary_expression** `grainsize>0`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L214) **call_expression** `__TBB_ASSERT( grainsize>0, "<string>" )`

### begin — [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L216)

`const Iterator& begin() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L216) **return_statement** `return my_begin;`

### end — [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L217)

`const Iterator& end() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L217) **return_statement** `return my_end;`

### hash_map_range<Value,Iterator>::set_midpoint — [L221–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L221-L236)

`void hash_map_range<Value,Iterator>::set_midpoint() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L222) **binary_expression** `my_end.my_segment_index-my_begin.my_segment_index`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L222) **init_declarator** `n = my_end.my_segment_index-my_begin.my_segment_index`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L223) **binary_expression** `my_end.my_array_index>0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L223) **binary_expression** `n==1`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L223) **binary_expression** `n==1 && my_end.my_array_index>0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L223) **binary_expression** `n>1`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L223) **binary_expression** `n>1 \|\| (n==1 && my_end.my_array_index>0)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L223) **if_statement** `if( n>1 \|\| (n==1 && my_end.my_array_index>0) )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L225) **assignment_expression** `my_midpoint = Iterator(*my_begin.my_table,(my_end.my_segment_index+my_begin.my_segment_index)/2u)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L225) **binary_expression** `(my_end.my_segment_index+my_begin.my_segment_index)/2u`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L225) **binary_expression** `my_end.my_segment_index+my_begin.my_segment_index`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L225) **call_expression** `Iterator(*my_begin.my_table,(my_end.my_segment_index+my_begin.my_segment_index)/2u)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L228) **binary_expression** `my_end.my_array_index-my_begin.my_array_index`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L228) **init_declarator** `m = my_end.my_array_index-my_begin.my_array_index`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L229) **binary_expression** `m>my_grainsize`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L229) **if_statement** `if( m>my_grainsize )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L230) **assignment_expression** `my_midpoint = Iterator(*my_begin.my_table,my_begin.my_segment_index,m/2u)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L230) **binary_expression** `m/2u`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L230) **call_expression** `Iterator(*my_begin.my_table,my_begin.my_segment_index,m/2u)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L232) **assignment_expression** `my_midpoint = my_end`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L235) **binary_expression** `my_midpoint.my_segment_index<=my_begin.my_table->n_segment`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L235) **call_expression** `__TBB_ASSERT( my_midpoint.my_segment_index<=my_begin.my_table->n_segment, NULL )`

### bucket — [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L277)

`bucket( const Key& key ) : item(key,T())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L277) **call_expression** `T()`

### bucket — [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L278)

`bucket( const Key& key, const T& t ) : item(key,t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### push_front — [L287–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L287-L290)

`void push_front( bucket& b )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L288) **assignment_expression** `b.next = bucket_list`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L289) **assignment_expression** `bucket_list = &b`

### ~segment — [L303–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L303-L305)

`~segment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L304) **call_expression** `__TBB_ASSERT( !my_array, "<string>" )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L304) **unary_expression** `!my_array`

### get_chain — [L312–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L312-L314)

`chain& get_chain( hashcode_t hashcode, size_t n_segment_bits )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L313) **binary_expression** `(hashcode>>n_segment_bits)&(my_physical_size-1)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L313) **binary_expression** `hashcode>>n_segment_bits`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L313) **binary_expression** `my_physical_size-1`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L313) **return_statement** `return my_array[(hashcode>>n_segment_bits)&(my_physical_size-1)];`

### allocate_array — [L319–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L319-L327)

`void allocate_array( size_t new_size )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L320) **binary_expression** `(internal::NFS_GetLineSize()+sizeof(chain)-1)/sizeof(chain)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L320) **binary_expression** `internal::NFS_GetLineSize()+sizeof(chain)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L320) **binary_expression** `internal::NFS_GetLineSize()+sizeof(chain)-1`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L320) **call_expression** `internal::NFS_GetLineSize()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L320) **init_declarator** `n=(internal::NFS_GetLineSize()+sizeof(chain)-1)/sizeof(chain)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L320) **sizeof_expression** `sizeof(chain)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L321) **binary_expression** `(n&(n-1))==0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L321) **binary_expression** `n&(n-1)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L321) **binary_expression** `n-1`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L321) **call_expression** `__TBB_ASSERT((n&(n-1))==0, NULL)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L322) **assignment_expression** `n<<=1`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L322) **binary_expression** `n<new_size`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L322) **while_statement** `while( n<new_size )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L323) **call_expression** `cache_aligned_allocator<chain>()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L323) **call_expression** `cache_aligned_allocator<chain>().allocate( n )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L323) **init_declarator** `* array = cache_aligned_allocator<chain>().allocate( n )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L324) **binary_expression** `n*sizeof(chain)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L324) **call_expression** `memset( array, 0, n*sizeof(chain) )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L324) **sizeof_expression** `sizeof(chain)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L325) **assignment_expression** `my_array = array`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L326) **assignment_expression** `my_physical_size = n`

### get_segment — [L330–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L330-L332)

`segment& get_segment( hashcode_t hashcode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L331) **binary_expression** `hashcode&n_segment-1`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L331) **binary_expression** `n_segment-1`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L331) **return_statement** `return my_segment[hashcode&n_segment-1];`

### search_list — [L345–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L345-L350)

`bucket* search_list( const Key& key, chain& c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L346) **init_declarator** `* b = c.bucket_list`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L347) **binary_expression** `b&& !my_hash_compare.equal(key,b->item.first)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L347) **call_expression** `my_hash_compare.equal(key,b->item.first)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L347) **unary_expression** `!my_hash_compare.equal(key,b->item.first)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L347) **while_statement** `while( b&& !my_hash_compare.equal(key,b->item.first) )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L348) **assignment_expression** `b=b->next`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L349) **return_statement** `return b;`

### remove_from_list — [L352–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L352-L362)

`bucket* remove_from_list( const Key& key, chain& c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L353) **init_declarator** `** p = &c.bucket_list`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L354) **init_declarator** `* b=*p`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L355) **binary_expression** `b && !my_hash_compare.equal(key,b->item.first )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L355) **call_expression** `my_hash_compare.equal(key,b->item.first )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L355) **unary_expression** `!my_hash_compare.equal(key,b->item.first )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L355) **while_statement** `while( b && !my_hash_compare.equal(key,b->item.first ) )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L356) **assignment_expression** `p = &b->next`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L357) **assignment_expression** `b= *p`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L359) **if_statement** `if( b )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L360) **assignment_expression** `*p = b->next`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L361) **return_statement** `return b;`

### initialize — [L377–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L377-L382)

`void initialize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L378) **assignment_expression** `n_segment_bits = 6`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L379) **assignment_expression** `n_segment = size_t(1)<<n_segment_bits`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L379) **binary_expression** `size_t(1)<<n_segment_bits`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L379) **call_expression** `size_t(1)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L380) **assignment_expression** `my_segment = cache_aligned_allocator<segment>().allocate(n_segment)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L380) **call_expression** `cache_aligned_allocator<segment>()`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L380) **call_expression** `cache_aligned_allocator<segment>().allocate(n_segment)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L381) **binary_expression** `sizeof(segment)*n_segment`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L381) **call_expression** `memset( my_segment, 0, sizeof(segment)*n_segment )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L381) **sizeof_expression** `sizeof(segment)`

### empty — [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L400)

`bool empty() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L400) **return_statement** `return !my_bucket;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L400) **unary_expression** `!my_bucket`

### release — [L403–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L403-L408)

`void release()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L404) **if_statement** `if( my_bucket )`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L405) **call_expression** `my_lock.release()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L406) **assignment_expression** `my_bucket = NULL`

### operator* — [L411–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L411-L414)

`const value_type& operator*() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L412) **call_expression** `__TBB_ASSERT( my_bucket, "<string>" )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L413) **return_statement** `return my_bucket->item;`

### operator-> — [L417–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L417-L419)

`const value_type* operator->() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L418) **binary_expression** `&operator*()`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L418) **return_statement** `return &operator*();`

### const_accessor — [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L422)

`const_accessor() : my_bucket(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~const_accessor — [L425–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L425-L427)

`~const_accessor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L426) **assignment_expression** `my_bucket = NULL`

### operator* — [L440–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L440-L443)

`value_type& operator*() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L441) **call_expression** `__TBB_ASSERT( this->my_bucket, "<string>" )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L442) **return_statement** `return this->my_bucket->item;`

### operator-> — [L446–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L446-L448)

`value_type* operator->() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L447) **binary_expression** `&operator*()`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L447) **return_statement** `return &operator*();`

### concurrent_hash_map — [L455–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L455-L458)

`concurrent_hash_map( const concurrent_hash_map& table )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L456) **call_expression** `initialize()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L457) **call_expression** `internal_copy(table)`

### operator= — [L461–467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L461-L467)

`concurrent_hash_map& operator=( const concurrent_hash_map& table )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L462) **binary_expression** `this!=&table`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L462) **if_statement** `if( this!=&table )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L463) **call_expression** `clear()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L464) **call_expression** `internal_copy(table)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L466) **return_statement** `return *this;`

### find — [L481–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L481-L483)

`bool find( const_accessor& result, const Key& key ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L482) **call_expression** `const_cast<concurrent_hash_map*>(this)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L482) **call_expression** `const_cast<concurrent_hash_map*>(this)->lookup(&result,key,/*write=*/false,op_find)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L482) **return_statement** `return const_cast<concurrent_hash_map*>(this)->lookup(&result,key,/*write=*/false,op_find);`

### find — [L487–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L487-L489)

`bool find( accessor& result, const Key& key )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L488) **call_expression** `lookup(&result,key,/*write=*/true,op_find)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L488) **return_statement** `return lookup(&result,key,/*write=*/true,op_find);`

### insert — [L493–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L493-L495)

`bool insert( const_accessor& result, const Key& key )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L494) **call_expression** `lookup(&result,key,/*write=*/false,op_insert)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L494) **return_statement** `return lookup(&result,key,/*write=*/false,op_insert);`

### insert — [L499–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L499-L501)

`bool insert( accessor& result, const Key& key )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L500) **call_expression** `lookup(&result,key,/*write=*/true,op_insert)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L500) **return_statement** `return lookup(&result,key,/*write=*/true,op_insert);`

### erase — [L505–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L505-L507)

`bool erase( const Key& key )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L506) **call_expression** `lookup(NULL,key,/*write=*/true,op_remove)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L506) **return_statement** `return lookup(NULL,key,/*write=*/true,op_remove);`

### range — [L518–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L518-L520)

`range_type range( size_type grainsize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L519) **call_expression** `begin()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L519) **call_expression** `end()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L519) **call_expression** `range_type( begin(), end(), grainsize )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L519) **return_statement** `return range_type( begin(), end(), grainsize );`

### range — [L522–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L522-L524)

`const_range_type range( size_type grainsize ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L523) **call_expression** `begin()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L523) **call_expression** `const_range_type( begin(), end(), grainsize )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L523) **call_expression** `end()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L523) **return_statement** `return const_range_type( begin(), end(), grainsize );`

### begin — [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L529)

`iterator begin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L529) **call_expression** `iterator(*this,0)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L529) **return_statement** `return iterator(*this,0);`

### end — [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L530)

`iterator end()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L530) **call_expression** `iterator(*this,n_segment)`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L530) **return_statement** `return iterator(*this,n_segment);`

### begin — [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L531)

`const_iterator begin() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L531) **call_expression** `const_iterator(*this,0)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L531) **return_statement** `return const_iterator(*this,0);`

### end — [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L532)

`const_iterator end() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L532) **call_expression** `const_iterator(*this,n_segment)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L532) **return_statement** `return const_iterator(*this,n_segment);`

### max_size — [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543)

`size_type max_size() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543) **binary_expression** `(~size_type(0))/sizeof(bucket)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543) **call_expression** `size_type(0)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543) **return_statement** `return (~size_type(0))/sizeof(bucket);`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543) **sizeof_expression** `sizeof(bucket)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543) **unary_expression** `~size_type(0)`

### concurrent_hash_map<Key,T,HashCompare>::size — [L547–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L547-L552)

`typename concurrent_hash_map<Key,T,HashCompare>::size_type concurrent_hash_map<Key,T,HashCompare>::size() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L548) **init_declarator** `result = 0`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L549) **binary_expression** `k<n_segment`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L549) **for_statement** `for( size_t k=0; k<n_segment; ++k )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L549) **init_declarator** `k=0`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L549) **update_expression** `++k`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L550) **assignment_expression** `result += my_segment[k].my_logical_size`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L551) **return_statement** `return result;`

### concurrent_hash_map<Key,T,HashCompare>::empty — [L555–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L555-L560)

`bool concurrent_hash_map<Key,T,HashCompare>::empty() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L556) **binary_expression** `k<n_segment`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L556) **for_statement** `for( size_t k=0; k<n_segment; ++k )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L556) **init_declarator** `k=0`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L556) **update_expression** `++k`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L557) **if_statement** `if( my_segment[k].my_logical_size )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L558) **return_statement** `return false;`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L559) **return_statement** `return true;`

### concurrent_hash_map<Key,T,HashCompare>::lookup — [L563–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L563-L637)

`bool concurrent_hash_map<Key,T,HashCompare>::lookup( const_accessor* result, const Key& key, bool write, operation op )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L564) **binary_expression** `result && result->my_bucket`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L564) **if_statement** `if( result && result->my_bucket )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L565) **call_expression** `result->release()`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L566) **call_expression** `my_hash_compare.hash( key )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L566) **init_declarator** `h = my_hash_compare.hash( key )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L567) **init_declarator** `* b = NULL`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L568) **init_declarator** `* b_temp = NULL`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L569) **init_declarator** `return_value = false`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L571) **call_expression** `get_segment(h)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L571) **init_declarator** `& s = get_segment(h)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L572) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L573) **binary_expression** `op==op_insert`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L573) **binary_expression** `op==op_insert && s.internal_grow_predicate()`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L573) **call_expression** `s.internal_grow_predicate()`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L573) **init_declarator** `grow = op==op_insert && s.internal_grow_predicate()`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L575) **binary_expression** `op==op_insert`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L575) **binary_expression** `op==op_insert && s.my_logical_size >= s.my_physical_size`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L575) **binary_expression** `s.my_logical_size >= s.my_physical_size`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L575) **init_declarator** `grow = op==op_insert && s.my_logical_size >= s.my_physical_size`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L577) **init_declarator** `segment_lock( s.my_mutex, /*write=*/grow )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L578) **if_statement** `if( grow )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L580) **call_expression** `grow_segment(segment_lock,s)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L583) **if_statement** `if( !s.my_array )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L583) **unary_expression** `!s.my_array`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L584) **binary_expression** `op!=op_insert`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L584) **call_expression** `__TBB_ASSERT( op!=op_insert, NULL )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L585) **goto_statement** `goto done;`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L587) **binary_expression** `(s.my_physical_size&s.my_physical_size-1)==0`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L587) **binary_expression** `s.my_physical_size&s.my_physical_size-1`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L587) **binary_expression** `s.my_physical_size-1`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L587) **call_expression** `__TBB_ASSERT( (s.my_physical_size&s.my_physical_size-1)==0, NULL )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L588) **call_expression** `s.get_chain(h,n_segment_bits)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L588) **init_declarator** `& c = s.get_chain(h,n_segment_bits)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L589) **init_declarator** `chain_lock( c.mutex, /*write=*/false )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L590) **assignment_expression** `b = search_list(key,c)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L590) **call_expression** `search_list(key,c)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L591) **if_statement** `if( b )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L592) **binary_expression** `op==op_find`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L592) **if_statement** `if( op==op_find )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L593) **assignment_expression** `return_value = true`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L594) **binary_expression** `op==op_remove`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L594) **if_statement** `if( op==op_remove )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L595) **assignment_expression** `return_value = true`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L596) **call_expression** `chain_lock.upgrade_to_writer()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L597) **init_declarator** `item_lock( b->mutex, true )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L598) **assignment_expression** `b_temp = remove_from_list(key,c)`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L598) **call_expression** `remove_from_list(key,c)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L599) **update_expression** `--s.my_logical_size`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L600) **goto_statement** `goto delete_temp;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L603) **binary_expression** `op==op_insert`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L603) **if_statement** `if( op==op_insert )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L605) **assignment_expression** `b_temp = new bucket(key)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L605) **new_expression** `new bucket(key)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L607) **call_expression** `chain_lock.upgrade_to_writer()`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L607) **if_statement** `if( !chain_lock.upgrade_to_writer() )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L607) **unary_expression** `!chain_lock.upgrade_to_writer()`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L609) **assignment_expression** `b = search_list(key,c)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L609) **call_expression** `search_list(key,c)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L611) **if_statement** `if( !b )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L611) **unary_expression** `!b`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L612) **assignment_expression** `return_value = true`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L613) **assignment_expression** `b = b_temp`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L614) **assignment_expression** `b_temp = NULL`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L615) **call_expression** `c.push_front( *b )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L616) **update_expression** `++s.my_logical_size`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L620) **if_statement** `if( b )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L621) **call_expression** `result->my_lock.acquire(b->mutex,write)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L622) **assignment_expression** `result->my_bucket = b`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L627) **if_statement** `if( b_temp )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L631) **init_declarator** `item_lock( b_temp->mutex, /*write=*/true )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L633) **delete_expression** `delete b_temp`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L636) **return_statement** `return return_value;`

### concurrent_hash_map<Key,T,HashCompare>::clear — [L640–657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L640-L657)

`void concurrent_hash_map<Key,T,HashCompare>::clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L641) **binary_expression** `i<n_segment`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L641) **for_statement** `for( size_t i=0; i<n_segment; ++i )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L641) **init_declarator** `i=0`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L641) **update_expression** `++i`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L642) **init_declarator** `& s = my_segment[i]`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L643) **if_statement** `if( chain* array = s.my_array )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L644) **init_declarator** `n = s.my_physical_size`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L645) **assignment_expression** `s.my_array = NULL`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L646) **assignment_expression** `s.my_physical_size = 0`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L647) **assignment_expression** `s.my_logical_size = 0`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L648) **binary_expression** `j<n`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L648) **for_statement** `for( size_t j=0; j<n; ++j )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L648) **init_declarator** `j=0`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L648) **update_expression** `++j`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L649) **while_statement** `while( bucket* b = array[j].bucket_list )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L650) **assignment_expression** `array[j].bucket_list = b->next`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L651) **delete_expression** `delete b`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L654) **call_expression** `cache_aligned_allocator<chain>()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L654) **call_expression** `cache_aligned_allocator<chain>().deallocate( array, n )`

### concurrent_hash_map<Key,T,HashCompare>::grow_segment — [L660–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L660-L676)

`void concurrent_hash_map<Key,T,HashCompare>::grow_segment( segment_mutex_t::scoped_lock& segment_lock, segment& s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L662) **binary_expression** `s.my_logical_size >= s.my_physical_size`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L662) **if_statement** `if( s.my_logical_size >= s.my_physical_size )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L663) **init_declarator** `* old_array = s.my_array`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L664) **init_declarator** `old_size = s.my_physical_size`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L665) **call_expression** `s.allocate_array( s.my_logical_size )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L666) **binary_expression** `k<old_size`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L666) **for_statement** `for( size_t k=0; k<old_size; ++k )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L666) **init_declarator** `k=0`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L666) **update_expression** `++k`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L667) **while_statement** `while( bucket* b = old_array[k].bucket_list )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L668) **assignment_expression** `old_array[k].bucket_list = b->next`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L669) **call_expression** `my_hash_compare.hash( b->item.first )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L669) **init_declarator** `h = my_hash_compare.hash( b->item.first )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L670) **binary_expression** `&get_segment(h)==&s`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L670) **call_expression** `__TBB_ASSERT( &get_segment(h)==&s, "<string>" )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L670) **call_expression** `get_segment(h)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L671) **call_expression** `s.get_chain(h,n_segment_bits)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L671) **call_expression** `s.get_chain(h,n_segment_bits).push_front(*b)`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L673) **call_expression** `cache_aligned_allocator<chain>()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L673) **call_expression** `cache_aligned_allocator<chain>().deallocate( old_array, old_size )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L675) **call_expression** `segment_lock.downgrade_to_reader()`

### concurrent_hash_map<Key,T,HashCompare>::internal_copy — [L679–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L679-L699)

`void concurrent_hash_map<Key,T,HashCompare>::internal_copy( const concurrent_hash_map<Key,T,HashCompare>& source )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L680) **binary_expression** `n_segment==source.n_segment`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L680) **call_expression** `__TBB_ASSERT( n_segment==source.n_segment, NULL )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L681) **binary_expression** `i<n_segment`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L681) **for_statement** `for( size_t i=0; i<n_segment; ++i )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L681) **init_declarator** `i=0`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L681) **update_expression** `++i`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L682) **init_declarator** `& s = source.my_segment[i]`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L683) **call_expression** `__TBB_ASSERT( !my_segment[i].my_array, "<string>" )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L683) **unary_expression** `!my_segment[i].my_array`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L684) **if_statement** `if( s.my_logical_size )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L685) **init_declarator** `& d = my_segment[i]`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L686) **assignment_expression** `d.my_logical_size = s.my_logical_size`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L687) **call_expression** `d.allocate_array( s.my_logical_size )`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L688) **init_declarator** `s_size = s.my_physical_size`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L689) **init_declarator** `* s_array = s.my_array`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L690) **binary_expression** `k<s_size`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L690) **for_statement** `for( size_t k=0; k<s_size; ++k )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L690) **init_declarator** `k=0`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L690) **update_expression** `++k`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L691) **assignment_expression** `b=b->next`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L691) **for_statement** `for( bucket* b = s_array[k].bucket_list; b; b=b->next )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L691) **init_declarator** `* b = s_array[k].bucket_list`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L692) **call_expression** `my_hash_compare.hash( b->item.first )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L692) **init_declarator** `h = my_hash_compare.hash( b->item.first )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L693) **binary_expression** `&get_segment(h)==&d`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L693) **call_expression** `__TBB_ASSERT( &get_segment(h)==&d, "<string>" )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L693) **call_expression** `get_segment(h)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L694) **init_declarator** `* b_new = new bucket(b->item.first,b->item.second)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L694) **new_expression** `new bucket(b->item.first,b->item.second)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L695) **call_expression** `d.get_chain(h,n_segment_bits)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L695) **call_expression** `d.get_chain(h,n_segment_bits).push_front(*b_new)`

### concurrent_hash_map<Key,T,HashCompare>::concurrent_hash_map — [L702–704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L702-L704)

`concurrent_hash_map<Key,T,HashCompare>::concurrent_hash_map()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L703) **call_expression** `initialize()`

### concurrent_hash_map<Key,T,HashCompare>::~concurrent_hash_map — [L707–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L707-L710)

`concurrent_hash_map<Key,T,HashCompare>::~concurrent_hash_map()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L708) **call_expression** `clear()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L709) **call_expression** `cache_aligned_allocator<segment>()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L709) **call_expression** `cache_aligned_allocator<segment>().deallocate( my_segment, n_segment )`

## Call-name cross-reference candidates
- [`Iterator`](../../../../../symbols/ba.md#sym-bae8809b2429231a50c28ba87cecc038aac88855): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L225), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L230)
- [`NFS_GetLineSize`](../../../../../symbols/67.md#sym-6726ee5fa397d0fb33c28ac19eb757c34d18590c): [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L320)
- [`T`](../../../../../symbols/c2.md#sym-c2c53d66948214258a26ca9ca845d7ac0c17f8e7): [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L277)
- [`__TBB_ASSERT`](../../../../../symbols/3d.md#sym-3d3b0f9b5228c41bb95c45d54533dded6af19ec1): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L121), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L214), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L235), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L304), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L321), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L412), [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L441), [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L584), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L587), [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L670), [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L680), [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L683), [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L693)
- [`acquire`](../../../../../symbols/65.md#sym-657d3c7714fb8d9f2df8c78e78ad719e4d4dbe43): [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L621)
- [`advance_to_next_bucket`](../../../../../symbols/67.md#sym-670331dc7963bfcd02910c29c5078c7c90fd40cc): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L153), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L160)
- [`allocate`](../../../../../symbols/7a.md#sym-7a81a830c9c574c6b04f98079cd737902e095291): [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L323), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L380)
- [`allocate_array`](../../../../../symbols/41.md#sym-410d5deeb4a1120e43099932528b1e7a64d19eec): [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L665), [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L687)
- [`begin`](../../../../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L519), [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L523)
- [`cache_aligned_allocator`](../../../../../symbols/90.md#sym-907189569bd237a5301e9d702de9beb9797b57d5): [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L323), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L380), [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L654), [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L673), [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L709)
- [`clear`](../../../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L463), [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L708)
- [`const_cast`](../../../../../symbols/c9.md#sym-c992a27fcc00c9d6c47c7afbc1911afa2690b9f1): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L145), [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L482)
- [`const_iterator`](../../../../../symbols/b5.md#sym-b5a4ecc238c4fdfb894a830836f2d82c2d502779): [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L531), [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L532)
- [`const_range_type`](../../../../../symbols/a0.md#sym-a0c5c6d2255794d3dda4c62a3a8b1d3f680df7b0): [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L523)
- [`deallocate`](../../../../../symbols/92.md#sym-92d6d2ba853c8b8950fa67f24450704e95fe6349): [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L654), [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L673), [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L709)
- [`downgrade_to_reader`](../../../../../symbols/74.md#sym-741c927526b9c5868834e34a98805740ad77088b): [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L675)
- [`end`](../../../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L519), [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L523)
- [`equal`](../../../../../symbols/f5.md#sym-f57b2d312d9efe8fe993c8eb1f3e19d41ad04030): [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L347), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L355)
- [`get_chain`](../../../../../symbols/c4.md#sym-c42ad233a24e59b9a117ee06f9794cf53ffb9c0b): [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L588), [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L671), [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L695)
- [`get_segment`](../../../../../symbols/24.md#sym-2443e393696596c1dd9f0b37729d9479793c7fa6): [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L571), [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L670), [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L693)
- [`grow_segment`](../../../../../symbols/78.md#sym-78d1ca2737bdcc1f8de1c4fa7e1a5a3deb78673d): [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L580)
- [`hash`](../../../../../symbols/23.md#sym-2346ad27d7568ba9896f1b7da6b5991251debdf2): [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L566), [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L669), [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L692)
- [`initialize`](../../../../../symbols/47.md#sym-4728f278b1371bfd6c3804c60f121bb5b72b9089): [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L456), [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L703)
- [`internal_copy`](../../../../../symbols/23.md#sym-23d248886ca17ac3787d29f67e59eabdcb527008): [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L457), [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L464)
- [`internal_grow_predicate`](../../../../../symbols/ac.md#sym-ac97b11b63ffebe41f82fce4136964c01d823715): [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L573)
- [`iterator`](../../../../../symbols/be.md#sym-bef4aaaa11015ef79d88f3701f4c69ad690eb4c7): [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L529), [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L530)
- [`lookup`](../../../../../symbols/11.md#sym-11d843b5c5207a022c5c8b4c70595ef33cda833d): [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L482), [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L488), [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L494), [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L500), [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L506)
- [`memset`](../../../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L324), [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L381)
- [`push_front`](../../../../../symbols/74.md#sym-74452b670910ae7072a6dbe6c119d2de83795718): [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L615), [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L671), [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L695)
- [`range_type`](../../../../../symbols/c8.md#sym-c86fc3d0c349605fe8229b68b283ccf193776a7e): [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L519)
- [`release`](../../../../../symbols/01.md#sym-01f561ac4ab15d6a23a57976bba4dbcc423b9cbb): [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L405), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L565)
- [`remove_from_list`](../../../../../symbols/80.md#sym-80e7c8345fee2b825f0e06a29d9891f81d492174): [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L598)
- [`search_list`](../../../../../symbols/fe.md#sym-fef4be995bb6ae20f0730f65a2087f65937b46f2): [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L590), [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L609)
- [`set_midpoint`](../../../../../symbols/7e.md#sym-7e1f400d123dc66aa9a3de5dbb81131bd7065f1a): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L205), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L206), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L213)
- [`size_t`](../../../../../symbols/14.md#sym-1470d06edb2dd960d7ab186213477f79df7bb92d): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L379)
- [`size_type`](../../../../../symbols/62.md#sym-6271a02cfbb8c1bccf31f0da6289f33fc296e102): [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L543)
- [`upgrade_to_writer`](../../../../../symbols/d8.md#sym-d86cb4e76a7e5e7499a7941d751235cafc18acdd): [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L596), [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L607)

## Lexical fallback (review macro or parser coverage)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L71) `Container* my_table;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L74) `bucket* my_bucket;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L83) `friend bool operator==( const hash_map_iterator<C,T>& i, const hash_map_iterator<C,U>& j );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L86) `friend bool operator!=( const hash_map_iterator<C,T>& i, const hash_map_iterator<C,U>& j );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L89) `friend ptrdiff_t operator-( const hash_map_iterator<C,T>& i, const hash_map_iterator<C,U>& j );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L120) `Value& operator*() const {`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L125) `hash_map_iterator& operator++();`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L128) `Value* operator++(int) {`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L130) `operator++();`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L138) `typedef Value* pointer;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L158) `hash_map_iterator<Container,Value>& hash_map_iterator<Container,Value>::operator++() {`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L165) `bool operator==( const hash_map_iterator<Container,T>& i, const hash_map_iterator<Container,U>& j ) {`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L170) `bool operator!=( const hash_map_iterator<Container,T>& i, const hash_map_iterator<Container,U>& j ) {`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L226) `} else {`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L231) `} else {`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L274) `bucket* next;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L292) `bucket* bucket_list;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L309) `chain* my_array;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L343) `segment* my_segment;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L345) `bucket* search_list( const Key& key, chain& c ) {`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L352) `bucket* remove_from_list( const Key& key, chain& c ) {`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L374) `bool lookup( const_accessor* result, const Key& key, bool write, operation op );`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L411) `const value_type& operator*() const {`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L417) `const value_type* operator->() const {`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L429) `bucket* my_bucket;`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L440) `value_type& operator*() const {`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L446) `value_type* operator->() const {`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L563) `bool concurrent_hash_map<Key,T,HashCompare>::lookup( const_accessor* result, const Key& key, bool write, operation op ) {`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L602) `} else {`

## Parser issue locations
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L124) identifier
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L129) identifier
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L130) ERROR
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L418) identifier
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/concurrent_hash_map.h#L447) identifier
