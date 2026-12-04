# RanSource/Lib_ZLib/iowin32.c

Source: [RanSource/Lib_ZLib/iowin32.c](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c)

- Encoding: `utf-8-sig`; lines: 270
- Parsed function definitions: 8; syntax errors: 12
- Project membership: [RanSource/Lib_ZLib/Lib_ZLib.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/Lib_ZLib.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L1) `stdlib.h` — external/unresolved
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L12) `zlib.h` — relative-exact: [RanSource/Lib_ZLib/zlib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/zlib.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L13) `ioapi.h` — relative-exact: [RanSource/Lib_ZLib/ioapi.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/ioapi.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L14) `iowin32.h` — relative-exact: [RanSource/Lib_ZLib/iowin32.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L11-L12) **preproc_def** `#define ZLIB_INTERNAL`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L17-L18) **preproc_def** `#define INVALID_HANDLE_VALUE (0xFFFFFFFF)`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L21-L22) **preproc_def** `#define INVALID_SET_FILE_POINTER ((DWORD)-1)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L24) **declaration** `voidpf ZCALLBACK`
- [L24–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L24-L27) **declaration** `win32_open_file_func OF(( voidpf opaque, const char* filename, int mode));`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L29) **declaration** `uLong ZCALLBACK`
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L29-L33) **declaration** `win32_read_file_func OF(( voidpf opaque, voidpf stream, void* buf, uLong size));`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L35) **declaration** `uLong ZCALLBACK`
- [L35–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L35-L39) **declaration** `win32_write_file_func OF(( voidpf opaque, voidpf stream, const void* buf, uLong size));`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L41) **declaration** `long ZCALLBACK win32_tell_file_func`
- [L41–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L41-L43) **declaration** `OF(( voidpf opaque, voidpf stream));`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L45) **declaration** `long ZCALLBACK win32_seek_file_func`
- [L45–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L45-L49) **declaration** `OF(( voidpf opaque, voidpf stream, uLong offset, int origin));`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L51) **declaration** `int ZCALLBACK`
- [L51–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L51-L53) **declaration** `win32_close_file_func OF(( voidpf opaque, voidpf stream));`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L55) **declaration** `int ZCALLBACK`
- [L55–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L55-L57) **declaration** `win32_error_file_func OF(( voidpf opaque, voidpf stream));`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L61) **field_declaration** `HANDLE hf;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L62) **field_declaration** `int error;`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L11) `#define ZLIB_INTERNAL`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L16) `#ifndef INVALID_HANDLE_VALUE`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L17) `#define INVALID_HANDLE_VALUE (0xFFFFFFFF)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L18) `#endif`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L20) `#ifndef INVALID_SET_FILE_POINTER`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L21) `#define INVALID_SET_FILE_POINTER ((DWORD)-1)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L22) `#endif`

