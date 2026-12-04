# RanSource/Tik/HS/HSUpChk.h

Source: [RanSource/Tik/HS/HSUpChk.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h)

- Encoding: `cp949`; lines: 153
- Parsed function definitions: 0; syntax errors: 26
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L2-L3) **preproc_def** `#define __HSUPCHK_H__`
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L5-L6) **preproc_def** `#define HACKSHIELD_ERROR_SUCCESS ( 0x00000000 )`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L6-L7) **preproc_def** `#define HACKSHIELD_ERROR ( 0x30000000 )`
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L8-L9) **preproc_def** `#define HSERROR_ENVFILE_NOTREAD ( HACKSHIELD_ERROR + 0x10 )`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L9-L10) **preproc_def** `#define HSERROR_ENVFILE_NOTREADFOUND ( HACKSHIELD_ERROR + 0x11 )`
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L10-L11) **preproc_def** `#define HSERROR_UPDATE_INITIALIZE_FAILED ( HACKSHIELD_ERROR + 0x1C )`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L12-L13) **preproc_def** `#define HSERROR_ENVFILE_NOTWRITE ( HACKSHIELD_ERROR + 0x20 )`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L13-L14) **preproc_def** `#define HSERROR_NETWORK_CONNECT_FAIL ( HACKSHIELD_ERROR + 0x30 )`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L14-L15) **preproc_def** `#define HSERROR_INVALID_PRODUCT_NUMBER ( HACKSHIELD_ERROR + 0x40 )`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L15-L16) **preproc_def** `#define HSERROR_LIB_NOTEDIT_REG ( HACKSHIELD_ERROR + 0x50 )`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L16-L17) **preproc_def** `#define HSERROR_NOTFINDFILE ( HACKSHIELD_ERROR + 0x60 )`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L18-L19) **preproc_def** `#define HSERROR_PROTECT_LISTLOAD_FAIL ( HACKSHIELD_ERROR + 0x70 )`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L19-L20) **preproc_def** `#define HSERROR_PROTECT_VERITY_FAIL ( HACKSHIELD_ERROR + 0x80 )`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L21-L22) **preproc_def** `#define HSERROR_HSUPDATE_TIMEOUT ( HACKSHIELD_ERROR + 0x90 )`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L22-L23) **preproc_def** `#define HSERROR_HSUPDATE_MODIFICATION ( HACKSHIELD_ERROR + 0x91 )`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L24-L25) **preproc_def** `#define HSERROR_INVALID_PARAMETER ( HACKSHIELD_ERROR + 0xA0 )`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L25-L26) **preproc_def** `#define HSERROR_STRING_CONVERSION_FAILED ( HACKSHIELD_ERROR + 0xB0 )`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L27-L28) **preproc_def** `#define HSERROR_MISMATCH_ENVFILE ( HACKSHIELD_ERROR + 0xC0 )`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L28-L29) **preproc_def** `#define HSERROR_HOSTFILE_MODIFICATION ( HACKSHIELD_ERROR + 0xD0 )`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L30-L31) **preproc_def** `#define HSERROR_AUTOUPDATE_FAIL ( HACKSHIELD_ERROR + 0xE0 )`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L31-L32) **preproc_def** `#define HSERROR_UPDATE_WIN32_ERROR ( HACKSHIELD_ERROR + 0xFFFF)`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L35-L36) **preproc_def** `#define AHNHSUPDATE_CHKOPT_HOSTFILE 0x2`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L36-L37) **preproc_def** `#define AHNHSUPDATE_CHKOPT_GAMECODE 0x4`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L40-L41) **preproc_def** `#define AHNHSUPDATE_RUN_WOW64 0x1`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L41-L42) **preproc_def** `#define AHNHSUPDATE_RUN_32 0x2`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L42-L43) **preproc_def** `#define AHNHSUPDATE_RUN_64 0x4`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L55-L56) **preproc_def** `#define __AHNHS_EXT_ERRORINFO__`
- [L57–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L57-L64) **struct_specifier** `AHNHS_EXT_ERRORINFOA`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L60) **field_declaration** `CHAR szServer[MAX_PATH];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L61) **field_declaration** `CHAR szUserId[MAX_PATH];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L62) **field_declaration** `CHAR szGameVersion[MAX_PATH];`
- [L66–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L66-L73) **struct_specifier** `AHNHS_EXT_ERRORINFOW`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L69) **field_declaration** `WCHAR szServer[MAX_PATH];`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L70) **field_declaration** `WCHAR szUserId[MAX_PATH];`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L71) **field_declaration** `WCHAR szGameVersion[MAX_PATH];`
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L75-L76) **preproc_def** `#define AHNHS_EXT_ERRORINFO AHNHS_EXT_ERRORINFOW`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L77-L78) **preproc_def** `#define AHNHS_EXT_ERRORINFO AHNHS_EXT_ERRORINFOA`
- [L87–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L87-L88) **preproc_function_def** `#define _AhnHS_HSUpdate(arg1,arg2,arg3,arg4) HACKSHIELD_ERROR_SUCCESS`
- [L88–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L88-L89) **preproc_function_def** `#define _AhnHS_HSUpdateEx(arg1,arg2,arg3,arg4,arg5,arg6,arg7) HACKSHIELD_ERROR_SUCCESS`
- [L110–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L110-L111) **preproc_def** `#define _AhnHS_HSUpdate _AhnHS_HSUpdateW`
- [L112–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L112-L113) **preproc_def** `#define _AhnHS_HSUpdate _AhnHS_HSUpdateA`
- [L141–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L141-L142) **preproc_def** `#define _AhnHS_HSUpdateEx _AhnHS_HSUpdateExW`
- [L143–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L143-L144) **preproc_def** `#define _AhnHS_HSUpdateEx _AhnHS_HSUpdateExA`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L1) `#ifndef __HSUPCHK_H__`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L2) `#define __HSUPCHK_H__`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L5) `#define HACKSHIELD_ERROR_SUCCESS ( 0x00000000 )`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L6) `#define HACKSHIELD_ERROR ( 0x30000000 )`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L8) `#define HSERROR_ENVFILE_NOTREAD ( HACKSHIELD_ERROR + 0x10 )`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L9) `#define HSERROR_ENVFILE_NOTREADFOUND ( HACKSHIELD_ERROR + 0x11 )`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L10) `#define HSERROR_UPDATE_INITIALIZE_FAILED ( HACKSHIELD_ERROR + 0x1C )`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L12) `#define HSERROR_ENVFILE_NOTWRITE ( HACKSHIELD_ERROR + 0x20 )`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L13) `#define HSERROR_NETWORK_CONNECT_FAIL ( HACKSHIELD_ERROR + 0x30 )`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L14) `#define HSERROR_INVALID_PRODUCT_NUMBER ( HACKSHIELD_ERROR + 0x40 )`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L15) `#define HSERROR_LIB_NOTEDIT_REG ( HACKSHIELD_ERROR + 0x50 )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L16) `#define HSERROR_NOTFINDFILE ( HACKSHIELD_ERROR + 0x60 )`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L18) `#define HSERROR_PROTECT_LISTLOAD_FAIL ( HACKSHIELD_ERROR + 0x70 )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L19) `#define HSERROR_PROTECT_VERITY_FAIL ( HACKSHIELD_ERROR + 0x80 )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L21) `#define HSERROR_HSUPDATE_TIMEOUT ( HACKSHIELD_ERROR + 0x90 )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L22) `#define HSERROR_HSUPDATE_MODIFICATION ( HACKSHIELD_ERROR + 0x91 )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L24) `#define HSERROR_INVALID_PARAMETER ( HACKSHIELD_ERROR + 0xA0 )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L25) `#define HSERROR_STRING_CONVERSION_FAILED ( HACKSHIELD_ERROR + 0xB0 )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L27) `#define HSERROR_MISMATCH_ENVFILE ( HACKSHIELD_ERROR + 0xC0 )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L28) `#define HSERROR_HOSTFILE_MODIFICATION ( HACKSHIELD_ERROR + 0xD0 )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L30) `#define HSERROR_AUTOUPDATE_FAIL ( HACKSHIELD_ERROR + 0xE0 )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L31) `#define HSERROR_UPDATE_WIN32_ERROR ( HACKSHIELD_ERROR + 0xFFFF)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L35) `#define AHNHSUPDATE_CHKOPT_HOSTFILE 0x2`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L36) `#define AHNHSUPDATE_CHKOPT_GAMECODE 0x4`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L40) `#define AHNHSUPDATE_RUN_WOW64 0x1`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L41) `#define AHNHSUPDATE_RUN_32 0x2`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L42) `#define AHNHSUPDATE_RUN_64 0x4`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L46) `#if defined(__cplusplus)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L49) `#endif`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L54) `#ifndef __AHNHS_EXT_ERRORINFO__`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L55) `#define __AHNHS_EXT_ERRORINFO__`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L74) `#if defined(UNICODE) \| defined(_UNICODE)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L75) `#define AHNHS_EXT_ERRORINFO AHNHS_EXT_ERRORINFOW`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L76) `#else`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L77) `#define AHNHS_EXT_ERRORINFO AHNHS_EXT_ERRORINFOA`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L78) `#endif`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L80) `#endif __AHNHS_EXT_ERRORINFO__`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L85) `#if defined (_NO_HACKSHIELD)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L87) `#define _AhnHS_HSUpdate(arg1,arg2,arg3,arg4) HACKSHIELD_ERROR_SUCCESS`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L88) `#define _AhnHS_HSUpdateEx(arg1,arg2,arg3,arg4,arg5,arg6,arg7) HACKSHIELD_ERROR_SUCCESS`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L90) `#else`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L109) `#if defined(UNICODE) \| defined(_UNICODE)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L110) `#define _AhnHS_HSUpdate _AhnHS_HSUpdateW`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L111) `#else`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L112) `#define _AhnHS_HSUpdate _AhnHS_HSUpdateA`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L113) `#endif`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L140) `#if defined(UNICODE) \| defined(_UNICODE)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L141) `#define _AhnHS_HSUpdateEx _AhnHS_HSUpdateExW`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L142) `#else`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L143) `#define _AhnHS_HSUpdateEx _AhnHS_HSUpdateExA`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L144) `#endif`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L146) `#endif`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L149) `#if defined(__cplusplus)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L151) `#endif`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L153) `#endif __HSUPCHK_H__`

