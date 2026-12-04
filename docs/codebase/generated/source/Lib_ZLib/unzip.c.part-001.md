# RanSource/Lib_ZLib/unzip.c — part 1

[Back to file index](unzip.c.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1) `stdio.h` — external/unresolved
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L39) `stdlib.h` — external/unresolved
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L40) `string.h` — external/unresolved
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L42) `zlib.h` — relative-exact: [RanSource/Lib_ZLib/zlib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/zlib.h)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L43) `unzip.h` — relative-exact: [RanSource/Lib_ZLib/unzip.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.h)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L46) `stddef.h` — external/unresolved
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L47) `string.h` — external/unresolved
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L48) `stdlib.h` — external/unresolved
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L53) `errno.h` — external/unresolved
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L157) `crypt.h` — relative-exact: [RanSource/Lib_ZLib/crypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h)


## Types, fields, declarations, enumerators and macros
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L41-L42) **preproc_def** `#define ZLIB_INTERNAL`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L51) **declaration** `extern int errno;`
- [L58–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L58-L59) **preproc_def** `# define local static`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L65-L66) **preproc_def** `# define CASESENSITIVITYDEFAULT_NO`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L71-L72) **preproc_def** `#define UNZ_BUFSIZE (16384)`
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L75-L76) **preproc_def** `#define UNZ_MAXFILENAMEINZIP (256)`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L79-L80) **preproc_function_def** `# define ALLOC(size) (malloc(size))`
- [L82–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L82-L83) **preproc_function_def** `# define TRYFREE(p) {if (p) free(p);}`
- [L85–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L85-L86) **preproc_def** `#define SIZECENTRALDIRITEM (0x2e)`
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L86-L87) **preproc_def** `#define SIZEZIPLOCALHEADER (0x1e)`
- [L91–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L91-L92) **declaration** `const char unz_copyright[] = "<string>";`
- [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L95-L98) **struct_specifier** `unz_file_info_internal_s`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L97) **field_declaration** `uLong offset_curfile;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L105) **field_declaration** `char *read_buffer;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L106) **field_declaration** `z_stream stream;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L108) **field_declaration** `uLong pos_in_zipfile;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L109) **field_declaration** `uLong stream_initialised;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L111) **field_declaration** `uLong offset_local_extrafield;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L112) **field_declaration** `uInt size_local_extrafield;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L113) **field_declaration** `uLong pos_local_extrafield;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L115) **field_declaration** `uLong crc32;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L116) **field_declaration** `uLong crc32_wait;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L117) **field_declaration** `uLong rest_read_compressed;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L118) **field_declaration** `uLong rest_read_uncompressed;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L119) **field_declaration** `zlib_filefunc_def z_filefunc;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L120) **field_declaration** `voidpf filestream;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L121) **field_declaration** `uLong compression_method;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L122) **field_declaration** `uLong byte_before_the_zipfile;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L123) **field_declaration** `int raw;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L131) **field_declaration** `zlib_filefunc_def z_filefunc;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L132) **field_declaration** `voidpf filestream;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L133) **field_declaration** `unz_global_info gi;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L134) **field_declaration** `uLong byte_before_the_zipfile;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L135) **field_declaration** `uLong num_file;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L136) **field_declaration** `uLong pos_in_central_dir;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L137) **field_declaration** `uLong current_file_ok;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L138) **field_declaration** `uLong central_pos;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L140) **field_declaration** `uLong size_central_dir;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L141) **field_declaration** `uLong offset_central_dir;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L144) **field_declaration** `unz_file_info cur_file_info;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L145) **field_declaration** `unz_file_info_internal cur_file_info_internal;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L146) **field_declaration** `file_in_zip_read_info_s* pfile_in_zip_read;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L148) **field_declaration** `int encrypted;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L150) **field_declaration** `unsigned long keys[3];`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L151) **field_declaration** `const unsigned long* pcrc_32_tab;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L167) **declaration** `local int`
- [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L167-L170) **declaration** `unzlocal_getByte OF(( const zlib_filefunc_def* pzlib_filefunc_def, voidpf filestream, int *pi));`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L197) **declaration** `local int`
- [L197–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L197-L200) **declaration** `unzlocal_getShort OF(( const zlib_filefunc_def* pzlib_filefunc_def, voidpf filestream, uLong *pX));`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L225) **declaration** `local int`
- [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L225-L228) **declaration** `unzlocal_getLong OF(( const zlib_filefunc_def* pzlib_filefunc_def, voidpf filestream, uLong *pX));`
- [L288–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L288-L289) **preproc_def** `#define CASESENSITIVITYDEFAULTVALUE 2`
- [L290–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L290-L291) **preproc_def** `#define CASESENSITIVITYDEFAULTVALUE 1`
- [L294–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L294-L295) **preproc_def** `#define STRCMPCASENOSENTIVEFUNCTION strcmpcasenosensitive_internal`
- [L321–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L321-L322) **preproc_def** `#define BUFREADCOMMENT (0x400)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L328) **declaration** `local uLong`
- [L328–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L328-L330) **declaration** `unzlocal_SearchCentralDir OF(( const zlib_filefunc_def* pzlib_filefunc_def, voidpf filestream));`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L567) **declaration** `local int`
- [L567–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L567-L576) **declaration** `unzlocal_GetCurrentFileInfoInternal OF((unzFile file, unz_file_info *pfile_info, unz_file_info_internal *pfile_info_internal, char *szFileName, uLong fileNameBufferSize, void *extraField, uLong extraFieldBufferSize, char *szComment, uLong commentBufferSize));`


## Conditional compilation and directives
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L41) `#define ZLIB_INTERNAL`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L45) `#ifdef STDC`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L49) `#endif`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L50) `#ifdef NO_ERRNO_H`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L52) `#else`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L54) `#endif`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L57) `#ifndef local`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L58) `# define local static`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L59) `#endif`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L63) `#ifndef CASESENSITIVITYDEFAULT_NO`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L64) `# if !defined(unix) && !defined(CASESENSITIVITYDEFAULT_YES)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L65) `# define CASESENSITIVITYDEFAULT_NO`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L66) `# endif`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L67) `#endif`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L70) `#ifndef UNZ_BUFSIZE`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L71) `#define UNZ_BUFSIZE (16384)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L72) `#endif`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L74) `#ifndef UNZ_MAXFILENAMEINZIP`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L75) `#define UNZ_MAXFILENAMEINZIP (256)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L76) `#endif`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L78) `#ifndef ALLOC`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L79) `# define ALLOC(size) (malloc(size))`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L80) `#endif`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L81) `#ifndef TRYFREE`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L82) `# define TRYFREE(p) {if (p) free(p);}`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L83) `#endif`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L85) `#define SIZECENTRALDIRITEM (0x2e)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L86) `#define SIZEZIPLOCALHEADER (0x1e)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L149) `# ifndef NOUNCRYPT`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L152) `# endif`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L156) `#ifndef NOUNCRYPT`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L158) `#endif`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L287) `#ifdef CASESENSITIVITYDEFAULT_NO`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L288) `#define CASESENSITIVITYDEFAULTVALUE 2`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L289) `#else`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L290) `#define CASESENSITIVITYDEFAULTVALUE 1`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L291) `#endif`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L293) `#ifndef STRCMPCASENOSENTIVEFUNCTION`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L294) `#define STRCMPCASENOSENTIVEFUNCTION strcmpcasenosensitive_internal`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L295) `#endif`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L320) `#ifndef BUFREADCOMMENT`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L321) `#define BUFREADCOMMENT (0x400)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L322) `#endif`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1061) `# ifndef NOUNCRYPT`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1063) `# else`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1066) `# endif`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1167) `# ifndef NOUNCRYPT`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1187) `# endif`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1287) `# ifndef NOUNCRYPT`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1296) `# endif`


