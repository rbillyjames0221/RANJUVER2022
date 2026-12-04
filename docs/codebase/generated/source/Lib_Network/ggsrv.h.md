# RanSource/Lib_Network/ggsrv.h

Source: [RanSource/Lib_Network/ggsrv.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h)

- Encoding: `cp949`; lines: 176
- Parsed function definitions: 2; syntax errors: 22
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L3) `nProtect.h` — basename-candidate: [RanSource/Tik/Include/nProtect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/nProtect.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L2-L3) **preproc_def** `#define _GG_AUTH_SERVER_H_`
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L7-L8) **preproc_def** `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L8-L9) **preproc_def** `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L9-L10) **preproc_def** `#define __CDECL __cdecl`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L11-L12) **preproc_def** `#define GGAUTHS_API extern "<string>"`
- [L13–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L13-L15) **preproc_def** `#define GGAUTHS_EXPORT #define __CDECL`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L18-L19) **preproc_def** `#define ERROR_SUCCESS 0 //일반적인 성공`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L20-L21) **preproc_def** `#define NPGG_INFO_SUCCESS 0 //GetInfo() func success.`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L21-L22) **preproc_def** `#define NPGG_INFO_ERROR_NOTENOUGHFMEMORY 1 //Need more memory`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L22-L23) **preproc_def** `#define ERROR_GGAUTH_FAIL_MEM_ALLOC 1 //CS인증 모듈 로딩시 메모리 부족`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L23-L24) **preproc_def** `#define ERROR_GGAUTH_FAIL_LOAD_DLL 2 //CS인증 모듈(*.dll, *.so) 로딩 실패`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L24-L25) **preproc_def** `#define ERROR_GGAUTH_FAIL_GET_PROC 3 //CS인증 모듈의 export 함수 설정 실패`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L25-L26) **preproc_def** `#define ERROR_GGAUTH_FAIL_BEFORE_INIT 4 //비정상 동작 <- critical error`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L26-L27) **preproc_def** `#define ERROR_GGAUTH_FAIL_LOAD_CFG 5 //서버인증 모듈 설정 파일 로딩 실패.`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L27-L28) **preproc_def** `#define ERROR_GGAUTH_INVALID_PARAM 10 // 함수 호출시 잘못된 인자값을 넘겼을 경우`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L28-L29) **preproc_def** `#define ERROR_GGAUTH_NO_REPLY 11 // 응답없음. GetAuthQuery() 가 CheckAuthAnswer()하기전에 두번 불려지면 같은에러 발생`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L29-L30) **preproc_def** `#define ERROR_GGAUTH_INVALID_PROTOCOL_VERSION 12 // CS인증 모듈 프로토콜 번호(ggauth##.dll) 틀림`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L30-L31) **preproc_def** `#define ERROR_GGAUTH_INVALID_REPLY 13 // 응답값 틀림.`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L31-L32) **preproc_def** `#define ERROR_GGAUTH_INVALID_GAMEGUARD_VER 14 //게임가드 버젼검사. 라이브러리 2.5에서 추가됨(cs인증모듈 50번 이상)`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L32-L33) **preproc_def** `#define ERROR_GGAUTH_SETSTATE_ERROR 20 // SetCSAuthState() 호출 시 m_CSAuthState가 NULL이거나..`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L34-L35) **preproc_def** `#define ERROR_GGAUTH_INVALID_GAMEMON_VER 101 //`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L35-L36) **preproc_def** `#define ERROR_GGAUTH_INVALID_GAMEMON_VER_CODE 102 //`
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L37-L38) **preproc_def** `#define ERROR_GGAUTH_RETRY_QUERY 200`
- [L39–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L39-L40) **preproc_def** `#define NPGG_CHECKUPDATED_VERIFIED 0 //csa.CheckUpdated() 함수 리턴값. 현재 버전 사용자`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L40-L41) **preproc_def** `#define NPGG_CHECKUPDATED_NOTREADY 1 //csa.CheckUpdated() 함수 리턴값. 버전검사를 하기 전. 버전에 대한 정보가 없음.`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L41-L42) **preproc_def** `#define NPGG_CHECKUPDATED_HIGH 2 //csa.CheckUpdated() 함수 리턴값. 현재 버전보다 높은 사용자`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L42-L43) **preproc_def** `#define NPGG_CHECKUPDATED_LOW 3 //csa.CheckUpdated() 함수 리턴값. 현재 버전보다 낮은 사용자`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L44-L45) **preproc_def** `#define NPLOG_DEBUG 0x00000001 // 디버깅 메세지`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L45-L46) **preproc_def** `#define NPLOG_ERROR 0x00000002 // 에러 메세지`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L47-L48) **preproc_def** `#define NPLOG_ENABLE_DEBUG 0x00000001 // 디버깅 메세지 생성함`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L48-L49) **preproc_def** `#define NPLOG_ENABLE_ERROR 0x00000002 // 에러 메세지 생성함`
- [L61–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L61-L68) **struct_specifier** `_GG_VERSION`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L63) **field_declaration** `unsigned long dwGGVer;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L64) **field_declaration** `unsigned short wYear;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L65) **field_declaration** `unsigned short wMonth;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L66) **field_declaration** `unsigned short wDay;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L67) **field_declaration** `unsigned short wNum;`
- [L71–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L71-L76) **struct_specifier** `_GG_CSAUTH_STATE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L73) **field_declaration** `unsigned long m_PrtcVersion;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L74) **field_declaration** `unsigned long m_GGVersion;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L75) **field_declaration** `unsigned long m_UserFlag;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L78) **struct_specifier** `_GG_AUTH_PROTOCOL`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L80) **declaration** `GGAUTHS_API unsigned long __CDECL InitGameguardAuth(char* sGGPath, unsigned long dwNumActive, int useTimer, int useLog);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L81) **declaration** `GGAUTHS_API void __CDECL CleanupGameguardAuth();`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L82) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthUpdateTimer();`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L83) **declaration** `GGAUTHS_API unsigned long __CDECL AddAuthProtocol(char* sDllName);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L84) **declaration** `GGAUTHS_API unsigned long __CDECL SetGGVerLimit(unsigned long nLimitVer);`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L85) **declaration** `GGAUTHS_API unsigned long __CDECL SetUpdateCondition(int nTimeLimit, int nCondition);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L86) **declaration** `GGAUTHS_API int ModuleInfo(char* dest, int length);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L87) **declaration** `GGAUTHS_API void NpLog(int mode, char* msg);`
- [L99–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L99-L104) **struct_specifier** `_GG_UPREPORT`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L101) **field_declaration** `unsigned long dwBefore;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L102) **field_declaration** `unsigned long dwNext;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L103) **field_declaration** `int nType;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L105) **declaration** `GGAUTHS_API void GGAuthUpdateCallback(PGG_UPREPORT report);`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L116) **class_specifier** `GGAUTHS_EXPORT`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L154) **type_definition** `typedef void* LPGGAUTH;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L156) **declaration** `GGAUTHS_API LPGGAUTH __CDECL GGAuthCreateUser();`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L157) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthDeleteUser(LPGGAUTH pGGAuth);`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L158) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthInitUser(LPGGAUTH pGGAuth);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L159) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthCloseUser(LPGGAUTH pGGAuth);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L160) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthGetQuery(LPGGAUTH pGGAuth, PGG_AUTH_DATA pAuthData);`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L161) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthCheckAnswer(LPGGAUTH pGGAuth, PGG_AUTH_DATA pAuthData);`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L162) **declaration** `GGAUTHS_API int __CDECL GGAuthCheckUpdated(LPGGAUTH pGGAuth);`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L163) **declaration** `GGAUTHS_API int __CDECL GGAuthUserInfo(LPGGAUTH pGGAuth, char* dest, int length);`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L164) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthGetState(LPGGAUTH pGGAuth, PGG_CSAUTH_STATE pAuthState);`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L165) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthSetState(LPGGAUTH pGGAuth, PGG_CSAUTH_STATE pAuthState);`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L166) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthSetSecureOrder(LPGGAUTH pGGAuth);`
- [L168–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L168-L169) **preproc_def** `#define NPGG_USER_AUTH_QUERY 0x00000001 //GGAuthGetUserValue() 의 전달 플래그 Query`
- [L169–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L169-L170) **preproc_def** `#define NPGG_USER_AUTH_ANSWER 0x00000002 //GGAuthGetUserValue() 의 전달 플래그 Answer`
- [L170–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L170-L171) **preproc_def** `#define NPGG_USER_AUTH_INDEX 0x00000010 //GGAuthGetUserValue() 의 전달 플래그 index`
- [L171–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L171-L172) **preproc_def** `#define NPGG_USER_AUTH_VALUE1 0x00000020 //GGAuthGetUserValue() 의 전달 플래그 Value1`
- [L172–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L172-L173) **preproc_def** `#define NPGG_USER_AUTH_VALUE2 0x00000040 //GGAuthGetUserValue() 의 전달 플래그 Value2`
- [L173–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L173-L174) **preproc_def** `#define NPGG_USER_AUTH_VALUE3 0x00000080 //GGAuthGetUserValue() 의 전달 플래그 Value3`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L174) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthGetUserValue(LPGGAUTH pGGAuth, int type);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L1) `#ifndef _GG_AUTH_SERVER_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L2) `#define _GG_AUTH_SERVER_H_`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L6) `#ifdef _EXPORT_DLL`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L7) `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L8) `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L9) `#define __CDECL __cdecl`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L10) `#else`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L11) `#define GGAUTHS_API extern "<string>"`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L13) `#define GGAUTHS_EXPORT`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L14) `#define __CDECL`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L15) `#endif`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L17) `#ifndef ERROR_SUCCESS`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L18) `#define ERROR_SUCCESS 0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L19) `#endif`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L20) `#define NPGG_INFO_SUCCESS 0`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L21) `#define NPGG_INFO_ERROR_NOTENOUGHFMEMORY 1`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L22) `#define ERROR_GGAUTH_FAIL_MEM_ALLOC 1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L23) `#define ERROR_GGAUTH_FAIL_LOAD_DLL 2`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L24) `#define ERROR_GGAUTH_FAIL_GET_PROC 3`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L25) `#define ERROR_GGAUTH_FAIL_BEFORE_INIT 4`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L26) `#define ERROR_GGAUTH_FAIL_LOAD_CFG 5`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L27) `#define ERROR_GGAUTH_INVALID_PARAM 10`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L28) `#define ERROR_GGAUTH_NO_REPLY 11`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L29) `#define ERROR_GGAUTH_INVALID_PROTOCOL_VERSION 12`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L30) `#define ERROR_GGAUTH_INVALID_REPLY 13`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L31) `#define ERROR_GGAUTH_INVALID_GAMEGUARD_VER 14`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L32) `#define ERROR_GGAUTH_SETSTATE_ERROR 20`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L34) `#define ERROR_GGAUTH_INVALID_GAMEMON_VER 101`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L35) `#define ERROR_GGAUTH_INVALID_GAMEMON_VER_CODE 102`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L37) `#define ERROR_GGAUTH_RETRY_QUERY 200`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L39) `#define NPGG_CHECKUPDATED_VERIFIED 0`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L40) `#define NPGG_CHECKUPDATED_NOTREADY 1`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L41) `#define NPGG_CHECKUPDATED_HIGH 2`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L42) `#define NPGG_CHECKUPDATED_LOW 3`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L44) `#define NPLOG_DEBUG 0x00000001`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L45) `#define NPLOG_ERROR 0x00000002`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L47) `#define NPLOG_ENABLE_DEBUG 0x00000001`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L48) `#define NPLOG_ENABLE_ERROR 0x00000002`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L168) `#define NPGG_USER_AUTH_QUERY 0x00000001`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L169) `#define NPGG_USER_AUTH_ANSWER 0x00000002`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L170) `#define NPGG_USER_AUTH_INDEX 0x00000010`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L171) `#define NPGG_USER_AUTH_VALUE1 0x00000020`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L172) `#define NPGG_USER_AUTH_VALUE2 0x00000040`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L173) `#define NPGG_USER_AUTH_VALUE3 0x00000080`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L175) `#endif`

