# RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h

Source: [RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h)

- Encoding: `utf-8-sig`; lines: 185
- Parsed function definitions: 10; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L31) `tbb_stddef.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L30-L31) **preproc_def** `#define __TBB_spin_rw_mutex_H`
- [L38–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L38-L181) **class_specifier** `spin_rw_mutex`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L42) **field_declaration** `static void internal_itt_releasing(spin_rw_mutex *);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L45) **field_declaration** `static bool internal_acquire_writer(spin_rw_mutex *);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L49) **field_declaration** `static void internal_release_writer(spin_rw_mutex *);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L52) **field_declaration** `static void internal_acquire_reader(spin_rw_mutex *);`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L55) **field_declaration** `static bool internal_upgrade(spin_rw_mutex *);`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L59) **field_declaration** `static void internal_downgrade(spin_rw_mutex *);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L62) **field_declaration** `static void internal_release_reader(spin_rw_mutex *);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L65) **field_declaration** `static bool internal_try_acquire_writer(spin_rw_mutex *);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L68) **field_declaration** `static bool internal_try_acquire_reader(spin_rw_mutex *);`
- [L85–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L85-L168) **class_specifier** `scoped_lock`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L163) **field_declaration** `spin_rw_mutex* mutex;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L167) **field_declaration** `bool is_writer;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L171) **type_definition** `typedef internal::uintptr state_t;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L172) **field_declaration** `static const state_t WRITER = 1;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L173) **field_declaration** `static const state_t WRITER_PENDING = 2;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L174) **field_declaration** `static const state_t READERS = ~(WRITER \| WRITER_PENDING);`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L175) **field_declaration** `static const state_t ONE_READER = 4;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L176) **field_declaration** `static const state_t BUSY = WRITER \| READERS;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L180) **field_declaration** `volatile state_t state;`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L29) `#ifndef __TBB_spin_rw_mutex_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L30) `#define __TBB_spin_rw_mutex_H`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L75) `#if TBB_DO_ASSERT`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L80) `#endif`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L126) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L128) `#else`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L130) `#endif`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L138) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L142) `#else`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L144) `#endif`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L185) `#endif`

## Function list
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L73) `spin_rw_mutex() : state(0)` → [`spin_rw_mutex`](../../../../../symbols/d8.md#sym-d86c747b4be6cecf046469684dcecd4a5723d3a6)
- [L77–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L77-L79) `~spin_rw_mutex()` → [`~spin_rw_mutex`](../../../../../symbols/73.md#sym-7353d67115ad87e52ee51ca02e090e3f61a15d25)
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L89) `scoped_lock() : mutex(NULL)` → [`scoped_lock`](../../../../../symbols/38.md#sym-38a4838dacaaab1e40932eb4558fddc15189574c)
- [L93–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L93-L95) `scoped_lock( spin_rw_mutex& m, bool write = true ) : mutex(NULL)` → [`scoped_lock`](../../../../../symbols/38.md#sym-38a4838dacaaab1e40932eb4558fddc15189574c)
- [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L98-L100) `~scoped_lock()` → [`~scoped_lock`](../../../../../symbols/b0.md#sym-b01e6078ba51e70e0fd0f4488eade50ef6457e29)
- [L103–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L103-L109) `void acquire( spin_rw_mutex& m, bool write = true )` → [`acquire`](../../../../../symbols/65.md#sym-657d3c7714fb8d9f2df8c78e78ad719e4d4dbe43)
- [L113–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L113-L118) `bool upgrade_to_writer()` → [`upgrade_to_writer`](../../../../../symbols/d8.md#sym-d86cb4e76a7e5e7499a7941d751235cafc18acdd)
- [L121–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L121-L134) `void release()` → [`release`](../../../../../symbols/01.md#sym-01f561ac4ab15d6a23a57976bba4dbcc423b9cbb)
- [L137–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L137-L148) `bool downgrade_to_reader()` → [`downgrade_to_reader`](../../../../../symbols/74.md#sym-741c927526b9c5868834e34a98805740ad77088b)
- [L151–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L151-L159) `bool try_acquire( spin_rw_mutex& m, bool write = true )` → [`try_acquire`](../../../../../symbols/44.md#sym-4492ca6c36f7e5ea5a3b50c70f993874a3fd549e)

### spin_rw_mutex — [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L73)

`spin_rw_mutex() : state(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~spin_rw_mutex — [L77–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L77-L79)

`~spin_rw_mutex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L78) **call_expression** `__TBB_ASSERT( !state, "<string>")`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L78) **unary_expression** `!state`

### scoped_lock — [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L89)

`scoped_lock() : mutex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### scoped_lock — [L93–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L93-L95)

`scoped_lock( spin_rw_mutex& m, bool write = true ) : mutex(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L94) **call_expression** `acquire(m, write)`

### ~scoped_lock — [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L98-L100)

`~scoped_lock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L99) **call_expression** `release()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L99) **if_statement** `if( mutex )`

### acquire — [L103–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L103-L109)

`void acquire( spin_rw_mutex& m, bool write = true )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L104) **call_expression** `__TBB_ASSERT( !mutex, "<string>" )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L104) **unary_expression** `!mutex`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L105) **assignment_expression** `is_writer = write`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L106) **assignment_expression** `mutex = &m`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L107) **call_expression** `internal_acquire_writer(mutex)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L107) **if_statement** `if( write )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L108) **call_expression** `internal_acquire_reader(mutex)`

### upgrade_to_writer — [L113–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L113-L118)

`bool upgrade_to_writer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L114) **call_expression** `__TBB_ASSERT( mutex, "<string>" )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L115) **call_expression** `__TBB_ASSERT( !is_writer, "<string>" )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L115) **unary_expression** `!is_writer`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L116) **assignment_expression** `is_writer = true`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L117) **call_expression** `internal_upgrade(mutex)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L117) **return_statement** `return internal_upgrade(mutex);`