## Function list
- [L172–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L172-L191) `local int unzlocal_getByte(pzlib_filefunc_def,filestream,pi) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream; int *pi;` → [`unzlocal_getByte`](../../symbols/ee.md#sym-eeb8099d3ce20025f90c16c7b74249147946fc8c)
- [L202–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L202-L223) `local int unzlocal_getShort (pzlib_filefunc_def,filestream,pX) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream; uLong *pX;` → [`unzlocal_getShort`](../../symbols/1d.md#sym-1ddd5337cb9c351bb8660ec1893ebeabecd5f5ba)
- [L230–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L230-L259) `local int unzlocal_getLong (pzlib_filefunc_def,filestream,pX) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream; uLong *pX;` → [`unzlocal_getLong`](../../symbols/3c.md#sym-3c4bd3cb5742a187de56aaf16624652b357c2517)
- [L263–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L263-L284) `local int strcmpcasenosensitive_internal (fileName1,fileName2) const char* fileName1; const char* fileName2;` → [`strcmpcasenosensitive_internal`](../../symbols/ff.md#sym-ff1a4ae246d4c0a9a5cf3e260513e711870d15cc)
- [L306–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L306-L318) `extern int ZEXPORT unzStringFileNameCompare (fileName1,fileName2,iCaseSensitivity) const char* fileName1; const char* fileName2; int iCaseSensitivity;` → [`unzStringFileNameCompare`](../../symbols/d1.md#sym-d16cab6581360fe38d2a1128ecaf755108d2f69a)
- [L332–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L332-L387) `local uLong unzlocal_SearchCentralDir(pzlib_filefunc_def,filestream) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream;` → [`unzlocal_SearchCentralDir`](../../symbols/e4.md#sym-e4f646c757eac0e9954d885b7e86bd5864504a27)
- [L398–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L398-L498) `extern unzFile ZEXPORT unzOpen2 (path, pzlib_filefunc_def) const char *path; zlib_filefunc_def* pzlib_filefunc_def;` → [`unzOpen2`](../../symbols/e3.md#sym-e316f339677fa13c95d2c921067757d006822ec8)
- [L501–505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L501-L505) `extern unzFile ZEXPORT unzOpen (path) const char *path;` → [`unzOpen`](../../symbols/fc.md#sym-fc1acf1589c65298572d94bac9ffb65d8ae66c1d)
- [L512–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L512-L526) `extern int ZEXPORT unzClose (file) unzFile file;` → [`unzClose`](../../symbols/26.md#sym-26909ed4820e73307d94037d282db22beb124b98)
- [L533–543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L533-L543) `extern int ZEXPORT unzGetGlobalInfo (file,pglobal_info) unzFile file; unz_global_info *pglobal_info;` → [`unzGetGlobalInfo`](../../symbols/91.md#sym-9188ea275b0976fbe24636fc8f41758ed28e0df0)
- [L549–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L549-L562) `local void unzlocal_DosDateToTmuDate (ulDosDate, ptm) uLong ulDosDate; tm_unz* ptm;` → [`unzlocal_DosDateToTmuDate`](../../symbols/f4.md#sym-f407d44da10a5c6514dc92721cb75e5446c97b8f)
- [L578–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L578-L736) `local int unzlocal_GetCurrentFileInfoInternal (file, pfile_info, pfile_info_internal, szFileName, fileNameBufferSize, extraField, extraFieldBufferSize, szComment, commentBufferSize) unzFile file; unz_file_info *pfile_info; unz_file_info_internal *pfile_info_internal; char *szFileName; uLong fileNameBufferSize; void *extraField; uLong extraFieldBufferSize; char *szComment; uLong commentBufferSize;` → [`unzlocal_GetCurrentFileInfoInternal`](../../symbols/fa.md#sym-fa9e00f596ced3b3363c33b1022369908946def7)
- [L745–763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L745-L763) `extern int ZEXPORT unzGetCurrentFileInfo (file, pfile_info, szFileName, fileNameBufferSize, extraField, extraFieldBufferSize, szComment, commentBufferSize) unzFile file; unz_file_info *pfile_info; char *szFileName; uLong fileNameBufferSize; void *extraField; uLong extraFieldBufferSize; char *szComment; uLong commentBufferSize;` → [`unzGetCurrentFileInfo`](../../symbols/3d.md#sym-3d8525ce141a5e2412fc1d62f28fd3a3f199d545)
- [L769–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L769-L784) `extern int ZEXPORT unzGoToFirstFile (file) unzFile file;` → [`unzGoToFirstFile`](../../symbols/c1.md#sym-c1f1e115140a376fb25031494ff9b10cfd35bff3)
- [L791–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L791-L814) `extern int ZEXPORT unzGoToNextFile (file) unzFile file;` → [`unzGoToNextFile`](../../symbols/98.md#sym-980b7b890a65b6d4b811eeb528894b8bda7fde15)
- [L825–883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L825-L883) `extern int ZEXPORT unzLocateFile (file, szFileName, iCaseSensitivity) unzFile file; const char *szFileName; int iCaseSensitivity;` → [`unzLocateFile`](../../symbols/7f.md#sym-7fb877c34c679a65200264fdc27cae235f19b267)
- [L904–920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L904-L920) `extern int ZEXPORT unzGetFilePos(file, file_pos) unzFile file; unz_file_pos* file_pos;` → [`unzGetFilePos`](../../symbols/ee.md#sym-ee012bc61bfb4c20912cebcfb0a47d13dc158a47)
- [L922–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L922-L944) `extern int ZEXPORT unzGoToFilePos(file, file_pos) unzFile file; unz_file_pos* file_pos;` → [`unzGoToFilePos`](../../symbols/43.md#sym-433ac153dc71b68954b56f16249a09d87ebec8f0)
- [L958–1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L958-L1042) `local int unzlocal_CheckCurrentFileCoherencyHeader (s,piSizeVar, poffset_local_extrafield, psize_local_extrafield) unz_s* s; uInt* piSizeVar; uLong *poffset_local_extrafield; uInt *psize_local_extrafield;` → [`unzlocal_CheckCurrentFileCoherencyHeader`](../../symbols/76.md#sym-76bc0cac9d34d7888df60cd761c75595a6a7734f)
- [L1048–1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1048-L1191) `extern int ZEXPORT unzOpenCurrentFile3 (file, method, level, raw, password) unzFile file; int* method; int* level; int raw; const char* password;` → [`unzOpenCurrentFile3`](../../symbols/43.md#sym-43a4c9391857d9a36b6da2c02e25a373907d7634)
- [L1193–1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1193-L1197) `extern int ZEXPORT unzOpenCurrentFile (file) unzFile file;` → [`unzOpenCurrentFile`](../../symbols/ca.md#sym-ca718bd332dfbb4499e09664a0cdcd09dfd3e82d)
- [L1199–1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1199-L1204) `extern int ZEXPORT unzOpenCurrentFilePassword (file, password) unzFile file; const char* password;` → [`unzOpenCurrentFilePassword`](../../symbols/db.md#sym-dbe8dfdf7178ec6ca701bdaaf944578a16773b8f)
- [L1206–1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1206-L1213) `extern int ZEXPORT unzOpenCurrentFile2 (file,method,level,raw) unzFile file; int* method; int* level; int raw;` → [`unzOpenCurrentFile2`](../../symbols/46.md#sym-468287d3d15d6cdfd6f8c7a5196165a3fa87adba)
- [L1225–1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1225-L1380) `extern int ZEXPORT unzReadCurrentFile (file, buf, len) unzFile file; voidp buf; unsigned len;` → [`unzReadCurrentFile`](../../symbols/fb.md#sym-fb67bed092871c3d1b30291a62d35ad268526eac)
- [L1386–1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1386-L1400) `extern z_off_t ZEXPORT unztell (file) unzFile file;` → [`unztell`](../../symbols/95.md#sym-9564b56ba30b1eefd7e6b5c33468413e3ebfa6d6)
- [L1406–1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1406-L1423) `extern int ZEXPORT unzeof (file) unzFile file;` → [`ZEXPORT`](../../symbols/de.md#sym-ded1c401c6d2ee9d4cd1b9fe0689c2802c657fc6)
- [L1439–1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1439-L1484) `extern int ZEXPORT unzGetLocalExtrafield (file,buf,len) unzFile file; voidp buf; unsigned len;` → [`unzGetLocalExtrafield`](../../symbols/7d.md#sym-7daa03e3b933e830895fff3972139dc82a3acc76)
- [L1490–1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1490-L1525) `extern int ZEXPORT unzCloseCurrentFile (file) unzFile file;` → [`unzCloseCurrentFile`](../../symbols/42.md#sym-42fe0a7cb9b8d0d11385478f26d186951de318f5)
- [L1533–1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1533-L1562) `extern int ZEXPORT unzGetGlobalComment (file, szComment, uSizeBuf) unzFile file; char *szComment; uLong uSizeBuf;` → [`unzGetGlobalComment`](../../symbols/37.md#sym-377f7e9edb1f323cceeea6dd2db53d67b0137490)
- [L1565–1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1565-L1579) `extern uLong ZEXPORT unzGetOffset (file) unzFile file;` → [`unzGetOffset`](../../symbols/4e.md#sym-4eaac1fd7c13e2bba9ff4bbf9e244bcf139fce70)
- [L1581–1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1581-L1599) `extern int ZEXPORT unzSetOffset (file, pos) unzFile file; uLong pos;` → [`unzSetOffset`](../../symbols/47.md#sym-478e3d57b56e36d2ef7f7ea52ecda8d3c0871218)


### unzlocal_getByte — [L172–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L172-L191)

`local int unzlocal_getByte(pzlib_filefunc_def,filestream,pi) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream; int *pi;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L178) **call_expression** `ZREAD(*pzlib_filefunc_def,filestream,&c,1)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L178) **cast_expression** `(int)ZREAD(*pzlib_filefunc_def,filestream,&c,1)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L178) **init_declarator** `err = (int)ZREAD(*pzlib_filefunc_def,filestream,&c,1)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L179) **binary_expression** `err==1`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L179) **if_statement** `if (err==1)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L181) **assignment_expression** `*pi = (int)c`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L181) **cast_expression** `(int)c`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L182) **return_statement** `return UNZ_OK;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L186) **call_expression** `ZERROR(*pzlib_filefunc_def,filestream)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L186) **if_statement** `if (ZERROR(*pzlib_filefunc_def,filestream))`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L187) **return_statement** `return UNZ_ERRNO;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L189) **return_statement** `return UNZ_EOF;`


### unzlocal_getShort — [L202–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L202-L223)

`local int unzlocal_getShort (pzlib_filefunc_def,filestream,pX) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream; uLong *pX;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L211) **assignment_expression** `err = unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L211) **call_expression** `unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L212) **assignment_expression** `x = (uLong)i`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L212) **cast_expression** `(uLong)i`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L214) **binary_expression** `err==UNZ_OK`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L214) **if_statement** `if (err==UNZ_OK)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L215) **assignment_expression** `err = unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L215) **call_expression** `unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L216) **assignment_expression** `x += ((uLong)i)<<8`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L216) **binary_expression** `((uLong)i)<<8`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L216) **cast_expression** `(uLong)i`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L218) **binary_expression** `err==UNZ_OK`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L218) **if_statement** `if (err==UNZ_OK)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L219) **assignment_expression** `*pX = x`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L221) **assignment_expression** `*pX = 0`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L222) **return_statement** `return err;`


### unzlocal_getLong — [L230–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L230-L259)

`local int unzlocal_getLong (pzlib_filefunc_def,filestream,pX) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream; uLong *pX;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L239) **assignment_expression** `err = unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L239) **call_expression** `unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L240) **assignment_expression** `x = (uLong)i`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L240) **cast_expression** `(uLong)i`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L242) **binary_expression** `err==UNZ_OK`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L242) **if_statement** `if (err==UNZ_OK)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L243) **assignment_expression** `err = unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L243) **call_expression** `unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L244) **assignment_expression** `x += ((uLong)i)<<8`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L244) **binary_expression** `((uLong)i)<<8`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L244) **cast_expression** `(uLong)i`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L246) **binary_expression** `err==UNZ_OK`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L246) **if_statement** `if (err==UNZ_OK)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L247) **assignment_expression** `err = unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L247) **call_expression** `unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L248) **assignment_expression** `x += ((uLong)i)<<16`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L248) **binary_expression** `((uLong)i)<<16`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L248) **cast_expression** `(uLong)i`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L250) **binary_expression** `err==UNZ_OK`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L250) **if_statement** `if (err==UNZ_OK)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L251) **assignment_expression** `err = unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L251) **call_expression** `unzlocal_getByte(pzlib_filefunc_def,filestream,&i)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L252) **assignment_expression** `x += ((uLong)i)<<24`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L252) **binary_expression** `((uLong)i)<<24`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L252) **cast_expression** `(uLong)i`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L254) **binary_expression** `err==UNZ_OK`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L254) **if_statement** `if (err==UNZ_OK)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L255) **assignment_expression** `*pX = x`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L257) **assignment_expression** `*pX = 0`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L258) **return_statement** `return err;`


### strcmpcasenosensitive_internal — [L263–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L263-L284)

`local int strcmpcasenosensitive_internal (fileName1,fileName2) const char* fileName1; const char* fileName2;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L267) **for_statement** `for (;;)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L269) **init_declarator** `c1=*(fileName1++)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L269) **update_expression** `fileName1++`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L270) **init_declarator** `c2=*(fileName2++)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L270) **update_expression** `fileName2++`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L271) **binary_expression** `(c1>="<string>") && (c1<="<string>")`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L271) **binary_expression** `c1<="<string>"`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L271) **binary_expression** `c1>="<string>"`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L271) **if_statement** `if ((c1>="<string>") && (c1<="<string>"))`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L272) **assignment_expression** `c1 -= 0x20`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L273) **binary_expression** `(c2>="<string>") && (c2<="<string>")`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L273) **binary_expression** `c2<="<string>"`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L273) **binary_expression** `c2>="<string>"`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L273) **if_statement** `if ((c2>="<string>") && (c2<="<string>"))`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L274) **assignment_expression** `c2 -= 0x20`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L275) **binary_expression** `c1=="<string>"`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L275) **if_statement** `if (c1=="<string>")`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L276) **binary_expression** `c2=="<string>"`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L276) **conditional_expression** `(c2=="<string>") ? 0 : -1`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L276) **return_statement** `return ((c2=="<string>") ? 0 : -1);`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L277) **binary_expression** `c2=="<string>"`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L277) **if_statement** `if (c2=="<string>")`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L278) **return_statement** `return 1;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L279) **binary_expression** `c1<c2`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L279) **if_statement** `if (c1<c2)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L280) **return_statement** `return -1;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L281) **binary_expression** `c1>c2`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L281) **if_statement** `if (c1>c2)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L282) **return_statement** `return 1;`


