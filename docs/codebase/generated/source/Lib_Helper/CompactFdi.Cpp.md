# RanSource/Lib_Helper/CompactFdi.Cpp

Source: [RanSource/Lib_Helper/CompactFdi.Cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp)

- Encoding: `cp949`; lines: 501
- Parsed function definitions: 14; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L7) `io.h` — external/unresolved
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L8) `fcntl.h` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L9) `sys/stat.h` — external/unresolved
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L10) `CompactFdi.h` — relative-exact: [RanSource/Lib_Helper/CompactFdi.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L19) **declaration** `static char dest_dir[MAX_PATH] = {0};`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L20) **declaration** `static ULONGLONG* g_pProgressCur = NULL;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L21) **declaration** `static ULONGLONG* g_pProgressEnd = NULL;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L22) **declaration** `static FDIERROR g_erf;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L23) **declaration** `static BOOL* g_pbForceTerminate = NULL;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L27) **enumerator** `NO_ERR = 0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L28) **enumerator** `CANT_OPEN_ERR`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L29) **enumerator** `ISNOT_CAB_ERR`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L31) **declaration** `static int g_nError = 0;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L32) **declaration** `static CString g_strError;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L34) **declaration** `BOOL test_fdi( const char *cabinet_fullpath);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L35) **declaration** `const char *return_fdi_error_string(FDIERROR err);`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L14) `#endif`