## Function list
- [L65–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L65-L114) `voidpf ZCALLBACK win32_open_file_func (opaque, filename, mode) voidpf opaque; const char* filename; int mode;` → [`win32_open_file_func`](../../symbols/53.md#sym-53e252cbaf4102d40191e8f6d0a6ae52dfcb3402)
- [L117–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L117-L137) `uLong ZCALLBACK win32_read_file_func (opaque, stream, buf, size) voidpf opaque; voidpf stream; void* buf; uLong size;` → [`win32_read_file_func`](../../symbols/b0.md#sym-b041bb3705fc85e6ded9ede2ad5362ddb61de5a8)
- [L140–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L140-L161) `uLong ZCALLBACK win32_write_file_func (opaque, stream, buf, size) voidpf opaque; voidpf stream; const void* buf; uLong size;` → [`win32_write_file_func`](../../symbols/1a.md#sym-1acf96c8febd62e1cbeca2aa72c98a8e7e875236)
- [L163–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L163-L184) `long ZCALLBACK win32_tell_file_func (opaque, stream) voidpf opaque; voidpf stream;` → [`win32_tell_file_func`](../../symbols/3d.md#sym-3d607805de1599940b1adce28f2378d34513e1da)
- [L186–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L186-L225) `long ZCALLBACK win32_seek_file_func (opaque, stream, offset, origin) voidpf opaque; voidpf stream; uLong offset; int origin;` → [`win32_seek_file_func`](../../symbols/ae.md#sym-aea4f83f4bb7a311824245754f22f667009912ea)
- [L227–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L227-L245) `int ZCALLBACK win32_close_file_func (opaque, stream) voidpf opaque; voidpf stream;` → [`win32_close_file_func`](../../symbols/6c.md#sym-6c3c62f3720ca6c6c81365d8cbf9c29a6c92c0e4)
- [L247–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L247-L257) `int ZCALLBACK win32_error_file_func (opaque, stream) voidpf opaque; voidpf stream;` → [`win32_error_file_func`](../../symbols/5e.md#sym-5ec968a99fdb21025ff72eb172bf2a104791d181)
- [L259–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L259-L270) `void fill_win32_filefunc (pzlib_filefunc_def) zlib_filefunc_def* pzlib_filefunc_def;` → [`fill_win32_filefunc`](../../symbols/0c.md#sym-0cab427376a6262d47e6a656dc55f3dce72bc24b)

### win32_open_file_func — [L65–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L65-L114)

`voidpf ZCALLBACK win32_open_file_func (opaque, filename, mode) voidpf opaque; const char* filename; int mode;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L70) **init_declarator** `* mode_fopen = NULL`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L72) **init_declarator** `hFile = 0`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L73) **init_declarator** `ret=NULL`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L75) **assignment_expression** `dwDesiredAccess = dwShareMode = dwFlagsAndAttributes = 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L75) **assignment_expression** `dwFlagsAndAttributes = 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L75) **assignment_expression** `dwShareMode = dwFlagsAndAttributes = 0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L77) **binary_expression** `(mode & ZLIB_FILEFUNC_MODE_READWRITEFILTER)==ZLIB_FILEFUNC_MODE_READ`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L77) **binary_expression** `mode & ZLIB_FILEFUNC_MODE_READWRITEFILTER`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L77) **if_statement** `if ((mode & ZLIB_FILEFUNC_MODE_READWRITEFILTER)==ZLIB_FILEFUNC_MODE_READ)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L79) **assignment_expression** `dwDesiredAccess = GENERIC_READ`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L80) **assignment_expression** `dwCreationDisposition = OPEN_EXISTING`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L81) **assignment_expression** `dwShareMode = FILE_SHARE_READ`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L84) **binary_expression** `mode & ZLIB_FILEFUNC_MODE_EXISTING`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L84) **if_statement** `if (mode & ZLIB_FILEFUNC_MODE_EXISTING)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L86) **assignment_expression** `dwDesiredAccess = GENERIC_WRITE \| GENERIC_READ`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L86) **binary_expression** `GENERIC_WRITE \| GENERIC_READ`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L87) **assignment_expression** `dwCreationDisposition = OPEN_EXISTING`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L90) **binary_expression** `mode & ZLIB_FILEFUNC_MODE_CREATE`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L90) **if_statement** `if (mode & ZLIB_FILEFUNC_MODE_CREATE)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L92) **assignment_expression** `dwDesiredAccess = GENERIC_WRITE \| GENERIC_READ`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L92) **binary_expression** `GENERIC_WRITE \| GENERIC_READ`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L93) **assignment_expression** `dwCreationDisposition = CREATE_ALWAYS`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L96) **binary_expression** `(filename!=NULL) && (dwDesiredAccess != 0)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L96) **binary_expression** `dwDesiredAccess != 0`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L96) **binary_expression** `filename!=NULL`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L96) **if_statement** `if ((filename!=NULL) && (dwDesiredAccess != 0))`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L97) **cast_expression** `(LPCTSTR)filename`
- [L97–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L97-L98) **assignment_expression** `hFile = CreateFile((LPCTSTR)filename, dwDesiredAccess, dwShareMode, NULL, dwCreationDisposition, dwFlagsAndAttributes, NULL)`
- [L97–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L97-L98) **call_expression** `CreateFile((LPCTSTR)filename, dwDesiredAccess, dwShareMode, NULL, dwCreationDisposition, dwFlagsAndAttributes, NULL)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L100) **binary_expression** `hFile == INVALID_HANDLE_VALUE`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L100) **if_statement** `if (hFile == INVALID_HANDLE_VALUE)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L101) **assignment_expression** `hFile = NULL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L103) **binary_expression** `hFile != NULL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L103) **if_statement** `if (hFile != NULL)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L106) **assignment_expression** `w32fiow.hf = hFile`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L107) **assignment_expression** `w32fiow.error = 0`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L108) **assignment_expression** `ret = malloc(sizeof(WIN32FILE_IOWIN))`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L108) **call_expression** `malloc(sizeof(WIN32FILE_IOWIN))`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L108) **sizeof_expression** `sizeof(WIN32FILE_IOWIN)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L109) **binary_expression** `ret==NULL`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L109) **if_statement** `if (ret==NULL)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L110) **call_expression** `CloseHandle(hFile)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L111) **assignment_expression** `*((WIN32FILE_IOWIN*)ret) = w32fiow`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L111) **cast_expression** `(WIN32FILE_IOWIN*)ret`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L113) **return_statement** `return ret;`