### unzStringFileNameCompare — [L306–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L306-L318)

`extern int ZEXPORT unzStringFileNameCompare (fileName1,fileName2,iCaseSensitivity) const char* fileName1; const char* fileName2; int iCaseSensitivity;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L311) **binary_expression** `iCaseSensitivity==0`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L311) **if_statement** `if (iCaseSensitivity==0)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L312) **assignment_expression** `iCaseSensitivity=CASESENSITIVITYDEFAULTVALUE`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L314) **binary_expression** `iCaseSensitivity==1`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L314) **if_statement** `if (iCaseSensitivity==1)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L315) **call_expression** `strcmp(fileName1,fileName2)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L315) **return_statement** `return strcmp(fileName1,fileName2);`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L317) **call_expression** `STRCMPCASENOSENTIVEFUNCTION(fileName1,fileName2)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L317) **return_statement** `return STRCMPCASENOSENTIVEFUNCTION(fileName1,fileName2);`


### unzlocal_SearchCentralDir — [L332–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L332-L387)

`local uLong unzlocal_SearchCentralDir(pzlib_filefunc_def,filestream) const zlib_filefunc_def* pzlib_filefunc_def; voidpf filestream;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L339) **init_declarator** `uMaxBack=0xffff`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L340) **init_declarator** `uPosFound=0`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L342) **binary_expression** `ZSEEK(*pzlib_filefunc_def,filestream,0,ZLIB_FILEFUNC_SEEK_END) != 0`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L342) **call_expression** `ZSEEK(*pzlib_filefunc_def,filestream,0,ZLIB_FILEFUNC_SEEK_END)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L342) **if_statement** `if (ZSEEK(*pzlib_filefunc_def,filestream,0,ZLIB_FILEFUNC_SEEK_END) != 0)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L343) **return_statement** `return 0;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L346) **assignment_expression** `uSizeFile = ZTELL(*pzlib_filefunc_def,filestream)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L346) **call_expression** `ZTELL(*pzlib_filefunc_def,filestream)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L348) **binary_expression** `uMaxBack>uSizeFile`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L348) **if_statement** `if (uMaxBack>uSizeFile)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L349) **assignment_expression** `uMaxBack = uSizeFile`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L351) **assignment_expression** `buf = (unsigned char*)ALLOC(BUFREADCOMMENT+4)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L351) **binary_expression** `BUFREADCOMMENT+4`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L351) **call_expression** `ALLOC(BUFREADCOMMENT+4)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L351) **cast_expression** `(unsigned char*)ALLOC(BUFREADCOMMENT+4)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L352) **binary_expression** `buf==NULL`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L352) **if_statement** `if (buf==NULL)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L353) **return_statement** `return 0;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L355) **assignment_expression** `uBackRead = 4`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L356) **binary_expression** `uBackRead<uMaxBack`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L356) **while_statement** `while (uBackRead<uMaxBack)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L360) **binary_expression** `uBackRead+BUFREADCOMMENT`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L360) **binary_expression** `uBackRead+BUFREADCOMMENT>uMaxBack`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L360) **if_statement** `if (uBackRead+BUFREADCOMMENT>uMaxBack)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L361) **assignment_expression** `uBackRead = uMaxBack`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L363) **assignment_expression** `uBackRead+=BUFREADCOMMENT`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L364) **assignment_expression** `uReadPos = uSizeFile-uBackRead`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L364) **binary_expression** `uSizeFile-uBackRead`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L366) **binary_expression** `(BUFREADCOMMENT+4) < (uSizeFile-uReadPos)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L366) **binary_expression** `BUFREADCOMMENT+4`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L366) **binary_expression** `uSizeFile-uReadPos`
- [L366–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L366-L367) **assignment_expression** `uReadSize = ((BUFREADCOMMENT+4) < (uSizeFile-uReadPos)) ? (BUFREADCOMMENT+4) : (uSizeFile-uReadPos)`
- [L366–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L366-L367) **conditional_expression** `((BUFREADCOMMENT+4) < (uSizeFile-uReadPos)) ? (BUFREADCOMMENT+4) : (uSizeFile-uReadPos)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L367) **binary_expression** `BUFREADCOMMENT+4`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L367) **binary_expression** `uSizeFile-uReadPos`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L368) **binary_expression** `ZSEEK(*pzlib_filefunc_def,filestream,uReadPos,ZLIB_FILEFUNC_SEEK_SET)!=0`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L368) **call_expression** `ZSEEK(*pzlib_filefunc_def,filestream,uReadPos,ZLIB_FILEFUNC_SEEK_SET)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L368) **if_statement** `if (ZSEEK(*pzlib_filefunc_def,filestream,uReadPos,ZLIB_FILEFUNC_SEEK_SET)!=0)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L369) **break_statement** `break;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L371) **binary_expression** `ZREAD(*pzlib_filefunc_def,filestream,buf,uReadSize)!=uReadSize`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L371) **call_expression** `ZREAD(*pzlib_filefunc_def,filestream,buf,uReadSize)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L371) **if_statement** `if (ZREAD(*pzlib_filefunc_def,filestream,buf,uReadSize)!=uReadSize)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L372) **break_statement** `break;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L374) **assignment_expression** `i=(int)uReadSize-3`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L374) **binary_expression** `(i--)>0`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L374) **binary_expression** `(int)uReadSize-3`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L374) **cast_expression** `(int)uReadSize`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L374) **for_statement** `for (i=(int)uReadSize-3; (i--)>0;)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L374) **update_expression** `i--`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375) **binary_expression** `((*(buf+i))==0x50) && ((*(buf+i+1))==0x4b)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375) **binary_expression** `(*(buf+i))==0x50`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375) **binary_expression** `(*(buf+i+1))==0x4b`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375) **binary_expression** `buf+i`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375) **binary_expression** `buf+i+1`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375) **if_statement** `if (((*(buf+i))==0x50) && ((*(buf+i+1))==0x4b) && ((*(buf+i+2))==0x05) && ((*(buf+i+3))==0x06))`
- [L375–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375-L376) **binary_expression** `((*(buf+i))==0x50) && ((*(buf+i+1))==0x4b) && ((*(buf+i+2))==0x05)`
- [L375–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L375-L376) **binary_expression** `((*(buf+i))==0x50) && ((*(buf+i+1))==0x4b) && ((*(buf+i+2))==0x05) && ((*(buf+i+3))==0x06)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L376) **binary_expression** `(*(buf+i+2))==0x05`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L376) **binary_expression** `(*(buf+i+3))==0x06`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L376) **binary_expression** `buf+i`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L376) **binary_expression** `buf+i+2`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L376) **binary_expression** `buf+i+3`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L378) **assignment_expression** `uPosFound = uReadPos+i`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L378) **binary_expression** `uReadPos+i`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L379) **break_statement** `break;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L382) **binary_expression** `uPosFound!=0`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L382) **if_statement** `if (uPosFound!=0)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L383) **break_statement** `break;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L385) **call_expression** `TRYFREE(buf)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L386) **return_statement** `return uPosFound;`


