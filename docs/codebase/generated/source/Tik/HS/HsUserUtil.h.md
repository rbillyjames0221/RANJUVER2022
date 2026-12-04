# RanSource/Tik/HS/HsUserUtil.h

Source: [RanSource/Tik/HS/HsUserUtil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h)

- Encoding: `cp949`; lines: 149
- Parsed function definitions: 0; syntax errors: 7
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L11-L12) **preproc_def** `#define _HSUSERUTIL_H`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L14-L15) **preproc_def** `#define HSUSERUTIL_ERR_OK 0x00000000 //성공`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L15-L16) **preproc_def** `#define HSUSERUTIL_ERR_UNKNOWN 0x0005A001 //알수없는 오류`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L16-L17) **preproc_def** `#define HSUSERUTIL_ERR_NOT_ADMIN 0x0005A002 //Administrator 권한이 아님`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L17-L18) **preproc_def** `#define HSUSERUTIL_ERR_NOT_NT 0x0005A003 //NT계열이 아님`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L18-L19) **preproc_def** `#define HSUSERUTIL_ERR_LOADDLL_FAIL 0x0005A004 //DLL동적 로딩 실패`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L19-L20) **preproc_def** `#define HSUSERUTIL_ERR_DELSHADOWACNT_FAIL 0x0005A005 //쉐도우계정 패턴삭제 실패`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L20-L21) **preproc_def** `#define HSUSERUTIL_ERR_DELHIDEIDINFO_FAIL 0x0005A006 //로그온시 유저계정 감추기기 위한 정보삭제 실패`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L21-L22) **preproc_def** `#define HSUSERUTIL_ERR_DELSHADOWACNTINFO_FAIL 0x0005A007 //쉐도우계정정보 삭제실패`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L22-L23) **preproc_def** `#define HSUSERUTIL_ERR_ADDSHADOWACNT_FAIL 0x0005A008 //쉐도우계정 생성실패`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L23-L24) **preproc_def** `#define HSUSERUTIL_ERR_SHADOWACNT_NOT_EXIST 0x0005A009 //쉐도우계정 존재하지 않음`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L24-L25) **preproc_def** `#define HSUSERUTIL_ERR_STRING_CONVERSION_FAIL 0x0005A00A //문자열 변환 실패`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L27-L28) **preproc_def** `#define HSUSERUTIL_ERR_SETFLDRPERMISSION_FAIL 0x0005A10A //폴더권한주기 실패`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L28-L29) **preproc_def** `#define HSUSERUTIL_ERR_GETGROUPSID_FAIL 0x0005A10B //그룹 SID 얻기 실패`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L29-L30) **preproc_def** `#define HSUSERUTIL_ERR_GETSECINFO_FAIL 0x0005A10C //SD와 DACL정보 얻기실패`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L30-L31) **preproc_def** `#define HSUSERUTIL_ERR_ADDNEWACE_FAIL 0x0005A10D //새 ACE 생성 실패`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L31-L32) **preproc_def** `#define HSUSERUTIL_ERR_ADDNEWDACL_FAIL 0x0005A10E //새 DACL 생성 실패`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L32-L33) **preproc_def** `#define HSUSERUTIL_ERR_COPYOLDDACL_FAIL 0x0005A10F //새 DACL에 기존DACL 복사 실패`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L33-L34) **preproc_def** `#define HSUSERUTIL_ERR_ADDNEWACETONEWDACL_FAIL 0x0005A110 //새 DACL에 새 ACE 추가 실패`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L34-L35) **preproc_def** `#define HSUSERUTIL_ERR_GETVOLUMEINFO_FAIL 0x0005A111 //드라이브 VOLUME INFO얻기 실패.`
- [L85–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L85-L86) **preproc_def** `#define _AhnHsUserUtil_SetFolderPermission _AhnHsUserUtil_SetFolderPermissionW`
- [L87–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L87-L88) **preproc_def** `#define _AhnHsUserUtil_SetFolderPermission _AhnHsUserUtil_SetFolderPermissionA`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L10) `#ifndef _HSUSERUTIL_H`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L11) `#define _HSUSERUTIL_H`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L14) `#define HSUSERUTIL_ERR_OK 0x00000000`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L15) `#define HSUSERUTIL_ERR_UNKNOWN 0x0005A001`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L16) `#define HSUSERUTIL_ERR_NOT_ADMIN 0x0005A002`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L17) `#define HSUSERUTIL_ERR_NOT_NT 0x0005A003`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L18) `#define HSUSERUTIL_ERR_LOADDLL_FAIL 0x0005A004`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L19) `#define HSUSERUTIL_ERR_DELSHADOWACNT_FAIL 0x0005A005`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L20) `#define HSUSERUTIL_ERR_DELHIDEIDINFO_FAIL 0x0005A006`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L21) `#define HSUSERUTIL_ERR_DELSHADOWACNTINFO_FAIL 0x0005A007`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L22) `#define HSUSERUTIL_ERR_ADDSHADOWACNT_FAIL 0x0005A008`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L23) `#define HSUSERUTIL_ERR_SHADOWACNT_NOT_EXIST 0x0005A009`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L24) `#define HSUSERUTIL_ERR_STRING_CONVERSION_FAIL 0x0005A00A`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L27) `#define HSUSERUTIL_ERR_SETFLDRPERMISSION_FAIL 0x0005A10A`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L28) `#define HSUSERUTIL_ERR_GETGROUPSID_FAIL 0x0005A10B`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L29) `#define HSUSERUTIL_ERR_GETSECINFO_FAIL 0x0005A10C`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L30) `#define HSUSERUTIL_ERR_ADDNEWACE_FAIL 0x0005A10D`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L31) `#define HSUSERUTIL_ERR_ADDNEWDACL_FAIL 0x0005A10E`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L32) `#define HSUSERUTIL_ERR_COPYOLDDACL_FAIL 0x0005A10F`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L33) `#define HSUSERUTIL_ERR_ADDNEWACETONEWDACL_FAIL 0x0005A110`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L34) `#define HSUSERUTIL_ERR_GETVOLUMEINFO_FAIL 0x0005A111`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L38) `#if defined(__cplusplus)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L41) `#endif`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L84) `#if defined(UNICODE) \| defined(_UNICODE)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L85) `#define _AhnHsUserUtil_SetFolderPermission _AhnHsUserUtil_SetFolderPermissionW`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L86) `#else`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L87) `#define _AhnHsUserUtil_SetFolderPermission _AhnHsUserUtil_SetFolderPermissionA`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L88) `#endif`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L145) `#if defined(__cplusplus)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L147) `#endif`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L149) `#endif`

## Global, member initializer and inline expression evidence
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L84) **binary_expression** `defined(UNICODE) \| defined(_UNICODE)`

## Lexical fallback (review macro or parser coverage)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L80) `DWORD __stdcall _AhnHsUserUtil_SetFolderPermissionA ( char* szPathA );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L81) `DWORD __stdcall _AhnHsUserUtil_SetFolderPermissionW ( wchar_t* szPathW );`

## Parser issue locations
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L60) ERROR
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L80) ERROR
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L81) ERROR
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L101) ERROR
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L114) ERROR
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L128) ERROR
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/HS/HsUserUtil.h#L142) ERROR
