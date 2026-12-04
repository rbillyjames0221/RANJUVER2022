# RanSource/Tik/Include/ggsrv_cpp_c.h

Source: [RanSource/Tik/Include/ggsrv_cpp_c.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h)

- Encoding: `cp949`; lines: 47
- Parsed function definitions: 0; syntax errors: 7
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L4-L5) **preproc_def** `#define _GG_AUTH_SERVER_H_`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L7) **type_definition** `typedef unsigned int DWORD;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L8) **type_definition** `typedef void* LPVOID;`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L12-L13) **preproc_def** `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L13-L14) **preproc_def** `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L14-L15) **preproc_def** `#define __CDECL __cdecl`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L16-L17) **preproc_def** `#define GGAUTHS_API extern "<string>"`
- [L17–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L17-L19) **preproc_def** `#define GGAUTHS_EXPORT #define __CDECL`
- [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L22-L28) **struct_specifier** `_GG_AUTH_DATA`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L24) **field_declaration** `DWORD dwIndex;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L25) **field_declaration** `DWORD dwValue1;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L26) **field_declaration** `DWORD dwValue2;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L27) **field_declaration** `DWORD dwValue3;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L30) **struct_specifier** `_GG_AUTH_PROTOCOL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L33) **declaration** `GGAUTHS_API DWORD __CDECL InitGameguardAuth(char* sGGPath, DWORD dwNumActive = 50);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L34) **declaration** `GGAUTHS_API void __CDECL CleanupGameguardAuth();`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L37) **declaration** `GGAUTHS_API DWORD __CDECL AddAuthProtocol(char* sDllName);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L40) **type_definition** `typedef LPVOID LPGGAUTH;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L42) **declaration** `GGAUTHS_API LPGGAUTH __CDECL GGAuthInitUser();`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L43) **declaration** `GGAUTHS_API void __CDECL GGAuthCloseUser(LPGGAUTH pGGAuth);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L44) **declaration** `GGAUTHS_API DWORD __CDECL GGAuthGetQuery(LPGGAUTH pGGAuth, PGG_AUTH_DATA pAuthData);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L45) **declaration** `GGAUTHS_API DWORD __CDECL GGAuthCheckAnswer(LPGGAUTH pGGAuth, PGG_AUTH_DATA pAuthData);`

## Conditional compilation and directives
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L3) `#ifndef _GG_AUTH_SERVER_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L4) `#define _GG_AUTH_SERVER_H_`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L6) `#ifndef WIN32`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L9) `#endif`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L11) `#ifdef _EXPORT_DLL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L12) `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L13) `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L14) `#define __CDECL __cdecl`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L15) `#else`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L16) `#define GGAUTHS_API extern "<string>"`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L17) `#define GGAUTHS_EXPORT`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L18) `#define __CDECL`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L19) `#endif`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L47) `#endif`

## Lexical fallback (review macro or parser coverage)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L8) `typedef void* LPVOID;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L28) `} GG_AUTH_DATA, *PGG_AUTH_DATA;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L30) `typedef struct _GG_AUTH_PROTOCOL *PGG_AUTH_PROTOCOL;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L33) `GGAUTHS_API DWORD __CDECL InitGameguardAuth(char* sGGPath, DWORD dwNumActive = 50);`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L37) `GGAUTHS_API DWORD __CDECL AddAuthProtocol(char* sDllName);`

## Parser issue locations
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L33) ERROR
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L34) ERROR
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L37) ERROR
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L42) ERROR
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L43) ERROR
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L44) ERROR
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_cpp_c.h#L45) ERROR