### unzOpen2 — [L398–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L398-L498)

`extern unzFile ZEXPORT unzOpen2 (path, pzlib_filefunc_def) const char *path; zlib_filefunc_def* pzlib_filefunc_def;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L414) **init_declarator** `err=UNZ_OK`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L416) **binary_expression** `unz_copyright[0]!="<string>"`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L416) **if_statement** `if (unz_copyright[0]!="<string>")`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L417) **return_statement** `return NULL;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L419) **binary_expression** `pzlib_filefunc_def==NULL`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L419) **if_statement** `if (pzlib_filefunc_def==NULL)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L420) **call_expression** `fill_fopen_filefunc(&us.z_filefunc)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L422) **assignment_expression** `us.z_filefunc = *pzlib_filefunc_def`
- [L424–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L424-L427) **assignment_expression** `us.filestream= (*(us.z_filefunc.zopen_file))(us.z_filefunc.opaque, path, ZLIB_FILEFUNC_MODE_READ \| ZLIB_FILEFUNC_MODE_EXISTING)`
- [L424–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L424-L427) **call_expression** `(*(us.z_filefunc.zopen_file))(us.z_filefunc.opaque, path, ZLIB_FILEFUNC_MODE_READ \| ZLIB_FILEFUNC_MODE_EXISTING)`
- [L426–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L426-L427) **binary_expression** `ZLIB_FILEFUNC_MODE_READ \| ZLIB_FILEFUNC_MODE_EXISTING`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L428) **binary_expression** `us.filestream==NULL`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L428) **if_statement** `if (us.filestream==NULL)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L429) **return_statement** `return NULL;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L431) **assignment_expression** `central_pos = unzlocal_SearchCentralDir(&us.z_filefunc,us.filestream)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L431) **call_expression** `unzlocal_SearchCentralDir(&us.z_filefunc,us.filestream)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L432) **binary_expression** `central_pos==0`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L432) **if_statement** `if (central_pos==0)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L433) **assignment_expression** `err=UNZ_ERRNO`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L435) **if_statement** `if (ZSEEK(us.z_filefunc, us.filestream, central_pos,ZLIB_FILEFUNC_SEEK_SET)!=0)`
- [L435–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L435-L436) **binary_expression** `ZSEEK(us.z_filefunc, us.filestream, central_pos,ZLIB_FILEFUNC_SEEK_SET)!=0`
- [L435–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L435-L436) **call_expression** `ZSEEK(us.z_filefunc, us.filestream, central_pos,ZLIB_FILEFUNC_SEEK_SET)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L437) **assignment_expression** `err=UNZ_ERRNO`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L440) **binary_expression** `unzlocal_getLong(&us.z_filefunc, us.filestream,&uL)!=UNZ_OK`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L440) **call_expression** `unzlocal_getLong(&us.z_filefunc, us.filestream,&uL)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L440) **if_statement** `if (unzlocal_getLong(&us.z_filefunc, us.filestream,&uL)!=UNZ_OK)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L441) **assignment_expression** `err=UNZ_ERRNO`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L444) **binary_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&number_disk)!=UNZ_OK`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L444) **call_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&number_disk)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L444) **if_statement** `if (unzlocal_getShort(&us.z_filefunc, us.filestream,&number_disk)!=UNZ_OK)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L445) **assignment_expression** `err=UNZ_ERRNO`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L448) **binary_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&number_disk_with_CD)!=UNZ_OK`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L448) **call_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&number_disk_with_CD)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L448) **if_statement** `if (unzlocal_getShort(&us.z_filefunc, us.filestream,&number_disk_with_CD)!=UNZ_OK)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L449) **assignment_expression** `err=UNZ_ERRNO`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L452) **binary_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&us.gi.number_entry)!=UNZ_OK`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L452) **call_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&us.gi.number_entry)`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L452) **if_statement** `if (unzlocal_getShort(&us.z_filefunc, us.filestream,&us.gi.number_entry)!=UNZ_OK)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L453) **assignment_expression** `err=UNZ_ERRNO`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L456) **binary_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&number_entry_CD)!=UNZ_OK`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L456) **call_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&number_entry_CD)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L456) **if_statement** `if (unzlocal_getShort(&us.z_filefunc, us.filestream,&number_entry_CD)!=UNZ_OK)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L457) **assignment_expression** `err=UNZ_ERRNO`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L459) **binary_expression** `number_entry_CD!=us.gi.number_entry`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L459) **if_statement** `if ((number_entry_CD!=us.gi.number_entry) \|\| (number_disk_with_CD!=0) \|\| (number_disk!=0))`
- [L459–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L459-L460) **binary_expression** `(number_entry_CD!=us.gi.number_entry) \|\| (number_disk_with_CD!=0)`
- [L459–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L459-L461) **binary_expression** `(number_entry_CD!=us.gi.number_entry) \|\| (number_disk_with_CD!=0) \|\| (number_disk!=0)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L460) **binary_expression** `number_disk_with_CD!=0`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L461) **binary_expression** `number_disk!=0`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L462) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L465) **binary_expression** `unzlocal_getLong(&us.z_filefunc, us.filestream,&us.size_central_dir)!=UNZ_OK`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L465) **call_expression** `unzlocal_getLong(&us.z_filefunc, us.filestream,&us.size_central_dir)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L465) **if_statement** `if (unzlocal_getLong(&us.z_filefunc, us.filestream,&us.size_central_dir)!=UNZ_OK)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L466) **assignment_expression** `err=UNZ_ERRNO`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L470) **binary_expression** `unzlocal_getLong(&us.z_filefunc, us.filestream,&us.offset_central_dir)!=UNZ_OK`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L470) **call_expression** `unzlocal_getLong(&us.z_filefunc, us.filestream,&us.offset_central_dir)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L470) **if_statement** `if (unzlocal_getLong(&us.z_filefunc, us.filestream,&us.offset_central_dir)!=UNZ_OK)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L471) **assignment_expression** `err=UNZ_ERRNO`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L474) **binary_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&us.gi.size_comment)!=UNZ_OK`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L474) **call_expression** `unzlocal_getShort(&us.z_filefunc, us.filestream,&us.gi.size_comment)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L474) **if_statement** `if (unzlocal_getShort(&us.z_filefunc, us.filestream,&us.gi.size_comment)!=UNZ_OK)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L475) **assignment_expression** `err=UNZ_ERRNO`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L477) **binary_expression** `central_pos<us.offset_central_dir+us.size_central_dir`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L477) **binary_expression** `us.offset_central_dir+us.size_central_dir`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L477) **if_statement** `if ((central_pos<us.offset_central_dir+us.size_central_dir) && (err==UNZ_OK))`
- [L477–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L477-L478) **binary_expression** `(central_pos<us.offset_central_dir+us.size_central_dir) && (err==UNZ_OK)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L478) **binary_expression** `err==UNZ_OK`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L479) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L481) **binary_expression** `err!=UNZ_OK`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L481) **if_statement** `if (err!=UNZ_OK)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L483) **call_expression** `ZCLOSE(us.z_filefunc, us.filestream)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L484) **return_statement** `return NULL;`
- [L487–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L487-L488) **assignment_expression** `us.byte_before_the_zipfile = central_pos - (us.offset_central_dir+us.size_central_dir)`
- [L487–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L487-L488) **binary_expression** `central_pos - (us.offset_central_dir+us.size_central_dir)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L488) **binary_expression** `us.offset_central_dir+us.size_central_dir`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L489) **assignment_expression** `us.central_pos = central_pos`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L490) **assignment_expression** `us.pfile_in_zip_read = NULL`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L491) **assignment_expression** `us.encrypted = 0`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L494) **assignment_expression** `s=(unz_s*)ALLOC(sizeof(unz_s))`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L494) **call_expression** `ALLOC(sizeof(unz_s))`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L494) **cast_expression** `(unz_s*)ALLOC(sizeof(unz_s))`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L494) **sizeof_expression** `sizeof(unz_s)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L495) **assignment_expression** `*s=us`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L496) **call_expression** `unzGoToFirstFile((unzFile)s)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L496) **cast_expression** `(unzFile)s`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L497) **cast_expression** `(unzFile)s`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L497) **return_statement** `return (unzFile)s;`


### unzOpen — [L501–505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L501-L505)

`extern unzFile ZEXPORT unzOpen (path) const char *path;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L504) **call_expression** `unzOpen2(path, NULL)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L504) **return_statement** `return unzOpen2(path, NULL);`


### unzClose — [L512–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L512-L526)

`extern int ZEXPORT unzClose (file) unzFile file;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L516) **binary_expression** `file==NULL`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L516) **if_statement** `if (file==NULL)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L517) **return_statement** `return UNZ_PARAMERROR;`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L518) **assignment_expression** `s=(unz_s*)file`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L518) **cast_expression** `(unz_s*)file`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L520) **binary_expression** `s->pfile_in_zip_read!=NULL`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L520) **if_statement** `if (s->pfile_in_zip_read!=NULL)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L521) **call_expression** `unzCloseCurrentFile(file)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L523) **call_expression** `ZCLOSE(s->z_filefunc, s->filestream)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L524) **call_expression** `TRYFREE(s)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L525) **return_statement** `return UNZ_OK;`


### unzGetGlobalInfo — [L533–543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L533-L543)

`extern int ZEXPORT unzGetGlobalInfo (file,pglobal_info) unzFile file; unz_global_info *pglobal_info;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L538) **binary_expression** `file==NULL`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L538) **if_statement** `if (file==NULL)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L539) **return_statement** `return UNZ_PARAMERROR;`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L540) **assignment_expression** `s=(unz_s*)file`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L540) **cast_expression** `(unz_s*)file`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L541) **assignment_expression** `*pglobal_info=s->gi`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L542) **return_statement** `return UNZ_OK;`


### unzlocal_DosDateToTmuDate — [L549–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L549-L562)

`local void unzlocal_DosDateToTmuDate (ulDosDate, ptm) uLong ulDosDate; tm_unz* ptm;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L554) **assignment_expression** `uDate = (uLong)(ulDosDate>>16)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L554) **binary_expression** `ulDosDate>>16`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L554) **call_expression** `(uLong)(ulDosDate>>16)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L555) **assignment_expression** `ptm->tm_mday = (uInt)(uDate&0x1f)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L555) **binary_expression** `uDate&0x1f`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L555) **call_expression** `(uInt)(uDate&0x1f)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L556) **assignment_expression** `ptm->tm_mon = (uInt)((((uDate)&0x1E0)/0x20)-1)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L556) **binary_expression** `(((uDate)&0x1E0)/0x20)-1`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L556) **binary_expression** `((uDate)&0x1E0)/0x20`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L556) **binary_expression** `(uDate)&0x1E0`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L556) **call_expression** `(uInt)((((uDate)&0x1E0)/0x20)-1)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L557) **assignment_expression** `ptm->tm_year = (uInt)(((uDate&0x0FE00)/0x0200)+1980)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L557) **binary_expression** `((uDate&0x0FE00)/0x0200)+1980`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L557) **binary_expression** `(uDate&0x0FE00)/0x0200`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L557) **binary_expression** `uDate&0x0FE00`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L557) **call_expression** `(uInt)(((uDate&0x0FE00)/0x0200)+1980)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L559) **assignment_expression** `ptm->tm_hour = (uInt) ((ulDosDate &0xF800)/0x800)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L559) **binary_expression** `(ulDosDate &0xF800)/0x800`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L559) **binary_expression** `ulDosDate &0xF800`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L559) **call_expression** `(uInt) ((ulDosDate &0xF800)/0x800)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L560) **assignment_expression** `ptm->tm_min = (uInt) ((ulDosDate&0x7E0)/0x20)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L560) **binary_expression** `(ulDosDate&0x7E0)/0x20`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L560) **binary_expression** `ulDosDate&0x7E0`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L560) **call_expression** `(uInt) ((ulDosDate&0x7E0)/0x20)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L561) **assignment_expression** `ptm->tm_sec = (uInt) (2*(ulDosDate&0x1f))`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L561) **binary_expression** `2*(ulDosDate&0x1f)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L561) **binary_expression** `ulDosDate&0x1f`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L561) **call_expression** `(uInt) (2*(ulDosDate&0x1f))`


### unzlocal_GetCurrentFileInfoInternal — [L578–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L578-L736)

`local int unzlocal_GetCurrentFileInfoInternal (file, pfile_info, pfile_info_internal, szFileName, fileNameBufferSize, extraField, extraFieldBufferSize, szComment, commentBufferSize) unzFile file; unz_file_info *pfile_info; unz_file_info_internal *pfile_info_internal; char *szFileName; uLong fileNameBufferSize; void *extraField; uLong extraFieldBufferSize; char *szComment; uLong commentBufferSize;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L597) **init_declarator** `err=UNZ_OK`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L599) **init_declarator** `lSeek=0`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L601) **binary_expression** `file==NULL`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L601) **if_statement** `if (file==NULL)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L602) **return_statement** `return UNZ_PARAMERROR;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L603) **assignment_expression** `s=(unz_s*)file`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L603) **cast_expression** `(unz_s*)file`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L604) **if_statement** `if (ZSEEK(s->z_filefunc, s->filestream, s->pos_in_central_dir+s->byte_before_the_zipfile, ZLIB_FILEFUNC_SEEK_SET)!=0)`
- [L604–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L604-L606) **binary_expression** `ZSEEK(s->z_filefunc, s->filestream, s->pos_in_central_dir+s->byte_before_the_zipfile, ZLIB_FILEFUNC_SEEK_SET)!=0`
- [L604–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L604-L606) **call_expression** `ZSEEK(s->z_filefunc, s->filestream, s->pos_in_central_dir+s->byte_before_the_zipfile, ZLIB_FILEFUNC_SEEK_SET)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L605) **binary_expression** `s->pos_in_central_dir+s->byte_before_the_zipfile`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L607) **assignment_expression** `err=UNZ_ERRNO`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L611) **binary_expression** `err==UNZ_OK`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L611) **if_statement** `if (err==UNZ_OK)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L612) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uMagic) != UNZ_OK`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L612) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uMagic)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L612) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&uMagic) != UNZ_OK)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L613) **assignment_expression** `err=UNZ_ERRNO`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L614) **binary_expression** `uMagic!=0x02014b50`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L614) **if_statement** `if (uMagic!=0x02014b50)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L615) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L617) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.version) != UNZ_OK`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L617) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.version)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L617) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.version) != UNZ_OK)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L618) **assignment_expression** `err=UNZ_ERRNO`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L620) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.version_needed) != UNZ_OK`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L620) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.version_needed)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L620) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.version_needed) != UNZ_OK)`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L621) **assignment_expression** `err=UNZ_ERRNO`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L623) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.flag) != UNZ_OK`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L623) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.flag)`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L623) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.flag) != UNZ_OK)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L624) **assignment_expression** `err=UNZ_ERRNO`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L626) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.compression_method) != UNZ_OK`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L626) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.compression_method)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L626) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.compression_method) != UNZ_OK)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L627) **assignment_expression** `err=UNZ_ERRNO`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L629) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.dosDate) != UNZ_OK`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L629) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.dosDate)`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L629) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.dosDate) != UNZ_OK)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L630) **assignment_expression** `err=UNZ_ERRNO`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L632) **call_expression** `unzlocal_DosDateToTmuDate(file_info.dosDate,&file_info.tmu_date)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L634) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.crc) != UNZ_OK`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L634) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.crc)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L634) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.crc) != UNZ_OK)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L635) **assignment_expression** `err=UNZ_ERRNO`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L637) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.compressed_size) != UNZ_OK`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L637) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.compressed_size)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L637) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.compressed_size) != UNZ_OK)`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L638) **assignment_expression** `err=UNZ_ERRNO`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L640) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.uncompressed_size) != UNZ_OK`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L640) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.uncompressed_size)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L640) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.uncompressed_size) != UNZ_OK)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L641) **assignment_expression** `err=UNZ_ERRNO`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L643) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_filename) != UNZ_OK`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L643) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_filename)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L643) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_filename) != UNZ_OK)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L644) **assignment_expression** `err=UNZ_ERRNO`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L646) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_file_extra) != UNZ_OK`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L646) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_file_extra)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L646) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_file_extra) != UNZ_OK)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L647) **assignment_expression** `err=UNZ_ERRNO`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L649) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_file_comment) != UNZ_OK`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L649) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_file_comment)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L649) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.size_file_comment) != UNZ_OK)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L650) **assignment_expression** `err=UNZ_ERRNO`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L652) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.disk_num_start) != UNZ_OK`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L652) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.disk_num_start)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L652) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.disk_num_start) != UNZ_OK)`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L653) **assignment_expression** `err=UNZ_ERRNO`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L655) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.internal_fa) != UNZ_OK`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L655) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.internal_fa)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L655) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&file_info.internal_fa) != UNZ_OK)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L656) **assignment_expression** `err=UNZ_ERRNO`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L658) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.external_fa) != UNZ_OK`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L658) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.external_fa)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L658) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info.external_fa) != UNZ_OK)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L659) **assignment_expression** `err=UNZ_ERRNO`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L661) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info_internal.offset_curfile) != UNZ_OK`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L661) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info_internal.offset_curfile)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L661) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&file_info_internal.offset_curfile) != UNZ_OK)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L662) **assignment_expression** `err=UNZ_ERRNO`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L664) **assignment_expression** `lSeek+=file_info.size_filename`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L665) **binary_expression** `(err==UNZ_OK) && (szFileName!=NULL)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L665) **binary_expression** `err==UNZ_OK`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L665) **binary_expression** `szFileName!=NULL`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L665) **if_statement** `if ((err==UNZ_OK) && (szFileName!=NULL))`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L668) **binary_expression** `file_info.size_filename<fileNameBufferSize`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L668) **if_statement** `if (file_info.size_filename<fileNameBufferSize)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L670) **assignment_expression** `*(szFileName+file_info.size_filename)="<string>"`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L670) **binary_expression** `szFileName+file_info.size_filename`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L671) **assignment_expression** `uSizeRead = file_info.size_filename`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L674) **assignment_expression** `uSizeRead = fileNameBufferSize`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L676) **binary_expression** `(file_info.size_filename>0) && (fileNameBufferSize>0)`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L676) **binary_expression** `fileNameBufferSize>0`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L676) **binary_expression** `file_info.size_filename>0`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L676) **if_statement** `if ((file_info.size_filename>0) && (fileNameBufferSize>0))`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L677) **binary_expression** `ZREAD(s->z_filefunc, s->filestream,szFileName,uSizeRead)!=uSizeRead`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L677) **call_expression** `ZREAD(s->z_filefunc, s->filestream,szFileName,uSizeRead)`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L677) **if_statement** `if (ZREAD(s->z_filefunc, s->filestream,szFileName,uSizeRead)!=uSizeRead)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L678) **assignment_expression** `err=UNZ_ERRNO`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L679) **assignment_expression** `lSeek -= uSizeRead`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L683) **binary_expression** `(err==UNZ_OK) && (extraField!=NULL)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L683) **binary_expression** `err==UNZ_OK`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L683) **binary_expression** `extraField!=NULL`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L683) **if_statement** `if ((err==UNZ_OK) && (extraField!=NULL))`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L686) **binary_expression** `file_info.size_file_extra<extraFieldBufferSize`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L686) **if_statement** `if (file_info.size_file_extra<extraFieldBufferSize)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L687) **assignment_expression** `uSizeRead = file_info.size_file_extra`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L689) **assignment_expression** `uSizeRead = extraFieldBufferSize`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L691) **binary_expression** `lSeek!=0`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L691) **if_statement** `if (lSeek!=0)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L692) **binary_expression** `ZSEEK(s->z_filefunc, s->filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)==0`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L692) **call_expression** `ZSEEK(s->z_filefunc, s->filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L692) **if_statement** `if (ZSEEK(s->z_filefunc, s->filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)==0)`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L693) **assignment_expression** `lSeek=0`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L695) **assignment_expression** `err=UNZ_ERRNO`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L696) **binary_expression** `(file_info.size_file_extra>0) && (extraFieldBufferSize>0)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L696) **binary_expression** `extraFieldBufferSize>0`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L696) **binary_expression** `file_info.size_file_extra>0`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L696) **if_statement** `if ((file_info.size_file_extra>0) && (extraFieldBufferSize>0))`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L697) **binary_expression** `ZREAD(s->z_filefunc, s->filestream,extraField,uSizeRead)!=uSizeRead`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L697) **call_expression** `ZREAD(s->z_filefunc, s->filestream,extraField,uSizeRead)`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L697) **if_statement** `if (ZREAD(s->z_filefunc, s->filestream,extraField,uSizeRead)!=uSizeRead)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L698) **assignment_expression** `err=UNZ_ERRNO`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L699) **assignment_expression** `lSeek += file_info.size_file_extra - uSizeRead`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L699) **binary_expression** `file_info.size_file_extra - uSizeRead`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L702) **assignment_expression** `lSeek+=file_info.size_file_extra`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L705) **binary_expression** `(err==UNZ_OK) && (szComment!=NULL)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L705) **binary_expression** `err==UNZ_OK`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L705) **binary_expression** `szComment!=NULL`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L705) **if_statement** `if ((err==UNZ_OK) && (szComment!=NULL))`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L708) **binary_expression** `file_info.size_file_comment<commentBufferSize`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L708) **if_statement** `if (file_info.size_file_comment<commentBufferSize)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L710) **assignment_expression** `*(szComment+file_info.size_file_comment)="<string>"`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L710) **binary_expression** `szComment+file_info.size_file_comment`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L711) **assignment_expression** `uSizeRead = file_info.size_file_comment`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L714) **assignment_expression** `uSizeRead = commentBufferSize`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L716) **binary_expression** `lSeek!=0`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L716) **if_statement** `if (lSeek!=0)`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L717) **binary_expression** `ZSEEK(s->z_filefunc, s->filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)==0`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L717) **call_expression** `ZSEEK(s->z_filefunc, s->filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L717) **if_statement** `if (ZSEEK(s->z_filefunc, s->filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)==0)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L718) **assignment_expression** `lSeek=0`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L720) **assignment_expression** `err=UNZ_ERRNO`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L721) **binary_expression** `(file_info.size_file_comment>0) && (commentBufferSize>0)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L721) **binary_expression** `commentBufferSize>0`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L721) **binary_expression** `file_info.size_file_comment>0`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L721) **if_statement** `if ((file_info.size_file_comment>0) && (commentBufferSize>0))`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L722) **binary_expression** `ZREAD(s->z_filefunc, s->filestream,szComment,uSizeRead)!=uSizeRead`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L722) **call_expression** `ZREAD(s->z_filefunc, s->filestream,szComment,uSizeRead)`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L722) **if_statement** `if (ZREAD(s->z_filefunc, s->filestream,szComment,uSizeRead)!=uSizeRead)`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L723) **assignment_expression** `err=UNZ_ERRNO`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L724) **assignment_expression** `lSeek+=file_info.size_file_comment - uSizeRead`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L724) **binary_expression** `file_info.size_file_comment - uSizeRead`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L727) **assignment_expression** `lSeek+=file_info.size_file_comment`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L729) **binary_expression** `(err==UNZ_OK) && (pfile_info!=NULL)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L729) **binary_expression** `err==UNZ_OK`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L729) **binary_expression** `pfile_info!=NULL`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L729) **if_statement** `if ((err==UNZ_OK) && (pfile_info!=NULL))`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L730) **assignment_expression** `*pfile_info=file_info`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L732) **binary_expression** `(err==UNZ_OK) && (pfile_info_internal!=NULL)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L732) **binary_expression** `err==UNZ_OK`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L732) **binary_expression** `pfile_info_internal!=NULL`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L732) **if_statement** `if ((err==UNZ_OK) && (pfile_info_internal!=NULL))`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L733) **assignment_expression** `*pfile_info_internal=file_info_internal`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L735) **return_statement** `return err;`


### unzGetCurrentFileInfo — [L745–763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L745-L763)

`extern int ZEXPORT unzGetCurrentFileInfo (file, pfile_info, szFileName, fileNameBufferSize, extraField, extraFieldBufferSize, szComment, commentBufferSize) unzFile file; unz_file_info *pfile_info; char *szFileName; uLong fileNameBufferSize; void *extraField; uLong extraFieldBufferSize; char *szComment; uLong commentBufferSize;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L759–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L759-L762) **call_expression** `unzlocal_GetCurrentFileInfoInternal(file,pfile_info,NULL, szFileName,fileNameBufferSize, extraField,extraFieldBufferSize, szComment,commentBufferSize)`
- [L759–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L759-L762) **return_statement** `return unzlocal_GetCurrentFileInfoInternal(file,pfile_info,NULL, szFileName,fileNameBufferSize, extraField,extraFieldBufferSize, szComment,commentBufferSize);`


