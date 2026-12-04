# RanSource/Tik/Include/ggsrv_c.h

Source: [RanSource/Tik/Include/ggsrv_c.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h)

- Encoding: `utf-8-sig`; lines: 82
- Parsed function definitions: 0; syntax errors: 7
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L2-L3) **preproc_def** `#define _GG_AUTH_SERVER_H_`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L5) **type_definition** `typedef unsigned int DWORD;`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L6) **type_definition** `typedef int BOOL;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L7) **type_definition** `typedef char* PCHAR;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L8) **type_definition** `typedef DWORD* PDWORD;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L9) **type_definition** `typedef unsigned char BYTE;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L10) **type_definition** `typedef void* PVOID;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L11) **type_definition** `typedef void* LPVOID;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L12) **type_definition** `typedef void* HMODULE;`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L14-L15) **preproc_def** `#define TRUE 1`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L15-L16) **preproc_def** `#define FALSE 0`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L18-L19) **preproc_def** `#define MAX_PATH 256`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L21-L22) **preproc_function_def** `#define LoadLibrary(x) dlopen(x, RTLD_LAZY)`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L22-L23) **preproc_def** `#define GetProcAddress dlsym`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L23-L24) **preproc_def** `#define FreeLibrary dlclose`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L27-L28) **preproc_def** `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L28-L29) **preproc_def** `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L29-L30) **preproc_def** `#define __CDECL __cdecl`
- [L31–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L31-L33) **preproc_def** `#define GGAUTHS_API #define GGAUTHS_EXPORT`
- [L33–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L33-L35) **preproc_def** `#define __CDECL #endif`
- [L37–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L37-L43) **struct_specifier** `_GG_AUTH_DATA`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L39) **field_declaration** `DWORD dwIndex;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L40) **field_declaration** `DWORD dwValue1;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L41) **field_declaration** `DWORD dwValue2;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L42) **field_declaration** `DWORD dwValue3;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L45) **type_definition** `typedef DWORD (*PRTC_GET_VERSION)();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L46) **type_definition** `typedef DWORD (*PRTC_GET_AUTH_QUERY)(DWORD, PDWORD, PGG_AUTH_DATA, PGG_AUTH_DATA);`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L47) **type_definition** `typedef DWORD (*PRTC_CHECK_AUTH_ANSWER)(DWORD, PDWORD, PGG_AUTH_DATA, PGG_AUTH_DATA);`
- [L49–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L49-L58) **struct_specifier** `_GG_AUTH_PROTOCOL`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L51) **field_declaration** `HMODULE hProtocol;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L52) **field_declaration** `DWORD dwVersion;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L53) **field_declaration** `DWORD dwReferCount;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L54) **field_declaration** `DWORD dwStateFlag;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L55) **field_declaration** `PRTC_GET_AUTH_QUERY PrtcGetAuthQuery;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L56) **field_declaration** `PRTC_CHECK_AUTH_ANSWER PrtcCheckAuthAnswer;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L57) **field_declaration** `PVOID pNext;`
- [L60–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L60-L67) **struct_specifier** `_GG_AUTH_USER`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L62) **field_declaration** `PGG_AUTH_PROTOCOL m_pProtocol;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L63) **field_declaration** `DWORD m_bPrtcRef;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L64) **field_declaration** `DWORD m_dwUserFlag;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L65) **field_declaration** `GG_AUTH_DATA m_AuthQuery;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L66) **field_declaration** `GG_AUTH_DATA m_AuthAnswer;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L70) **declaration** `GGAUTHS_API DWORD __CDECL InitGameguardAuth(char* sGGPath, DWORD dwNumActive);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L71) **declaration** `GGAUTHS_API void __CDECL CleanupGameguardAuth();`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L74) **declaration** `GGAUTHS_API DWORD __CDECL AddAuthProtocol(char* sDllName);`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L77) **declaration** `GGAUTHS_API void __CDECL GGAuthInitUser(PGG_AUTH_USER pAuthUser);`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L78) **declaration** `GGAUTHS_API void __CDECL GGAuthCloseUser(PGG_AUTH_USER pAuthUser);`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L79) **declaration** `GGAUTHS_API DWORD __CDECL GGAuthGetQuery(PGG_AUTH_USER pAuthUser);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L80) **declaration** `GGAUTHS_API DWORD __CDECL GGAuthCheckAnswer(PGG_AUTH_USER pAuthUser);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L1) `#ifndef _GG_AUTH_SERVER_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L2) `#define _GG_AUTH_SERVER_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L4) `#ifndef WIN32`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L14) `#define TRUE 1`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L15) `#define FALSE 0`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L17) `#ifndef MAX_PATH`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L18) `#define MAX_PATH 256`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L19) `#endif`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L21) `#define LoadLibrary(x) dlopen(x, RTLD_LAZY)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L22) `#define GetProcAddress dlsym`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L23) `#define FreeLibrary dlclose`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L24) `#endif`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L26) `#ifdef _EXPORT_DLL`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L27) `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L28) `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L29) `#define __CDECL __cdecl`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L30) `#else`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L31) `#define GGAUTHS_API`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L32) `#define GGAUTHS_EXPORT`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L33) `#define __CDECL`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L34) `#endif`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L82) `#endif`

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L7) `typedef char* PCHAR;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L8) `typedef DWORD* PDWORD;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L10) `typedef void* PVOID;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L11) `typedef void* LPVOID;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L12) `typedef void* HMODULE;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L43) `} GG_AUTH_DATA, *PGG_AUTH_DATA;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L45) `typedef DWORD (*PRTC_GET_VERSION)();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L46) `typedef DWORD (*PRTC_GET_AUTH_QUERY)(DWORD, PDWORD, PGG_AUTH_DATA, PGG_AUTH_DATA);`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L47) `typedef DWORD (*PRTC_CHECK_AUTH_ANSWER)(DWORD, PDWORD, PGG_AUTH_DATA, PGG_AUTH_DATA);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L58) `} GG_AUTH_PROTOCOL, *PGG_AUTH_PROTOCOL;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L67) `} GG_AUTH_USER, *PGG_AUTH_USER;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L70) `GGAUTHS_API DWORD __CDECL InitGameguardAuth(char* sGGPath, DWORD dwNumActive);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L74) `GGAUTHS_API DWORD __CDECL AddAuthProtocol(char* sDllName);`

## Parser issue locations
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L70) ERROR
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L71) ERROR
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L74) ERROR
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L77) ERROR
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L78) ERROR
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L79) ERROR
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv_c.h#L80) ERROR