## Function list
- [L116–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L116-L151) `class GGAUTHS_EXPORT CCSAuth2` → [`CCSAuth2`](../../symbols/6c.md#sym-6cdb12bd759f2bea4d3aefb78a44893ee6aed8ef)
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L144) `inline void InitCSAuthState(PGG_CSAUTH_STATE m_CSAuthState)` → [`InitCSAuthState`](../../symbols/48.md#sym-48527f61ff6f4d274ac56a858b4929796ec33068)

### CCSAuth2 — [L116–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L116-L151)

`class GGAUTHS_EXPORT CCSAuth2`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L120) **call_expression** `CCSAuth2()`

### InitCSAuthState — [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L144)

`inline void InitCSAuthState(PGG_CSAUTH_STATE m_CSAuthState)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L144) **call_expression** `memset(m_CSAuthState, 0, sizeof(GG_CSAUTH_STATE))`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L144) **sizeof_expression** `sizeof(GG_CSAUTH_STATE)`

## Call-name cross-reference candidates
- [`CCSAuth2`](../../symbols/6c.md#sym-6cdb12bd759f2bea4d3aefb78a44893ee6aed8ef): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L120)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L144)

## Lexical fallback (review macro or parser coverage)
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L68) `} GG_VERSION, *PGG_VERSION;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L76) `} GG_CSAUTH_STATE, *PGG_CSAUTH_STATE;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L78) `typedef struct _GG_AUTH_PROTOCOL *PGG_AUTH_PROTOCOL;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L80) `GGAUTHS_API unsigned long __CDECL InitGameguardAuth(char* sGGPath, unsigned long dwNumActive, int useTimer, int useLog);`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L83) `GGAUTHS_API unsigned long __CDECL AddAuthProtocol(char* sDllName);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L86) `GGAUTHS_API int ModuleInfo(char* dest, int length);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L87) `GGAUTHS_API void NpLog(int mode, char* msg);`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L104) `} GG_UPREPORT, *PGG_UPREPORT;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L149) `int Info(char* dest, int length);`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L154) `typedef void* LPGGAUTH;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L163) `GGAUTHS_API int __CDECL GGAuthUserInfo(LPGGAUTH pGGAuth, char* dest, int length);`

## Parser issue locations
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L80) ERROR
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L81) ERROR
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L82) ERROR
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L83) ERROR
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L84) ERROR
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L85) ERROR
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L86) ERROR
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L87) ERROR
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L105) ERROR
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L123) ERROR
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L156) ERROR
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L157) ERROR
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L158) ERROR
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L159) ERROR
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L160) ERROR
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L161) ERROR
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L162) ERROR
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L163) ERROR
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L164) ERROR
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L165) ERROR
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L166) ERROR
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ggsrv.h#L174) ERROR