### unzGoToFirstFile — [L769–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L769-L784)

`extern int ZEXPORT unzGoToFirstFile (file) unzFile file;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L772) **init_declarator** `err=UNZ_OK`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L774) **binary_expression** `file==NULL`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L774) **if_statement** `if (file==NULL)`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L775) **return_statement** `return UNZ_PARAMERROR;`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L776) **assignment_expression** `s=(unz_s*)file`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L776) **cast_expression** `(unz_s*)file`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L777) **assignment_expression** `s->pos_in_central_dir=s->offset_central_dir`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L778) **assignment_expression** `s->num_file=0`
- [L779–781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L779-L781) **assignment_expression** `err=unzlocal_GetCurrentFileInfoInternal(file,&s->cur_file_info, &s->cur_file_info_internal, NULL,0,NULL,0,NULL,0)`
- [L779–781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L779-L781) **call_expression** `unzlocal_GetCurrentFileInfoInternal(file,&s->cur_file_info, &s->cur_file_info_internal, NULL,0,NULL,0,NULL,0)`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L782) **assignment_expression** `s->current_file_ok = (err == UNZ_OK)`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L782) **binary_expression** `err == UNZ_OK`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L783) **return_statement** `return err;`


### unzGoToNextFile — [L791–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L791-L814)

`extern int ZEXPORT unzGoToNextFile (file) unzFile file;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L797) **binary_expression** `file==NULL`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L797) **if_statement** `if (file==NULL)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L798) **return_statement** `return UNZ_PARAMERROR;`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L799) **assignment_expression** `s=(unz_s*)file`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L799) **cast_expression** `(unz_s*)file`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L800) **if_statement** `if (!s->current_file_ok)`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L800) **unary_expression** `!s->current_file_ok`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L801) **return_statement** `return UNZ_END_OF_LIST_OF_FILE;`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L802) **binary_expression** `s->gi.number_entry != 0xffff`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L802) **if_statement** `if (s->gi.number_entry != 0xffff) /* 2^16 files overflow hack */`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L803) **binary_expression** `s->num_file+1`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L803) **binary_expression** `s->num_file+1==s->gi.number_entry`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L803) **if_statement** `if (s->num_file+1==s->gi.number_entry)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L804) **return_statement** `return UNZ_END_OF_LIST_OF_FILE;`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L806) **binary_expression** `SIZECENTRALDIRITEM + s->cur_file_info.size_filename`
- [L806–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L806-L807) **assignment_expression** `s->pos_in_central_dir += SIZECENTRALDIRITEM + s->cur_file_info.size_filename + s->cur_file_info.size_file_extra + s->cur_file_info.size_file_comment`
- [L806–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L806-L807) **binary_expression** `SIZECENTRALDIRITEM + s->cur_file_info.size_filename + s->cur_file_info.size_file_extra`
- [L806–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L806-L807) **binary_expression** `SIZECENTRALDIRITEM + s->cur_file_info.size_filename + s->cur_file_info.size_file_extra + s->cur_file_info.size_file_comment`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L808) **update_expression** `s->num_file++`
- [L809–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L809-L811) **assignment_expression** `err = unzlocal_GetCurrentFileInfoInternal(file,&s->cur_file_info, &s->cur_file_info_internal, NULL,0,NULL,0,NULL,0)`
- [L809–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L809-L811) **call_expression** `unzlocal_GetCurrentFileInfoInternal(file,&s->cur_file_info, &s->cur_file_info_internal, NULL,0,NULL,0,NULL,0)`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L812) **assignment_expression** `s->current_file_ok = (err == UNZ_OK)`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L812) **binary_expression** `err == UNZ_OK`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L813) **return_statement** `return err;`