### release — [L121–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L121-L134)

`void release()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L122) **call_expression** `__TBB_ASSERT( mutex, "<string>" )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L123) **init_declarator** `*m = mutex`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L124) **assignment_expression** `mutex = NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L125) **if_statement** `if( is_writer )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L126) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L127) **call_expression** `internal_release_writer(m)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L129) **assignment_expression** `m->state = 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L132) **call_expression** `internal_release_reader(m)`

### downgrade_to_reader — [L137–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L137-L148)

`bool downgrade_to_reader()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L138) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L139) **call_expression** `__TBB_ASSERT( mutex, "<string>" )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L140) **call_expression** `__TBB_ASSERT( is_writer, "<string>" )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L141) **call_expression** `internal_downgrade(mutex)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L143) **assignment_expression** `mutex->state = 4`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L145) **assignment_expression** `is_writer = false`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L147) **return_statement** `return true;`

### try_acquire — [L151–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L151-L159)

`bool try_acquire( spin_rw_mutex& m, bool write = true )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L152) **call_expression** `__TBB_ASSERT( !mutex, "<string>" )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L152) **unary_expression** `!mutex`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L154) **assignment_expression** `is_writer = write`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L155) **call_expression** `internal_try_acquire_writer(&m)`
- [L155–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L155-L156) **assignment_expression** `result = write? internal_try_acquire_writer(&m) : internal_try_acquire_reader(&m)`
- [L155–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L155-L156) **conditional_expression** `write? internal_try_acquire_writer(&m) : internal_try_acquire_reader(&m)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L156) **call_expression** `internal_try_acquire_reader(&m)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L157) **assignment_expression** `mutex = &m`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L157) **if_statement** `if( result )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L158) **return_statement** `return result;`

## Global, member initializer and inline expression evidence
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L174) **binary_expression** `WRITER \| WRITER_PENDING`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L174) **unary_expression** `~(WRITER \| WRITER_PENDING)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L176) **binary_expression** `WRITER \| READERS`

## Call-name cross-reference candidates
- [`__TBB_ASSERT`](../../../../../symbols/3d.md#sym-3d3b0f9b5228c41bb95c45d54533dded6af19ec1): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L78), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L104), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L114), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L115), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L122), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L139), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L140), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L152)
- [`acquire`](../../../../../symbols/65.md#sym-657d3c7714fb8d9f2df8c78e78ad719e4d4dbe43): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L94)
- [`internal_acquire_reader`](../../../../../symbols/b3.md#sym-b307b2e364d999fd70f8e762da18a379a3de6189): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L108)
- [`internal_acquire_writer`](../../../../../symbols/b8.md#sym-b8173823e7205d76e5aef2c1f86526d28996e321): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L107)
- [`internal_downgrade`](../../../../../symbols/51.md#sym-511f1766b831343e8457bd99990e87602e82c727): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L141)
- [`internal_release_reader`](../../../../../symbols/7a.md#sym-7a4ec5b344bd2796aa24d0c981722f1bc26c9d4b): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L132)
- [`internal_release_writer`](../../../../../symbols/2f.md#sym-2f361a89ddac29df3dfc5d102e386dd395299123): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L127)
- [`internal_try_acquire_reader`](../../../../../symbols/c7.md#sym-c71a52ae3903fbc77eaeb1f9476c35e5ac1983d0): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L156)
- [`internal_try_acquire_writer`](../../../../../symbols/69.md#sym-691c16211cdcab5bfd551ef9bb212012f851b155): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L155)
- [`internal_upgrade`](../../../../../symbols/97.md#sym-97979232300f5e2eeb1650bc7dea256adcf2fd33): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L117)
- [`release`](../../../../../symbols/01.md#sym-01f561ac4ab15d6a23a57976bba4dbcc423b9cbb): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L99)

## Lexical fallback (review macro or parser coverage)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L42) `static void internal_itt_releasing(spin_rw_mutex *);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L45) `static bool internal_acquire_writer(spin_rw_mutex *);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L49) `static void internal_release_writer(spin_rw_mutex *);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L52) `static void internal_acquire_reader(spin_rw_mutex *);`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L55) `static bool internal_upgrade(spin_rw_mutex *);`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L59) `static void internal_downgrade(spin_rw_mutex *);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L62) `static void internal_release_reader(spin_rw_mutex *);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L65) `static bool internal_try_acquire_writer(spin_rw_mutex *);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L68) `static bool internal_try_acquire_reader(spin_rw_mutex *);`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L93) `scoped_lock( spin_rw_mutex& m, bool write = true ) : mutex(NULL) {`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L103) `void acquire( spin_rw_mutex& m, bool write = true ) {`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L131) `} else {`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L151) `bool try_acquire( spin_rw_mutex& m, bool write = true ) {`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L163) `spin_rw_mutex* mutex;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L172) `static const state_t WRITER = 1;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L173) `static const state_t WRITER_PENDING = 2;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_rw_mutex.h#L175) `static const state_t ONE_READER = 4;`