### win32_read_file_func — [L117–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L117-L137)

`uLong ZCALLBACK win32_read_file_func (opaque, stream, buf, size) voidpf opaque; voidpf stream; void* buf; uLong size;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L123) **init_declarator** `ret=0`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L124) **init_declarator** `hFile = NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L125) **binary_expression** `stream!=NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L125) **if_statement** `if (stream!=NULL)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L126) **assignment_expression** `hFile = ((WIN32FILE_IOWIN*)stream) -> hf`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L126) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L127) **binary_expression** `hFile != NULL`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L127) **if_statement** `if (hFile != NULL)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L128) **call_expression** `ReadFile(hFile, buf, size, &ret, NULL)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L128) **if_statement** `if (!ReadFile(hFile, buf, size, &ret, NULL))`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L128) **unary_expression** `!ReadFile(hFile, buf, size, &ret, NULL)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L130) **call_expression** `GetLastError()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L130) **init_declarator** `dwErr = GetLastError()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L131) **binary_expression** `dwErr == ERROR_HANDLE_EOF`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L131) **if_statement** `if (dwErr == ERROR_HANDLE_EOF)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L132) **assignment_expression** `dwErr = 0`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L133) **assignment_expression** `((WIN32FILE_IOWIN*)stream) -> error=(int)dwErr`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L133) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L133) **cast_expression** `(int)dwErr`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L136) **return_statement** `return ret;`

### win32_write_file_func — [L140–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L140-L161)

`uLong ZCALLBACK win32_write_file_func (opaque, stream, buf, size) voidpf opaque; voidpf stream; const void* buf; uLong size;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L146) **init_declarator** `ret=0`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L147) **init_declarator** `hFile = NULL`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L148) **binary_expression** `stream!=NULL`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L148) **if_statement** `if (stream!=NULL)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L149) **assignment_expression** `hFile = ((WIN32FILE_IOWIN*)stream) -> hf`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L149) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L151) **binary_expression** `hFile !=NULL`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L151) **if_statement** `if (hFile !=NULL)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L152) **call_expression** `WriteFile(hFile, buf, size, &ret, NULL)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L152) **if_statement** `if (!WriteFile(hFile, buf, size, &ret, NULL))`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L152) **unary_expression** `!WriteFile(hFile, buf, size, &ret, NULL)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L154) **call_expression** `GetLastError()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L154) **init_declarator** `dwErr = GetLastError()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L155) **binary_expression** `dwErr == ERROR_HANDLE_EOF`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L155) **if_statement** `if (dwErr == ERROR_HANDLE_EOF)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L156) **assignment_expression** `dwErr = 0`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L157) **assignment_expression** `((WIN32FILE_IOWIN*)stream) -> error=(int)dwErr`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L157) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L157) **cast_expression** `(int)dwErr`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L160) **return_statement** `return ret;`