## Function list
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L37-L40) `void SetCabForceTerminate ( BOOL* pForceTerminate )` → [`SetCabForceTerminate`](../../symbols/63.md#sym-634e35aff6ffe169329103e31bac8a8fc61c5e0c)
- [L42–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L42-L46) `void SetCabProgressValue ( ULONGLONG* pCur, ULONGLONG* pEnd )` → [`SetCabProgressValue`](../../symbols/b5.md#sym-b556d72ed9cf4068363138acb8834711b72e4120)
- [L48–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L48-L55) `BOOL Extract ( const char* szPathName, const char* szFileName )` → [`Extract`](../../symbols/6d.md#sym-6d84ceaf60a66c278aca37fae32385bf018a47e8)
- [L57–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L57-L60) `const char* GetErrorMsg ()` → [`GetErrorMsg`](../../symbols/45.md#sym-45dc90b1172f3ce5d05a89ed444bdcecd0f88fac)
- [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L65-L68) `FNALLOC(mem_alloc)` → [`FNALLOC`](../../symbols/fb.md#sym-fbd2d4f91d73a33d63e242849fe81a662e2f0242)
- [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L74-L77) `FNFREE(mem_free)` → [`FNFREE`](../../symbols/a6.md#sym-a66317fc94853bc3b0432648bb1af0d3f127e7c6)
- [L80–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L80-L83) `FNOPEN(file_open)` → [`FNOPEN`](../../symbols/df.md#sym-df5e582b58077d93d78af898a59a8a07ec92b82b)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L86-L89) `FNREAD(file_read)` → [`FNREAD`](../../symbols/65.md#sym-65b0b5da9907dfc22f08c3a171199dd3bed95ecc)
- [L91–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L91-L103) `FNWRITE(file_write)` → [`FNWRITE`](../../symbols/d2.md#sym-d238add225d0f643e3dcd4a66929111d1d68719e)
- [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L106-L109) `FNCLOSE(file_close)` → [`FNCLOSE`](../../symbols/7c.md#sym-7c2eac8d4251375913af04a6f9477a024e78514e)
- [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L112-L115) `FNSEEK(file_seek)` → [`FNSEEK`](../../symbols/55.md#sym-551fb27f7e389061a811fe5284cbe41ff43f565a)
- [L118–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L118-L308) `FNFDINOTIFY(notification_function)` → [`FNFDINOTIFY`](../../symbols/be.md#sym-be7dd39e04c68f5fc73e4a97ff41886669620c47)
- [L311–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L311-L447) `BOOL test_fdi( const char *cabinet_fullpath)` → [`test_fdi`](../../symbols/76.md#sym-763506303bdb2cbdc9beaf2a7074f588db9b8d5f)
- [L450–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L450-L501) `const char *return_fdi_error_string(FDIERROR err)` → [`return_fdi_error_string`](../../symbols/ec.md#sym-ec75263bb64dd5ec71fa7c32292aae5249ab350b)

### SetCabForceTerminate — [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L37-L40)

`void SetCabForceTerminate ( BOOL* pForceTerminate )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L39) **assignment_expression** `g_pbForceTerminate = pForceTerminate`

### SetCabProgressValue — [L42–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L42-L46)

`void SetCabProgressValue ( ULONGLONG* pCur, ULONGLONG* pEnd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L44) **assignment_expression** `g_pProgressCur = pCur`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L45) **assignment_expression** `g_pProgressEnd = pEnd`

### Extract — [L48–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L48-L55)

`BOOL Extract ( const char* szPathName, const char* szFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L50) **assignment_expression** `g_nError = NO_ERR`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L51) **call_expression** `g_strError.Empty ()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L53) **call_expression** `StringCchCopy ( dest_dir, MAX_PATH, szPathName )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L54) **call_expression** `test_fdi ( szFileName )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L54) **return_statement** `return test_fdi ( szFileName );`

### GetErrorMsg — [L57–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L57-L60)

`const char* GetErrorMsg ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L59) **call_expression** `return_fdi_error_string ( g_erf )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L59) **return_statement** `return return_fdi_error_string ( g_erf );`

### FNALLOC — [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L65-L68)

`FNALLOC(mem_alloc)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L67) **call_expression** `malloc(cb)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L67) **return_statement** `return malloc(cb);`

### FNFREE — [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L74-L77)

`FNFREE(mem_free)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L76) **call_expression** `free(pv)`

### FNOPEN — [L80–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L80-L83)

`FNOPEN(file_open)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L82) **call_expression** `_open(pszFile, oflag, pmode)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L82) **return_statement** `return _open(pszFile, oflag, pmode);`

### FNREAD — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L86-L89)

`FNREAD(file_read)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L88) **call_expression** `_read(hf, pv, cb)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L88) **return_statement** `return _read(hf, pv, cb);`

### FNWRITE — [L91–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L91-L103)

`FNWRITE(file_write)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L93) **call_expression** `_write(hf, pv, cb)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L93) **init_declarator** `nWritten = _write(hf, pv, cb)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L94) **if_statement** `if ( g_pProgressCur )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L95) **assignment_expression** `*g_pProgressCur += (ULONGLONG)nWritten`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L95) **cast_expression** `(ULONGLONG)nWritten`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L100) **binary_expression** `g_pbForceTerminate && *g_pbForceTerminate`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L100) **if_statement** `if ( g_pbForceTerminate && *g_pbForceTerminate )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L100) **return_statement** `return -1;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L102) **return_statement** `return nWritten;`

### FNCLOSE — [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L106-L109)

`FNCLOSE(file_close)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L108) **call_expression** `_close(hf)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L108) **return_statement** `return _close(hf);`

### FNSEEK — [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L112-L115)

`FNSEEK(file_seek)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L114) **call_expression** `_lseek(hf, dist, seektype)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L114) **return_statement** `return _lseek(hf, dist, seektype);`

### FNFDINOTIFY — [L118–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L118-L308)

`FNFDINOTIFY(notification_function)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L120) **switch_statement** `switch (fdint)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L122) **case_statement** `case fdintCABINET_INFO`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L138) **return_statement** `return 0;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L140) **case_statement** `case fdintPARTIAL_FILE`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L150) **return_statement** `return 0;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L152) **case_statement** `case fdintCOPY_FILE`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L167) **if_statement** `if ( g_pProgressCur )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L168) **assignment_expression** `*g_pProgressCur = (ULONGLONG)0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L168) **cast_expression** `(ULONGLONG)0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L169) **if_statement** `if ( g_pProgressEnd )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L170) **assignment_expression** `*g_pProgressEnd = (ULONGLONG)pfdin->cb`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L170) **cast_expression** `(ULONGLONG)pfdin->cb`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L172) **assignment_expression** `response = "<string>"`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L181) **binary_expression** `response == "<string>"`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L181) **if_statement** `if (response == "<string>")`
- [L183–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L183-L188) **call_expression** `sprintf( destination, "<string>", dest_dir, pfdin->psz1 )`
- [L190–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L190-L194) **assignment_expression** `handle = file_open( destination, _O_BINARY \| _O_CREAT \| _O_WRONLY \| _O_SEQUENTIAL, _S_IREAD \| _S_IWRITE )`
- [L190–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L190-L194) **call_expression** `file_open( destination, _O_BINARY \| _O_CREAT \| _O_WRONLY \| _O_SEQUENTIAL, _S_IREAD \| _S_IWRITE )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L192) **binary_expression** `_O_BINARY \| _O_CREAT`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L192) **binary_expression** `_O_BINARY \| _O_CREAT \| _O_WRONLY`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L192) **binary_expression** `_O_BINARY \| _O_CREAT \| _O_WRONLY \| _O_SEQUENTIAL`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L193) **binary_expression** `_S_IREAD \| _S_IWRITE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L196) **return_statement** `return handle;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L200) **return_statement** `return 0;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L204) **case_statement** `case fdintCLOSE_FILE_INFO`
- [L217–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L217-L222) **call_expression** `sprintf( destination, "<string>", dest_dir, pfdin->psz1 )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L224) **call_expression** `file_close(pfdin->hf)`
- [L232–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L232-L240) **assignment_expression** `handle = CreateFile( destination, GENERIC_READ \| GENERIC_WRITE, FILE_SHARE_READ, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL )`
- [L232–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L232-L240) **call_expression** `CreateFile( destination, GENERIC_READ \| GENERIC_WRITE, FILE_SHARE_READ, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L234) **binary_expression** `GENERIC_READ \| GENERIC_WRITE`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L242) **binary_expression** `handle != INVALID_HANDLE_VALUE`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L242) **if_statement** `if (handle != INVALID_HANDLE_VALUE)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L246) **if_statement** `if (TRUE == DosDateTimeToFileTime( pfdin->date, pfdin->time, &datetime))`
- [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L246-L249) **binary_expression** `TRUE == DosDateTimeToFileTime( pfdin->date, pfdin->time, &datetime)`
- [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L246-L249) **call_expression** `DosDateTimeToFileTime( pfdin->date, pfdin->time, &datetime)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L253) **if_statement** `if (TRUE == LocalFileTimeToFileTime( &datetime, &local_filetime))`
- [L253–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L253-L255) **binary_expression** `TRUE == LocalFileTimeToFileTime( &datetime, &local_filetime)`
- [L253–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L253-L255) **call_expression** `LocalFileTimeToFileTime( &datetime, &local_filetime)`
- [L257–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L257-L262) **call_expression** `SetFileTime( handle, &local_filetime, NULL, &local_filetime )`
- [L257–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L257-L262) **cast_expression** `(void) SetFileTime( handle, &local_filetime, NULL, &local_filetime )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L266) **call_expression** `CloseHandle(handle)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L275) **assignment_expression** `attrs = pfdin->attribs`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L277) **assignment_expression** `attrs &= (_A_RDONLY \| _A_HIDDEN \| _A_SYSTEM \| _A_ARCH)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L277) **binary_expression** `_A_RDONLY \| _A_HIDDEN`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L277) **binary_expression** `_A_RDONLY \| _A_HIDDEN \| _A_SYSTEM`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L277) **binary_expression** `_A_RDONLY \| _A_HIDDEN \| _A_SYSTEM \| _A_ARCH`
- [L279–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L279-L282) **call_expression** `SetFileAttributes( destination, attrs )`
- [L279–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L279-L282) **cast_expression** `(void) SetFileAttributes( destination, attrs )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L284) **if_statement** `if ( g_pProgressCur )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L285) **assignment_expression** `*g_pProgressCur = (ULONGLONG)0`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L285) **cast_expression** `(ULONGLONG)0`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L286) **if_statement** `if ( g_pProgressEnd )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L287) **assignment_expression** `*g_pProgressEnd = (ULONGLONG)1`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L287) **cast_expression** `(ULONGLONG)1`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L290) **return_statement** `return TRUE;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L293) **case_statement** `case fdintNEXT_CABINET`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L304) **return_statement** `return 0;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L307) **return_statement** `return 0;`

### test_fdi — [L311–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L311-L447)

`BOOL test_fdi( const char *cabinet_fullpath)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L318) **init_declarator** `cabinet_name[MAX_PATH] = {0}`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L319) **init_declarator** `cabinet_path[MAX_PATH] = {0}`
- [L321–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L321-L331) **assignment_expression** `hfdi = FDICreate( mem_alloc, mem_free, file_open, file_read, file_write, file_close, file_seek, cpu80386, &erf )`
- [L321–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L321-L331) **call_expression** `FDICreate( mem_alloc, mem_free, file_open, file_read, file_write, file_close, file_seek, cpu80386, &erf )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L333) **binary_expression** `hfdi == NULL`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L333) **if_statement** `if (hfdi == NULL)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L339) **return_statement** `return FALSE;`
- [L346–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L346-L350) **assignment_expression** `hf = file_open( (char*)cabinet_fullpath, _O_BINARY \| _O_RDONLY \| _O_SEQUENTIAL, 0 )`
- [L346–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L346-L350) **call_expression** `file_open( (char*)cabinet_fullpath, _O_BINARY \| _O_RDONLY \| _O_SEQUENTIAL, 0 )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L347) **cast_expression** `(char*)cabinet_fullpath`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L348) **binary_expression** `_O_BINARY \| _O_RDONLY`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L348) **binary_expression** `_O_BINARY \| _O_RDONLY \| _O_SEQUENTIAL`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L352) **binary_expression** `hf == -1`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L352) **if_statement** `if (hf == -1)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L354) **call_expression** `FDIDestroy(hfdi)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L354) **cast_expression** `(void) FDIDestroy(hfdi)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L356) **assignment_expression** `g_nError = CANT_OPEN_ERR`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L357) **call_expression** `g_strError .Format ( "<string>", cabinet_fullpath)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L358) **return_statement** `return FALSE;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L361) **if_statement** `if (FALSE == FDIIsCabinet( hfdi, hf, &fdici))`
- [L361–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L361-L364) **binary_expression** `FALSE == FDIIsCabinet( hfdi, hf, &fdici)`
- [L361–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L361-L364) **call_expression** `FDIIsCabinet( hfdi, hf, &fdici)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L369) **call_expression** `_close(hf)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L375) **assignment_expression** `g_nError = ISNOT_CAB_ERR`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L376) **call_expression** `g_strError .Format ( "<string>", cabinet_fullpath)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L378) **call_expression** `FDIDestroy(hfdi)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L378) **cast_expression** `(void) FDIDestroy(hfdi)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L379) **return_statement** `return FALSE;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L383) **call_expression** `_close(hf)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L408) **assignment_expression** `p = (char*)strrchr(cabinet_fullpath, "<string>")`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L408) **call_expression** `strrchr(cabinet_fullpath, "<string>")`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L408) **cast_expression** `(char*)strrchr(cabinet_fullpath, "<string>")`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L410) **binary_expression** `p == NULL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L410) **if_statement** `if (p == NULL)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L412) **call_expression** `StringCchCopy(cabinet_name,MAX_PATH,cabinet_fullpath)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L413) **call_expression** `StringCchCopy(cabinet_path,MAX_PATH,"<string>")`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L417) **binary_expression** `p+1`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L417) **call_expression** `StringCchCopy(cabinet_name,MAX_PATH,p+1)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L419) **binary_expression** `(int) (p-cabinet_fullpath)+1`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L419) **binary_expression** `p-cabinet_fullpath`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L419) **call_expression** `StringCchCopyN ( cabinet_path, MAX_PATH, cabinet_fullpath, (int) (p-cabinet_fullpath)+1 )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L419) **cast_expression** `(int) (p-cabinet_fullpath)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L420) **assignment_expression** `cabinet_path[ (int) (p-cabinet_fullpath)+1 ] = 0`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L420) **binary_expression** `(int) (p-cabinet_fullpath)+1`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L420) **binary_expression** `p-cabinet_fullpath`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L420) **cast_expression** `(int) (p-cabinet_fullpath)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L423) **if_statement** `if (TRUE != FDICopy( hfdi, cabinet_name, cabinet_path, 0, notification_function, NULL, NULL))`
- [L423–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L423-L430) **binary_expression** `TRUE != FDICopy( hfdi, cabinet_name, cabinet_path, 0, notification_function, NULL, NULL)`
- [L423–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L423-L430) **call_expression** `FDICopy( hfdi, cabinet_name, cabinet_path, 0, notification_function, NULL, NULL)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L432) **call_expression** `FDIDestroy(hfdi)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L432) **cast_expression** `(void) FDIDestroy(hfdi)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L433) **return_statement** `return FALSE;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L436) **binary_expression** `FDIDestroy(hfdi) != TRUE`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L436) **call_expression** `FDIDestroy(hfdi)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L436) **if_statement** `if (FDIDestroy(hfdi) != TRUE)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L443) **return_statement** `return FALSE;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L446) **return_statement** `return TRUE;`

### return_fdi_error_string — [L450–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L450-L501)

`const char *return_fdi_error_string(FDIERROR err)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L452) **switch_statement** `switch (err)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L454) **case_statement** `case FDIERROR_NONE`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L456) **switch_statement** `switch ( g_nError )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L458) **case_statement** `case CANT_OPEN_ERR`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L459) **case_statement** `case ISNOT_CAB_ERR`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L460) **call_expression** `g_strError.GetString ()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L460) **return_statement** `return g_strError.GetString ();`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L463) **return_statement** `return "<string>";`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L465) **case_statement** `case FDIERROR_CABINET_NOT_FOUND`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L466) **return_statement** `return "<string>";`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L468) **case_statement** `case FDIERROR_NOT_A_CABINET`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L469) **return_statement** `return "<string>";`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L471) **case_statement** `case FDIERROR_UNKNOWN_CABINET_VERSION`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L472) **return_statement** `return "<string>";`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L474) **case_statement** `case FDIERROR_CORRUPT_CABINET`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L475) **return_statement** `return "<string>";`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L477) **case_statement** `case FDIERROR_ALLOC_FAIL`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L478) **return_statement** `return "<string>";`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L480) **case_statement** `case FDIERROR_BAD_COMPR_TYPE`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L481) **return_statement** `return "<string>";`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L483) **case_statement** `case FDIERROR_MDI_FAIL`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L484) **return_statement** `return "<string>";`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L486) **case_statement** `case FDIERROR_TARGET_FILE`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L487) **return_statement** `return "<string>";`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L489) **case_statement** `case FDIERROR_RESERVE_MISMATCH`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L490) **return_statement** `return "<string>";`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L492) **case_statement** `case FDIERROR_WRONG_CABINET`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L493) **return_statement** `return "<string>";`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L495) **case_statement** `case FDIERROR_USER_ABORT`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L496) **return_statement** `return "<string>";`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L498) **case_statement** `default`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L499) **return_statement** `return "<string>";`

## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L19) **init_declarator** `dest_dir[MAX_PATH] = {0}`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L20) **init_declarator** `* g_pProgressCur = NULL`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L21) **init_declarator** `* g_pProgressEnd = NULL`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L23) **init_declarator** `* g_pbForceTerminate = NULL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L31) **init_declarator** `g_nError = 0`

