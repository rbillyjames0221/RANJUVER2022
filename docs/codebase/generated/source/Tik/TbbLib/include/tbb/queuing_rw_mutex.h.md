# RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h

Source: [RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h)

- Encoding: `utf-8-sig`; lines: 164
- Parsed function definitions: 6; syntax errors: 2
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L31) `cstring` — external/unresolved
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L33) `atomic.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/atomic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/atomic.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L30-L31) **preproc_def** `#define __TBB_queuing_rw_mutex_H`
- [L41–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L41-L160) **class_specifier** `queuing_rw_mutex`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L55) **class_specifier** `scoped_lock`
- [L61–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L61-L154) **class_specifier** `scoped_lock`
- [L63–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L63-L78) **enum_specifier** `state_t`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L64) **enumerator** `STATE_NONE = 0`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L65) **enumerator** `STATE_WRITER = 1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L66) **enumerator** `STATE_READER = 1<<1`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L67) **enumerator** `STATE_READER_UNBLOCKNEXT = 1<<2`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L68) **enumerator** `STATE_COMBINED_WAITINGREADER = STATE_READER \| STATE_READER_UNBLOCKNEXT`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L69) **enumerator** `STATE_ACTIVEREADER = 1<<3`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L70) **enumerator** `STATE_COMBINED_READER = STATE_COMBINED_WAITINGREADER \| STATE_ACTIVEREADER`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L71) **enumerator** `STATE_UPGRADE_REQUESTED = 1<<4`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L72) **enumerator** `STATE_UPGRADE_WAITING = 1<<5`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L73) **enumerator** `STATE_UPGRADE_LOSER = 1<<6`
- [L74–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L74-L75) **enumerator** `STATE_COMBINED_UPGRADING = STATE_UPGRADE_WAITING \| STATE_UPGRADE_LOSER #if TBB_DO_ASSERT`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L76) **enumerator** `STATE_INVALID`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L107) **field_declaration** `void acquire( queuing_rw_mutex& m, bool write=true );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L110) **field_declaration** `bool try_acquire( queuing_rw_mutex& m, bool write=true );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L113) **field_declaration** `void release();`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L117) **field_declaration** `bool upgrade_to_writer();`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L120) **field_declaration** `bool downgrade_to_reader();`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L124) **field_declaration** `queuing_rw_mutex* mutex;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L127) **field_declaration** `scoped_lock * prev, * next;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L130) **field_declaration** `atomic<unsigned char> state;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L134) **field_declaration** `unsigned char going;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L137) **field_declaration** `unsigned char internal_lock;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L140) **field_declaration** `void acquire_internal_lock();`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L144) **field_declaration** `bool try_acquire_internal_lock();`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L147) **field_declaration** `void release_internal_lock();`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L150) **field_declaration** `void wait_for_release_of_internal_lock();`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L153) **field_declaration** `void unblock_or_wait_on_internal_lock( uintptr_t );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L158) **field_declaration** `atomic<scoped_lock*> q_tail;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L29) `#ifndef __TBB_queuing_rw_mutex_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L30) `#define __TBB_queuing_rw_mutex_H`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L50) `#if TBB_DO_ASSERT`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L52) `#endif`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L75) `#if TBB_DO_ASSERT`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L77) `#endif`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L83) `#if TBB_DO_ASSERT`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L87) `#endif`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L164) `#endif`

## Function list
- [L44–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L44-L46) `queuing_rw_mutex()` → [`queuing_rw_mutex`](../../../../../symbols/7f.md#sym-7fb37e7d370910e65e286aa69e290fd1327e9c5b)
- [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L49-L53) `~queuing_rw_mutex()` → [`~queuing_rw_mutex`](../../../../../symbols/8b.md#sym-8b159ad7cb44cc2feb84bab69676de2540128e45)
- [L81–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L81-L88) `void initialize()` → [`initialize`](../../../../../symbols/47.md#sym-4728f278b1371bfd6c3804c60f121bb5b72b9089)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L92) `scoped_lock()` → [`scoped_lock`](../../../../../symbols/38.md#sym-38a4838dacaaab1e40932eb4558fddc15189574c)
- [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L96-L99) `scoped_lock( queuing_rw_mutex& m, bool write=true )` → [`scoped_lock`](../../../../../symbols/38.md#sym-38a4838dacaaab1e40932eb4558fddc15189574c)
- [L102–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L102-L104) `~scoped_lock()` → [`~scoped_lock`](../../../../../symbols/b0.md#sym-b01e6078ba51e70e0fd0f4488eade50ef6457e29)

### queuing_rw_mutex — [L44–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L44-L46)

`queuing_rw_mutex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L45) **assignment_expression** `q_tail = NULL`

### ~queuing_rw_mutex — [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L49-L53)

`~queuing_rw_mutex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L51) **call_expression** `__TBB_ASSERT( !q_tail, "<string>")`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L51) **unary_expression** `!q_tail`

### initialize — [L81–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L81-L88)

`void initialize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L82) **assignment_expression** `mutex = NULL`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L84) **assignment_expression** `state = STATE_INVALID`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L85) **call_expression** `internal::poison_pointer(next)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L86) **call_expression** `internal::poison_pointer(prev)`

### scoped_lock — [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L92)

`scoped_lock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L92) **call_expression** `initialize()`

### scoped_lock — [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L96-L99)

`scoped_lock( queuing_rw_mutex& m, bool write=true )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L97) **call_expression** `initialize()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L98) **call_expression** `acquire(m,write)`

### ~scoped_lock — [L102–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L102-L104)

`~scoped_lock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L103) **call_expression** `release()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L103) **if_statement** `if( mutex )`

## Global, member initializer and inline expression evidence
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L66) **binary_expression** `1<<1`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L67) **binary_expression** `1<<2`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L68) **binary_expression** `STATE_READER \| STATE_READER_UNBLOCKNEXT`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L69) **binary_expression** `1<<3`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L70) **binary_expression** `STATE_COMBINED_WAITINGREADER \| STATE_ACTIVEREADER`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L71) **binary_expression** `1<<4`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L72) **binary_expression** `1<<5`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L73) **binary_expression** `1<<6`
- [L74–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L74-L75) **binary_expression** `STATE_UPGRADE_WAITING \| STATE_UPGRADE_LOSER #if TBB_DO_ASSERT`

## Call-name cross-reference candidates
- [`__TBB_ASSERT`](../../../../../symbols/3d.md#sym-3d3b0f9b5228c41bb95c45d54533dded6af19ec1): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L51)
- [`acquire`](../../../../../symbols/65.md#sym-657d3c7714fb8d9f2df8c78e78ad719e4d4dbe43): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L98)
- [`initialize`](../../../../../symbols/47.md#sym-4728f278b1371bfd6c3804c60f121bb5b72b9089): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L92), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L97)
- [`poison_pointer`](../../../../../symbols/3a.md#sym-3a4c78566cc61691211eab08f8bc5c0bfb5b90e6): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L85), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L86)
- [`release`](../../../../../symbols/01.md#sym-01f561ac4ab15d6a23a57976bba4dbcc423b9cbb): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L103)

## Lexical fallback (review macro or parser coverage)
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L64) `STATE_NONE = 0,`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L65) `STATE_WRITER = 1,`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L124) `queuing_rw_mutex* mutex;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L127) `scoped_lock * prev, * next;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L158) `atomic<scoped_lock*> q_tail;`

## Parser issue locations
- [L74–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L74-L75) ERROR
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/queuing_rw_mutex.h#L77) ERROR