### unzLocateFile — [L825–883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L825-L883)

`extern int ZEXPORT unzLocateFile (file, szFileName, iCaseSensitivity) unzFile file; const char *szFileName; int iCaseSensitivity;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L842) **binary_expression** `file==NULL`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L842) **if_statement** `if (file==NULL)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L843) **return_statement** `return UNZ_PARAMERROR;`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L845) **binary_expression** `strlen(szFileName)>=UNZ_MAXFILENAMEINZIP`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L845) **call_expression** `strlen(szFileName)`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L845) **if_statement** `if (strlen(szFileName)>=UNZ_MAXFILENAMEINZIP)`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L846) **return_statement** `return UNZ_PARAMERROR;`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L848) **assignment_expression** `s=(unz_s*)file`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L848) **cast_expression** `(unz_s*)file`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L849) **if_statement** `if (!s->current_file_ok)`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L849) **unary_expression** `!s->current_file_ok`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L850) **return_statement** `return UNZ_END_OF_LIST_OF_FILE;`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L853) **assignment_expression** `num_fileSaved = s->num_file`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L854) **assignment_expression** `pos_in_central_dirSaved = s->pos_in_central_dir`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L855) **assignment_expression** `cur_file_infoSaved = s->cur_file_info`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L856) **assignment_expression** `cur_file_info_internalSaved = s->cur_file_info_internal`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L858) **assignment_expression** `err = unzGoToFirstFile(file)`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L858) **call_expression** `unzGoToFirstFile(file)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L860) **binary_expression** `err == UNZ_OK`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L860) **while_statement** `while (err == UNZ_OK)`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L862) **binary_expression** `UNZ_MAXFILENAMEINZIP+1`
- [L863–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L863-L865) **assignment_expression** `err = unzGetCurrentFileInfo(file,NULL, szCurrentFileName,sizeof(szCurrentFileName)-1, NULL,0,NULL,0)`
- [L863–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L863-L865) **call_expression** `unzGetCurrentFileInfo(file,NULL, szCurrentFileName,sizeof(szCurrentFileName)-1, NULL,0,NULL,0)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L864) **binary_expression** `sizeof(szCurrentFileName)-1`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L864) **sizeof_expression** `sizeof(szCurrentFileName)`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L866) **binary_expression** `err == UNZ_OK`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L866) **if_statement** `if (err == UNZ_OK)`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L868) **if_statement** `if (unzStringFileNameCompare(szCurrentFileName, szFileName,iCaseSensitivity)==0)`
- [L868–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L868-L869) **binary_expression** `unzStringFileNameCompare(szCurrentFileName, szFileName,iCaseSensitivity)==0`
- [L868–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L868-L869) **call_expression** `unzStringFileNameCompare(szCurrentFileName, szFileName,iCaseSensitivity)`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L870) **return_statement** `return UNZ_OK;`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L871) **assignment_expression** `err = unzGoToNextFile(file)`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L871) **call_expression** `unzGoToNextFile(file)`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L878) **assignment_expression** `s->num_file = num_fileSaved`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L879) **assignment_expression** `s->pos_in_central_dir = pos_in_central_dirSaved`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L880) **assignment_expression** `s->cur_file_info = cur_file_infoSaved`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L881) **assignment_expression** `s->cur_file_info_internal = cur_file_info_internalSaved`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L882) **return_statement** `return err;`