## Call-name cross-reference candidates
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L266)
- [`CreateFile`](../../symbols/8f.md#sym-8f40f57f9492b3e48f797cfcaf50c07df2a5569c): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L232)
- [`DosDateTimeToFileTime`](../../symbols/5b.md#sym-5b3113ab474539af76e6fdce41f5de92d01e833d): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L246)
- [`Empty`](../../symbols/31.md#sym-3159fe421b3221381b3c778dc1c3c26e4540be37): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L51)
- [`FDICopy`](../../symbols/ee.md#sym-eeacf779a9892d722ae2f254adba6e62e7faf6ab): [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L423)
- [`FDICreate`](../../symbols/b3.md#sym-b33a02eebc87319680e4234b62a06504fe16435b): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L321)
- [`FDIDestroy`](../../symbols/84.md#sym-8451e2364adf5f6838cd39d8c2705819dd158da5): [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L354), [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L378), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L432), [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L436)
- [`FDIIsCabinet`](../../symbols/87.md#sym-877f854e0ecc838a5063f9a88a5d88d8862af6c8): [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L361)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L357), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L376)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L460)
- [`LocalFileTimeToFileTime`](../../symbols/55.md#sym-55e541f9679748928927eb3e3aeeec711e867003): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L253)
- [`SetFileAttributes`](../../symbols/90.md#sym-9000cc09b98db40354381a7c99ed57eabf8dc843): [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L279)
- [`SetFileTime`](../../symbols/9f.md#sym-9f7c5a7764d6074d82b078e516d1643de3b940ad): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L257)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L53), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L412), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L413), [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L417)
- [`StringCchCopyN`](../../symbols/b6.md#sym-b6583bdc9426b0a742c64a55893ca02fe82cca92): [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L419)
- [`_close`](../../symbols/c0.md#sym-c02131dc7c3287b148c74ab233e6329edf5e368d): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L108), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L369), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L383)
- [`_lseek`](../../symbols/cd.md#sym-cda812659b9a676b77be23d45dc72c84b93159dd): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L114)
- [`_open`](../../symbols/9b.md#sym-9bbb60901d2df4fb1364009adf2a3e34e0ffc519): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L82)
- [`_read`](../../symbols/be.md#sym-be410059a97a4524ce3b914f3e9c9e407663c029): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L88)
- [`_write`](../../symbols/72.md#sym-72e37d6c70ea11dc1876c461d8b001ea01280d03): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L93)
- [`file_close`](../../symbols/bb.md#sym-bbacd09a722c7767e7b01395129d97e9357deb9c): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L224)
- [`file_open`](../../symbols/1b.md#sym-1b492e19a1737aac3a31adc5174d8426be8455df): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L190), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L346)
- [`free`](../../symbols/4f.md#sym-4ff88aaddbd209d8026924c2cc2836b408698823): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L76)
- [`malloc`](../../symbols/da.md#sym-da9a1c48d66a548e9b603740fb063b6f9faad86c): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L67)
- [`return_fdi_error_string`](../../symbols/ec.md#sym-ec75263bb64dd5ec71fa7c32292aae5249ab350b): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L59)
- [`sprintf`](../../symbols/28.md#sym-28e7617692334dfe7e5fa6201d64cc35b4288116): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L183), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L217)
- [`strrchr`](../../symbols/74.md#sym-74020e4c7b38368e509a4c70eab2f0f4ffddf86f): [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L408)
- [`test_fdi`](../../symbols/76.md#sym-763506303bdb2cbdc9beaf2a7074f588db9b8d5f): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L54)

## Lexical fallback (review macro or parser coverage)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L9) `#include <sys/stat.h>`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L27) `NO_ERR = 0,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L34) `BOOL test_fdi( const char *cabinet_fullpath);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L35) `const char *return_fdi_error_string(FDIERROR err);`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L37) `void SetCabForceTerminate ( BOOL* pForceTerminate )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L42) `void SetCabProgressValue ( ULONGLONG* pCur, ULONGLONG* pEnd )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L48) `BOOL Extract ( const char* szPathName, const char* szFileName )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L57) `const char* GetErrorMsg ()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L198) `else`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L311) `BOOL test_fdi( const char *cabinet_fullpath)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L317) `char *p;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L381) `else`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L415) `else`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CompactFdi.Cpp#L450) `const char *return_fdi_error_string(FDIERROR err)`
