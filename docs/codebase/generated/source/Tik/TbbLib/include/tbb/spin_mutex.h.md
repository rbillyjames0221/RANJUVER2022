# RanSource/Tik/TbbLib/include/tbb/spin_mutex.h

Source: [RanSource/Tik/TbbLib/include/tbb/spin_mutex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h)

- Encoding: `utf-8-sig`; lines: 137
- Parsed function definitions: 7; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L31) `cstddef` — external/unresolved
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L33) `tbb_stddef.h` — relative-exact: [RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_stddef.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L34) `tbb/tbb_machine.h` — basename-candidate: [RanSource/Tik/TbbLib/include/tbb/tbb_machine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/tbb_machine.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L30-L31) **preproc_def** `#define __TBB_spin_mutex_H`
- [L44–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L44-L133) **class_specifier** `spin_mutex`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L46) **field_declaration** `volatile unsigned char flag;`
- [L54–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L54-L130) **class_specifier** `scoped_lock`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L57) **field_declaration** `spin_mutex* my_mutex;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L60) **field_declaration** `internal::uintptr my_unlock_value;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L63) **field_declaration** `void internal_acquire( spin_mutex& m );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L66) **field_declaration** `bool internal_try_acquire( spin_mutex& m );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L69) **field_declaration** `void internal_release();`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L29) `#ifndef __TBB_spin_mutex_H`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L30) `#define __TBB_spin_mutex_H`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L77) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L80) `#else`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L83) `#endif`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L88) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L90) `#else`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L93) `#endif`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L98) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L100) `#else`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L107) `#endif`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L112) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L114) `#else`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L117) `#endif`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L123) `#if TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L125) `#else`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L127) `#endif`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L137) `#endif`

## Function list
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L51) `spin_mutex() : flag(0)` → [`spin_mutex`](../../../../../symbols/c8.md#sym-c8143a52646f8c750dab8f23b54eb96855851865)
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L73) `scoped_lock() : my_mutex(NULL), my_unlock_value(0)` → [`scoped_lock`](../../../../../symbols/38.md#sym-38a4838dacaaab1e40932eb4558fddc15189574c)
- [L76–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L76-L84) `scoped_lock( spin_mutex& m )` → [`scoped_lock`](../../../../../symbols/38.md#sym-38a4838dacaaab1e40932eb4558fddc15189574c)
- [L87–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L87-L94) `void acquire( spin_mutex& m )` → [`acquire`](../../../../../symbols/65.md#sym-657d3c7714fb8d9f2df8c78e78ad719e4d4dbe43)
- [L97–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L97-L108) `bool try_acquire( spin_mutex& m )` → [`try_acquire`](../../../../../symbols/44.md#sym-4492ca6c36f7e5ea5a3b50c70f993874a3fd549e)
- [L111–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L111-L118) `void release()` → [`release`](../../../../../symbols/01.md#sym-01f561ac4ab15d6a23a57976bba4dbcc423b9cbb)
- [L121–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L121-L129) `~scoped_lock()` → [`~scoped_lock`](../../../../../symbols/b0.md#sym-b01e6078ba51e70e0fd0f4488eade50ef6457e29)

### spin_mutex — [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L51)

`spin_mutex() : flag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### scoped_lock — [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L73)

`scoped_lock() : my_mutex(NULL), my_unlock_value(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### scoped_lock — [L76–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L76-L84)

`scoped_lock( spin_mutex& m )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L77) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L78) **assignment_expression** `my_mutex=NULL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L79) **call_expression** `internal_acquire(m)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L81) **assignment_expression** `my_unlock_value = __TBB_LockByte(m.flag)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L81) **call_expression** `__TBB_LockByte(m.flag)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L82) **assignment_expression** `my_mutex=&m`

### acquire — [L87–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L87-L94)

`void acquire( spin_mutex& m )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L88) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L89) **call_expression** `internal_acquire(m)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L91) **assignment_expression** `my_unlock_value = __TBB_LockByte(m.flag)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L91) **call_expression** `__TBB_LockByte(m.flag)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L92) **assignment_expression** `my_mutex = &m`

### try_acquire — [L97–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L97-L108)

`bool try_acquire( spin_mutex& m )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L98) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L99) **call_expression** `internal_try_acquire(m)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L99) **return_statement** `return internal_try_acquire(m);`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L101) **call_expression** `__TBB_TryLockByte(m.flag)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L101) **init_declarator** `result = __TBB_TryLockByte(m.flag)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L102) **if_statement** `if( result )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L103) **assignment_expression** `my_unlock_value = 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L104) **assignment_expression** `my_mutex = &m`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L106) **return_statement** `return result;`

### release — [L111–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L111-L118)

`void release()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L112) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L113) **call_expression** `internal_release()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L115) **assignment_expression** `my_mutex->flag = static_cast<unsigned char>(my_unlock_value)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L115) **call_expression** `static_cast<unsigned char>(my_unlock_value)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L116) **assignment_expression** `my_mutex = NULL`

### ~scoped_lock — [L121–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L121-L129)

`~scoped_lock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L122) **if_statement** `if( my_mutex )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L123) **binary_expression** `TBB_DO_THREADING_TOOLS\|\|TBB_DO_ASSERT`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L124) **call_expression** `internal_release()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L126) **assignment_expression** `my_mutex->flag = static_cast<unsigned char>(my_unlock_value)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L126) **call_expression** `static_cast<unsigned char>(my_unlock_value)`

## Call-name cross-reference candidates
- [`__TBB_LockByte`](../../../../../symbols/9d.md#sym-9d9a697d5b4d11f9d3e54d5492fda80087a04d19): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L81), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L91)
- [`__TBB_TryLockByte`](../../../../../symbols/a3.md#sym-a36fbf2bbeb54b68ad5760eb084e03333924e9ff): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L101)
- [`internal_acquire`](../../../../../symbols/fb.md#sym-fbdebdabb65b8b862cf5257153784c97a90f5dd1): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L79), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L89)
- [`internal_release`](../../../../../symbols/4f.md#sym-4ffcc1033be02a67bb25d8013e402eab39730842): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L113), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L124)
- [`internal_try_acquire`](../../../../../symbols/dc.md#sym-dc8269cead15c7c57c656e65b18ff3263b0ff57c): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L99)
- [`static_cast`](../../../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L115), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L126)

## Lexical fallback (review macro or parser coverage)
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/spin_mutex.h#L57) `spin_mutex* my_mutex;`