### unzGetFilePos — [L904–920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L904-L920)

`extern int ZEXPORT unzGetFilePos(file, file_pos) unzFile file; unz_file_pos* file_pos;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L910) **binary_expression** `file==NULL`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L910) **binary_expression** `file==NULL \|\| file_pos==NULL`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L910) **binary_expression** `file_pos==NULL`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L910) **if_statement** `if (file==NULL \|\| file_pos==NULL)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L911) **return_statement** `return UNZ_PARAMERROR;`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L912) **assignment_expression** `s=(unz_s*)file`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L912) **cast_expression** `(unz_s*)file`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L913) **if_statement** `if (!s->current_file_ok)`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L913) **unary_expression** `!s->current_file_ok`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L914) **return_statement** `return UNZ_END_OF_LIST_OF_FILE;`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L916) **assignment_expression** `file_pos->pos_in_zip_directory = s->pos_in_central_dir`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L917) **assignment_expression** `file_pos->num_of_file = s->num_file`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L919) **return_statement** `return UNZ_OK;`


### unzGoToFilePos — [L922–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L922-L944)

`extern int ZEXPORT unzGoToFilePos(file, file_pos) unzFile file; unz_file_pos* file_pos;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L929) **binary_expression** `file==NULL`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L929) **binary_expression** `file==NULL \|\| file_pos==NULL`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L929) **binary_expression** `file_pos==NULL`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L929) **if_statement** `if (file==NULL \|\| file_pos==NULL)`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L930) **return_statement** `return UNZ_PARAMERROR;`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L931) **assignment_expression** `s=(unz_s*)file`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L931) **cast_expression** `(unz_s*)file`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L934) **assignment_expression** `s->pos_in_central_dir = file_pos->pos_in_zip_directory`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L935) **assignment_expression** `s->num_file = file_pos->num_of_file`
- [L938–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L938-L940) **assignment_expression** `err = unzlocal_GetCurrentFileInfoInternal(file,&s->cur_file_info, &s->cur_file_info_internal, NULL,0,NULL,0,NULL,0)`
- [L938–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L938-L940) **call_expression** `unzlocal_GetCurrentFileInfoInternal(file,&s->cur_file_info, &s->cur_file_info_internal, NULL,0,NULL,0,NULL,0)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L942) **assignment_expression** `s->current_file_ok = (err == UNZ_OK)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L942) **binary_expression** `err == UNZ_OK`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L943) **return_statement** `return err;`


### unzlocal_CheckCurrentFileCoherencyHeader — [L958–1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L958-L1042)

`local int unzlocal_CheckCurrentFileCoherencyHeader (s,piSizeVar, poffset_local_extrafield, psize_local_extrafield) unz_s* s; uInt* piSizeVar; uLong *poffset_local_extrafield; uInt *psize_local_extrafield;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L969) **init_declarator** `err=UNZ_OK`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L971) **assignment_expression** `*piSizeVar = 0`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L972) **assignment_expression** `*poffset_local_extrafield = 0`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L973) **assignment_expression** `*psize_local_extrafield = 0`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L975) **if_statement** `if (ZSEEK(s->z_filefunc, s->filestream,s->cur_file_info_internal.offset_curfile + s->byte_before_the_zipfile,ZLIB_FILEFUNC_SEEK_SET)!=0)`
- [L975–976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L975-L976) **binary_expression** `ZSEEK(s->z_filefunc, s->filestream,s->cur_file_info_internal.offset_curfile + s->byte_before_the_zipfile,ZLIB_FILEFUNC_SEEK_SET)!=0`
- [L975–976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L975-L976) **binary_expression** `s->cur_file_info_internal.offset_curfile + s->byte_before_the_zipfile`
- [L975–976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L975-L976) **call_expression** `ZSEEK(s->z_filefunc, s->filestream,s->cur_file_info_internal.offset_curfile + s->byte_before_the_zipfile,ZLIB_FILEFUNC_SEEK_SET)`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L977) **return_statement** `return UNZ_ERRNO;`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L980) **binary_expression** `err==UNZ_OK`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L980) **if_statement** `if (err==UNZ_OK)`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L981) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uMagic) != UNZ_OK`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L981) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uMagic)`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L981) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&uMagic) != UNZ_OK)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L982) **assignment_expression** `err=UNZ_ERRNO`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L983) **binary_expression** `uMagic!=0x04034b50`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L983) **if_statement** `if (uMagic!=0x04034b50)`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L984) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L986) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&uData) != UNZ_OK`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L986) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&uData)`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L986) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&uData) != UNZ_OK)`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L987) **assignment_expression** `err=UNZ_ERRNO`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L992) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&uFlags) != UNZ_OK`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L992) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&uFlags)`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L992) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&uFlags) != UNZ_OK)`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L993) **assignment_expression** `err=UNZ_ERRNO`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L995) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&uData) != UNZ_OK`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L995) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&uData)`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L995) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&uData) != UNZ_OK)`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L996) **assignment_expression** `err=UNZ_ERRNO`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L997) **binary_expression** `(err==UNZ_OK) && (uData!=s->cur_file_info.compression_method)`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L997) **binary_expression** `err==UNZ_OK`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L997) **binary_expression** `uData!=s->cur_file_info.compression_method`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L997) **if_statement** `if ((err==UNZ_OK) && (uData!=s->cur_file_info.compression_method))`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L998) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1000) **binary_expression** `(err==UNZ_OK) && (s->cur_file_info.compression_method!=0)`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1000) **binary_expression** `err==UNZ_OK`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1000) **binary_expression** `s->cur_file_info.compression_method!=0`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1000) **if_statement** `if ((err==UNZ_OK) && (s->cur_file_info.compression_method!=0) && (s->cur_file_info.compression_method!=Z_DEFLATED))`
- [L1000–1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1000-L1001) **binary_expression** `(err==UNZ_OK) && (s->cur_file_info.compression_method!=0) && (s->cur_file_info.compression_method!=Z_DEFLATED)`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1001) **binary_expression** `s->cur_file_info.compression_method!=Z_DEFLATED`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1002) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1004) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1004) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData)`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1004) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK) /* date/time */`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1005) **assignment_expression** `err=UNZ_ERRNO`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1007) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1007) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData)`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1007) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK) /* crc */`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1008) **assignment_expression** `err=UNZ_ERRNO`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1009) **binary_expression** `(err==UNZ_OK) && (uData!=s->cur_file_info.crc)`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1009) **binary_expression** `err==UNZ_OK`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1009) **binary_expression** `uData!=s->cur_file_info.crc`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1009) **if_statement** `if ((err==UNZ_OK) && (uData!=s->cur_file_info.crc) && ((uFlags & 8)==0))`
- [L1009–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1009-L1010) **binary_expression** `(err==UNZ_OK) && (uData!=s->cur_file_info.crc) && ((uFlags & 8)==0)`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1010) **binary_expression** `(uFlags & 8)==0`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1010) **binary_expression** `uFlags & 8`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1011) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1013) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1013) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData)`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1013) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK) /* size compr */`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1014) **assignment_expression** `err=UNZ_ERRNO`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1015) **binary_expression** `(err==UNZ_OK) && (uData!=s->cur_file_info.compressed_size)`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1015) **binary_expression** `err==UNZ_OK`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1015) **binary_expression** `uData!=s->cur_file_info.compressed_size`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1015) **if_statement** `if ((err==UNZ_OK) && (uData!=s->cur_file_info.compressed_size) && ((uFlags & 8)==0))`
- [L1015–1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1015-L1016) **binary_expression** `(err==UNZ_OK) && (uData!=s->cur_file_info.compressed_size) && ((uFlags & 8)==0)`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1016) **binary_expression** `(uFlags & 8)==0`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1016) **binary_expression** `uFlags & 8`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1017) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1019) **binary_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1019) **call_expression** `unzlocal_getLong(&s->z_filefunc, s->filestream,&uData)`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1019) **if_statement** `if (unzlocal_getLong(&s->z_filefunc, s->filestream,&uData) != UNZ_OK) /* size uncompr */`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1020) **assignment_expression** `err=UNZ_ERRNO`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1021) **binary_expression** `(err==UNZ_OK) && (uData!=s->cur_file_info.uncompressed_size)`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1021) **binary_expression** `err==UNZ_OK`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1021) **binary_expression** `uData!=s->cur_file_info.uncompressed_size`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1021) **if_statement** `if ((err==UNZ_OK) && (uData!=s->cur_file_info.uncompressed_size) && ((uFlags & 8)==0))`
- [L1021–1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1021-L1022) **binary_expression** `(err==UNZ_OK) && (uData!=s->cur_file_info.uncompressed_size) && ((uFlags & 8)==0)`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1022) **binary_expression** `(uFlags & 8)==0`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1022) **binary_expression** `uFlags & 8`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1023) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1026) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&size_filename) != UNZ_OK`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1026) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&size_filename)`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1026) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&size_filename) != UNZ_OK)`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1027) **assignment_expression** `err=UNZ_ERRNO`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1028) **binary_expression** `(err==UNZ_OK) && (size_filename!=s->cur_file_info.size_filename)`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1028) **binary_expression** `err==UNZ_OK`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1028) **binary_expression** `size_filename!=s->cur_file_info.size_filename`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1028) **if_statement** `if ((err==UNZ_OK) && (size_filename!=s->cur_file_info.size_filename))`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1029) **assignment_expression** `err=UNZ_BADZIPFILE`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1031) **assignment_expression** `*piSizeVar += (uInt)size_filename`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1031) **cast_expression** `(uInt)size_filename`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1033) **binary_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&size_extra_field) != UNZ_OK`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1033) **call_expression** `unzlocal_getShort(&s->z_filefunc, s->filestream,&size_extra_field)`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1033) **if_statement** `if (unzlocal_getShort(&s->z_filefunc, s->filestream,&size_extra_field) != UNZ_OK)`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1034) **assignment_expression** `err=UNZ_ERRNO`
- [L1035–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1035-L1036) **assignment_expression** `*poffset_local_extrafield= s->cur_file_info_internal.offset_curfile + SIZEZIPLOCALHEADER + size_filename`
- [L1035–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1035-L1036) **binary_expression** `s->cur_file_info_internal.offset_curfile + SIZEZIPLOCALHEADER`
- [L1035–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1035-L1036) **binary_expression** `s->cur_file_info_internal.offset_curfile + SIZEZIPLOCALHEADER + size_filename`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1037) **assignment_expression** `*psize_local_extrafield = (uInt)size_extra_field`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1037) **cast_expression** `(uInt)size_extra_field`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1039) **assignment_expression** `*piSizeVar += (uInt)size_extra_field`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1039) **cast_expression** `(uInt)size_extra_field`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1041) **return_statement** `return err;`


### unzOpenCurrentFile3 — [L1048–1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1048-L1191)

`extern int ZEXPORT unzOpenCurrentFile3 (file, method, level, raw, password) unzFile file; int* method; int* level; int raw; const char* password;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1055) **init_declarator** `err=UNZ_OK`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1064) **binary_expression** `password != NULL`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1064) **if_statement** `if (password != NULL)`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1065) **return_statement** `return UNZ_PARAMERROR;`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1068) **binary_expression** `file==NULL`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1068) **if_statement** `if (file==NULL)`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1069) **return_statement** `return UNZ_PARAMERROR;`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1070) **assignment_expression** `s=(unz_s*)file`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1070) **cast_expression** `(unz_s*)file`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1071) **if_statement** `if (!s->current_file_ok)`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1071) **unary_expression** `!s->current_file_ok`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1072) **return_statement** `return UNZ_PARAMERROR;`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1074) **binary_expression** `s->pfile_in_zip_read != NULL`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1074) **if_statement** `if (s->pfile_in_zip_read != NULL)`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1075) **call_expression** `unzCloseCurrentFile(file)`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1077) **if_statement** `if (unzlocal_CheckCurrentFileCoherencyHeader(s,&iSizeVar, &offset_local_extrafield,&size_local_extrafield)!=UNZ_OK)`
- [L1077–1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/unzip.c#L1077-L1078) **binary_expression** `unzlocal_CheckCurrentFileCoherencyHeader(s,&iSizeVar, &offset_local_extrafield,&size_local_extrafield)!=UNZ_OK`
