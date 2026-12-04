# RanSource/Tik/HS/HsUserUtilDll.h

Source: [RanSource/Tik/HS/HsUserUtilDll.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h)

- Encoding: `cp949`; lines: 131
- Parsed function definitions: 0; syntax errors: 7
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L2-L3) **preproc_def** `#define __HSUSERUTILDLL_H__`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L6-L7) **preproc_def** `#define HSUSERUTILDLL_API extern "<string>" //__declspec(dllexport)`
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L8-L9) **preproc_def** `#define HSUSERUTILDLL_API extern "<string>" __declspec(dllimport)`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L13-L14) **preproc_def** `#define HSUSERUTIL_ERR_CREATE_USER_FAILED 0x01`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L14-L15) **preproc_def** `#define HSUSERUTIL_ERR_SET_FOLDER_PERMISSION_FAILED 0x02`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L15-L16) **preproc_def** `#define HSUSERUTIL_ERR_DELETE_USER_FAILED 0x03`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L16-L17) **preproc_def** `#define HSUSERUTIL_ERR_ENABLE_HSADMIN_RIGHTS 0x04`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L17-L18) **preproc_def** `#define HSUSERUTIL_ERR_HSUSER_ACCOUNT_NOT_EXIST 0x05`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L42-L43) **declaration** `HSUSERUTILDLL_API DWORD __stdcall HsUserUtil_ExecUserCreate();`
- [L62–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L62-L63) **declaration** `HSUSERUTILDLL_API DWORD __stdcall HsUserUtil_ExecSetFolderPermissionA(LPSTR szInstallDirA);`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L65-L66) **declaration** `HSUSERUTILDLL_API DWORD __stdcall HsUserUtil_ExecSetFolderPermissionW(LPWSTR szInstallDirW);`
- [L78–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L78-L79) **declaration** `HSUSERUTILDLL_API DWORD __stdcall HsUserUtil_ExecUserDelete();`
- [L91–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L91-L92) **declaration** `HSUSERUTILDLL_API DWORD __stdcall HsUserUtil_IsEnableHSAdminRights();`
- [L106–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L106-L107) **declaration** `HSUSERUTILDLL_API DWORD __stdcall HsUserUtil_CheckHSShadowAccount( );`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L121-L122) **declaration** `HSUSERUTILDLL_API BOOL __stdcall HsUserUtil_IsAdmin();`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L1) `#ifndef __HSUSERUTILDLL_H__`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L2) `#define __HSUSERUTILDLL_H__`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L5) `#ifdef HSUSERUTILDLL_EXPORTS`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L6) `#define HSUSERUTILDLL_API extern "<string>"`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L7) `#else`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L8) `#define HSUSERUTILDLL_API extern "<string>" __declspec(dllimport)`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L9) `#endif`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L13) `#define HSUSERUTIL_ERR_CREATE_USER_FAILED 0x01`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L14) `#define HSUSERUTIL_ERR_SET_FOLDER_PERMISSION_FAILED 0x02`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L15) `#define HSUSERUTIL_ERR_DELETE_USER_FAILED 0x03`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L16) `#define HSUSERUTIL_ERR_ENABLE_HSADMIN_RIGHTS 0x04`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L17) `#define HSUSERUTIL_ERR_HSUSER_ACCOUNT_NOT_EXIST 0x05`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L21) `#ifdef __cplusplus`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L23) `#endif`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L126) `#ifdef __cplusplus`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L128) `#endif`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L131) `#endif`

## Parser issue locations
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L43) ERROR
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L63) ERROR
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L66) ERROR
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L79) ERROR
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L92) ERROR
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L107) ERROR
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtilDll.h#L122) ERROR