### win32_tell_file_func — [L163–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L163-L184)

`long ZCALLBACK win32_tell_file_func (opaque, stream) voidpf opaque; voidpf stream;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L167) **init_declarator** `ret=-1`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L168) **init_declarator** `hFile = NULL`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L169) **binary_expression** `stream!=NULL`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L169) **if_statement** `if (stream!=NULL)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L170) **assignment_expression** `hFile = ((WIN32FILE_IOWIN*)stream) -> hf`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L170) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L171) **binary_expression** `hFile != NULL`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L171) **if_statement** `if (hFile != NULL)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L173) **call_expression** `SetFilePointer(hFile, 0, NULL, FILE_CURRENT)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L173) **init_declarator** `dwSet = SetFilePointer(hFile, 0, NULL, FILE_CURRENT)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L174) **binary_expression** `dwSet == INVALID_SET_FILE_POINTER`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L174) **if_statement** `if (dwSet == INVALID_SET_FILE_POINTER)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L176) **call_expression** `GetLastError()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L176) **init_declarator** `dwErr = GetLastError()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L177) **assignment_expression** `((WIN32FILE_IOWIN*)stream) -> error=(int)dwErr`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L177) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L177) **cast_expression** `(int)dwErr`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L178) **assignment_expression** `ret = -1`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L181) **assignment_expression** `ret=(long)dwSet`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L181) **cast_expression** `(long)dwSet`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L183) **return_statement** `return ret;`

### win32_seek_file_func — [L186–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L186-L225)

`long ZCALLBACK win32_seek_file_func (opaque, stream, offset, origin) voidpf opaque; voidpf stream; uLong offset; int origin;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L192) **init_declarator** `dwMoveMethod=0xFFFFFFFF`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L193) **init_declarator** `hFile = NULL`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L195) **init_declarator** `ret=-1`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L196) **binary_expression** `stream!=NULL`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L196) **if_statement** `if (stream!=NULL)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L197) **assignment_expression** `hFile = ((WIN32FILE_IOWIN*)stream) -> hf`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L197) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L198) **switch_statement** `switch (origin)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L200) **case_statement** `case ZLIB_FILEFUNC_SEEK_CUR`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L201) **assignment_expression** `dwMoveMethod = FILE_CURRENT`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L202) **break_statement** `break;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L203) **case_statement** `case ZLIB_FILEFUNC_SEEK_END`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L204) **assignment_expression** `dwMoveMethod = FILE_END`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L205) **break_statement** `break;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L206) **case_statement** `case ZLIB_FILEFUNC_SEEK_SET`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L207) **assignment_expression** `dwMoveMethod = FILE_BEGIN`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L208) **break_statement** `break;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L209) **case_statement** `default`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L209) **return_statement** `return -1;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L212) **binary_expression** `hFile != NULL`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L212) **if_statement** `if (hFile != NULL)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L214) **call_expression** `SetFilePointer(hFile, offset, NULL, dwMoveMethod)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L214) **init_declarator** `dwSet = SetFilePointer(hFile, offset, NULL, dwMoveMethod)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L215) **binary_expression** `dwSet == INVALID_SET_FILE_POINTER`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L215) **if_statement** `if (dwSet == INVALID_SET_FILE_POINTER)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L217) **call_expression** `GetLastError()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L217) **init_declarator** `dwErr = GetLastError()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L218) **assignment_expression** `((WIN32FILE_IOWIN*)stream) -> error=(int)dwErr`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L218) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L218) **cast_expression** `(int)dwErr`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L219) **assignment_expression** `ret = -1`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L222) **assignment_expression** `ret=0`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L224) **return_statement** `return ret;`

### win32_close_file_func — [L227–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L227-L245)

`int ZCALLBACK win32_close_file_func (opaque, stream) voidpf opaque; voidpf stream;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L231) **init_declarator** `ret=-1`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L233) **binary_expression** `stream!=NULL`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L233) **if_statement** `if (stream!=NULL)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L236) **assignment_expression** `hFile = ((WIN32FILE_IOWIN*)stream) -> hf`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L236) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L237) **binary_expression** `hFile != NULL`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L237) **if_statement** `if (hFile != NULL)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L239) **call_expression** `CloseHandle(hFile)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L240) **assignment_expression** `ret=0`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L242) **call_expression** `free(stream)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L244) **return_statement** `return ret;`