## Global, member initializer and inline expression evidence
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L74) **binary_expression** `defined(UNICODE) \| defined(_UNICODE)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L109) **binary_expression** `defined(UNICODE) \| defined(_UNICODE)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L140) **binary_expression** `defined(UNICODE) \| defined(_UNICODE)`

## Lexical fallback (review macro or parser coverage)
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L64) `} AHNHS_EXT_ERRORINFOA, *PAHNHS_EXT_ERRORINFOA;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L73) `} AHNHS_EXT_ERRORINFOW, *PAHNHS_EXT_ERRORINFOW;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L97) `IN DWORD dwTimeOutPerConnection = 0,`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L98) `IN DWORD dwRunnnigMode = 0`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L106) `IN DWORD dwTimeOutPerConnection = 0,`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L107) `IN DWORD dwRunnnigMode = 0`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L124) `IN DWORD dwTimeOutPerConnection = 0,`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L125) `IN DWORD dwRunnnigMode = 0`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L137) `IN DWORD dwTimeOutPerConnection = 0,`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L138) `IN DWORD dwRunnnigMode = 0`

## Parser issue locations
- [L1–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L1-L154) ERROR
- [L92–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L92-L108) ERROR
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L95) ERROR
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L96) ERROR
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L97) ERROR
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L98) ERROR
- [L99–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L99-L103) ERROR
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L104) ERROR
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L105) ERROR
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L106) ERROR
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L107) ERROR
- [L116–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L116-L139) ERROR
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L119) ERROR
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L120) ERROR
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L121) ERROR
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L122) ERROR
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L124) ERROR
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L125) ERROR
- [L126–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L126-L131) ERROR
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L132) ERROR
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L133) ERROR
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L134) ERROR
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L135) ERROR
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L137) ERROR
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L138) ERROR
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HSUpChk.h#L150) ERROR