### win32_error_file_func — [L247–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L247-L257)

`int ZCALLBACK win32_error_file_func (opaque, stream) voidpf opaque; voidpf stream;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L251) **init_declarator** `ret=-1`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L252) **binary_expression** `stream!=NULL`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L252) **if_statement** `if (stream!=NULL)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L254) **assignment_expression** `ret = ((WIN32FILE_IOWIN*)stream) -> error`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L254) **cast_expression** `(WIN32FILE_IOWIN*)stream`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L256) **return_statement** `return ret;`

### fill_win32_filefunc — [L259–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L259-L270)

`void fill_win32_filefunc (pzlib_filefunc_def) zlib_filefunc_def* pzlib_filefunc_def;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L262) **assignment_expression** `pzlib_filefunc_def->zopen_file = win32_open_file_func`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L263) **assignment_expression** `pzlib_filefunc_def->zread_file = win32_read_file_func`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L264) **assignment_expression** `pzlib_filefunc_def->zwrite_file = win32_write_file_func`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L265) **assignment_expression** `pzlib_filefunc_def->ztell_file = win32_tell_file_func`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L266) **assignment_expression** `pzlib_filefunc_def->zseek_file = win32_seek_file_func`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L267) **assignment_expression** `pzlib_filefunc_def->zclose_file = win32_close_file_func`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L268) **assignment_expression** `pzlib_filefunc_def->zerror_file = win32_error_file_func`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L269) **assignment_expression** `pzlib_filefunc_def->opaque=NULL`

## Call-name cross-reference candidates
- [`CloseHandle`](../../symbols/7c.md#sym-7c376981e20d6d653e0df1db5c58fa5d8bb42c5c): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L110), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L239)
- [`CreateFile`](../../symbols/8f.md#sym-8f40f57f9492b3e48f797cfcaf50c07df2a5569c): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L97)
- [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L130), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L154), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L176), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L217)
- [`ReadFile`](../../symbols/d7.md#sym-d7fd01a502310e8357802950d90a33ad1c88b094): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L128)
- [`SetFilePointer`](../../symbols/f7.md#sym-f76cd4965dcfa85b406601a5fcdb9329b928f450): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L173), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L214)
- [`WriteFile`](../../symbols/94.md#sym-94dee2fafe1d10d5ce6db659eb0c0fcb3d5842be): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L152)
- [`free`](../../symbols/4f.md#sym-4ff88aaddbd209d8026924c2cc2836b408698823): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L242)
- [`malloc`](../../symbols/da.md#sym-da9a1c48d66a548e9b603740fb063b6f9faad86c): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L108)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L26) `const char* filename,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L32) `void* buf,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L38) `const void* buf,`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L67) `const char* filename;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L83) `else`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L89) `else`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L120) `void* buf;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L143) `const void* buf;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L180) `else`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L221) `else`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L260) `zlib_filefunc_def* pzlib_filefunc_def;`

## Parser issue locations
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L24) type_identifier
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L29) type_identifier
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L35) type_identifier
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L42-L43) ERROR
- [L46–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L46-L49) ERROR
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L51) type_identifier
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L55) type_identifier
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L65) ERROR
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L117) ERROR
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L140) ERROR
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L227) ERROR
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/iowin32.c#L247) ERROR
