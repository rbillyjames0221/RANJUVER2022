# RanSource/Tik/Include/ggsrv25.h

Source: [RanSource/Tik/Include/ggsrv25.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h)

- Encoding: `cp949`; lines: 174
- Parsed function definitions: 2; syntax errors: 22
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L2-L3) **preproc_def** `#define _GG_AUTH_SERVER_H_`
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L5-L6) **preproc_def** `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L6-L7) **preproc_def** `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L7-L8) **preproc_def** `#define __CDECL __cdecl`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L9-L10) **preproc_def** `#define GGAUTHS_API extern "<string>"`
- [L11–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L11-L13) **preproc_def** `#define GGAUTHS_EXPORT #define __CDECL`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L16-L17) **preproc_def** `#define ERROR_SUCCESS 0 //일반적인 성공`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L18-L19) **preproc_def** `#define NPGG_INFO_SUCCESS 0 //GetInfo() func success.`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L19-L20) **preproc_def** `#define NPGG_INFO_ERROR_NOTENOUGHFMEMORY 1 //Need more memory`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L20-L21) **preproc_def** `#define ERROR_GGAUTH_FAIL_MEM_ALLOC 1 //CS인증 모듈 로딩시 메모리 부족`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L21-L22) **preproc_def** `#define ERROR_GGAUTH_FAIL_LOAD_DLL 2 //CS인증 모듈(*.dll, *.so) 로딩 실패`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L22-L23) **preproc_def** `#define ERROR_GGAUTH_FAIL_GET_PROC 3 //CS인증 모듈의 export 함수 설정 실패`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L23-L24) **preproc_def** `#define ERROR_GGAUTH_FAIL_BEFORE_INIT 4 //비정상 동작 <- critical error`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L24-L25) **preproc_def** `#define ERROR_GGAUTH_FAIL_LOAD_CFG 5 //서버인증 모듈 설정 파일 로딩 실패.`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L25-L26) **preproc_def** `#define ERROR_GGAUTH_INVALID_PARAM 10 // 함수 호출시 잘못된 인자값을 넘겼을 경우`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L26-L27) **preproc_def** `#define ERROR_GGAUTH_NO_REPLY 11 // 응답없음. GetAuthQuery() 가 CheckAuthAnswer()하기전에 두번 불려지면 같은에러 발생`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L27-L28) **preproc_def** `#define ERROR_GGAUTH_INVALID_PROTOCOL_VERSION 12 // CS인증 모듈 프로토콜 번호(ggauth##.dll) 틀림`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L28-L29) **preproc_def** `#define ERROR_GGAUTH_INVALID_REPLY 13 // 응답값 틀림.`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L29-L30) **preproc_def** `#define ERROR_GGAUTH_INVALID_GAMEGUARD_VER 14 //게임가드 버젼검사. 라이브러리 2.5에서 추가됨(cs인증모듈 50번 이상)`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L30-L31) **preproc_def** `#define ERROR_GGAUTH_SETSTATE_ERROR 20 // SetCSAuthState() 호출 시 m_CSAuthState가 NULL이거나..`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L32-L33) **preproc_def** `#define ERROR_GGAUTH_INVALID_GAMEMON_VER 101 //`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L33-L34) **preproc_def** `#define ERROR_GGAUTH_INVALID_GAMEMON_VER_CODE 102 //`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L35-L36) **preproc_def** `#define ERROR_GGAUTH_RETRY_QUERY 200`
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L37-L38) **preproc_def** `#define NPGG_CHECKUPDATED_VERIFIED 0 //csa.CheckUpdated() 함수 리턴값. 현재 버전 사용자`
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L38-L39) **preproc_def** `#define NPGG_CHECKUPDATED_NOTREADY 1 //csa.CheckUpdated() 함수 리턴값. 버전검사를 하기 전. 버전에 대한 정보가 없음.`
- [L39–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L39-L40) **preproc_def** `#define NPGG_CHECKUPDATED_HIGH 2 //csa.CheckUpdated() 함수 리턴값. 현재 버전보다 높은 사용자`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L40-L41) **preproc_def** `#define NPGG_CHECKUPDATED_LOW 3 //csa.CheckUpdated() 함수 리턴값. 현재 버전보다 낮은 사용자`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L42-L43) **preproc_def** `#define NPLOG_DEBUG 0x00000001 // 디버깅 메세지`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L43-L44) **preproc_def** `#define NPLOG_ERROR 0x00000002 // 에러 메세지`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L45-L46) **preproc_def** `#define NPLOG_ENABLE_DEBUG 0x00000001 // 디버깅 메세지 생성함`
- [L46–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L46-L47) **preproc_def** `#define NPLOG_ENABLE_ERROR 0x00000002 // 에러 메세지 생성함`
- [L50–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L50-L56) **struct_specifier** `_GG_AUTH_DATA`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L52) **field_declaration** `unsigned long dwIndex;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L53) **field_declaration** `unsigned long dwValue1;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L54) **field_declaration** `unsigned long dwValue2;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L55) **field_declaration** `unsigned long dwValue3;`
- [L59–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L59-L66) **struct_specifier** `_GG_VERSION`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L61) **field_declaration** `unsigned long dwGGVer;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L62) **field_declaration** `unsigned short wYear;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L63) **field_declaration** `unsigned short wMonth;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L64) **field_declaration** `unsigned short wDay;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L65) **field_declaration** `unsigned short wNum;`
- [L69–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L69-L74) **struct_specifier** `_GG_CSAUTH_STATE`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L71) **field_declaration** `unsigned long m_PrtcVersion;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L72) **field_declaration** `unsigned long m_GGVersion;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L73) **field_declaration** `unsigned long m_UserFlag;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L76) **struct_specifier** `_GG_AUTH_PROTOCOL`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L78) **declaration** `GGAUTHS_API unsigned long __CDECL InitGameguardAuth(char* sGGPath, unsigned long dwNumActive, int useTimer, int useLog);`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L79) **declaration** `GGAUTHS_API void __CDECL CleanupGameguardAuth();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L80) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthUpdateTimer();`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L81) **declaration** `GGAUTHS_API unsigned long __CDECL AddAuthProtocol(char* sDllName);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L82) **declaration** `GGAUTHS_API unsigned long __CDECL SetGGVerLimit(unsigned long nLimitVer);`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L83) **declaration** `GGAUTHS_API unsigned long __CDECL SetUpdateCondition(int nTimeLimit, int nCondition);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L84) **declaration** `GGAUTHS_API int ModuleInfo(char* dest, int length);`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L85) **declaration** `GGAUTHS_API void NpLog(int mode, char* msg);`
- [L97–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L97-L102) **struct_specifier** `_GG_UPREPORT`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L99) **field_declaration** `unsigned long dwBefore;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L100) **field_declaration** `unsigned long dwNext;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L101) **field_declaration** `int nType;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L103) **declaration** `GGAUTHS_API void GGAuthUpdateCallback(PGG_UPREPORT report);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L114) **class_specifier** `GGAUTHS_EXPORT`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L152) **type_definition** `typedef void* LPGGAUTH;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L154) **declaration** `GGAUTHS_API LPGGAUTH __CDECL GGAuthCreateUser();`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L155) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthDeleteUser(LPGGAUTH pGGAuth);`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L156) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthInitUser(LPGGAUTH pGGAuth);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L157) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthCloseUser(LPGGAUTH pGGAuth);`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L158) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthGetQuery(LPGGAUTH pGGAuth, PGG_AUTH_DATA pAuthData);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L159) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthCheckAnswer(LPGGAUTH pGGAuth, PGG_AUTH_DATA pAuthData);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L160) **declaration** `GGAUTHS_API int __CDECL GGAuthCheckUpdated(LPGGAUTH pGGAuth);`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L161) **declaration** `GGAUTHS_API int __CDECL GGAuthUserInfo(LPGGAUTH pGGAuth, char* dest, int length);`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L162) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthGetState(LPGGAUTH pGGAuth, PGG_CSAUTH_STATE pAuthState);`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L163) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthSetState(LPGGAUTH pGGAuth, PGG_CSAUTH_STATE pAuthState);`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L164) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthSetSecureOrder(LPGGAUTH pGGAuth);`
- [L166–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L166-L167) **preproc_def** `#define NPGG_USER_AUTH_QUERY 0x00000001 //GGAuthGetUserValue() 의 전달 플래그 Query`
- [L167–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L167-L168) **preproc_def** `#define NPGG_USER_AUTH_ANSWER 0x00000002 //GGAuthGetUserValue() 의 전달 플래그 Answer`
- [L168–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L168-L169) **preproc_def** `#define NPGG_USER_AUTH_INDEX 0x00000010 //GGAuthGetUserValue() 의 전달 플래그 index`
- [L169–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L169-L170) **preproc_def** `#define NPGG_USER_AUTH_VALUE1 0x00000020 //GGAuthGetUserValue() 의 전달 플래그 Value1`
- [L170–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L170-L171) **preproc_def** `#define NPGG_USER_AUTH_VALUE2 0x00000040 //GGAuthGetUserValue() 의 전달 플래그 Value2`
- [L171–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L171-L172) **preproc_def** `#define NPGG_USER_AUTH_VALUE3 0x00000080 //GGAuthGetUserValue() 의 전달 플래그 Value3`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L172) **declaration** `GGAUTHS_API unsigned long __CDECL GGAuthGetUserValue(LPGGAUTH pGGAuth, int type);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L1) `#ifndef _GG_AUTH_SERVER_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L2) `#define _GG_AUTH_SERVER_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L4) `#ifdef _EXPORT_DLL`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L5) `#define GGAUTHS_API extern "<string>" __declspec(dllexport)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L6) `#define GGAUTHS_EXPORT __declspec(dllexport)`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L7) `#define __CDECL __cdecl`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L8) `#else`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L9) `#define GGAUTHS_API extern "<string>"`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L11) `#define GGAUTHS_EXPORT`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L12) `#define __CDECL`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L13) `#endif`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L15) `#ifndef ERROR_SUCCESS`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L16) `#define ERROR_SUCCESS 0`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L17) `#endif`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L18) `#define NPGG_INFO_SUCCESS 0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L19) `#define NPGG_INFO_ERROR_NOTENOUGHFMEMORY 1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L20) `#define ERROR_GGAUTH_FAIL_MEM_ALLOC 1`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L21) `#define ERROR_GGAUTH_FAIL_LOAD_DLL 2`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L22) `#define ERROR_GGAUTH_FAIL_GET_PROC 3`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L23) `#define ERROR_GGAUTH_FAIL_BEFORE_INIT 4`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L24) `#define ERROR_GGAUTH_FAIL_LOAD_CFG 5`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L25) `#define ERROR_GGAUTH_INVALID_PARAM 10`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L26) `#define ERROR_GGAUTH_NO_REPLY 11`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L27) `#define ERROR_GGAUTH_INVALID_PROTOCOL_VERSION 12`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L28) `#define ERROR_GGAUTH_INVALID_REPLY 13`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L29) `#define ERROR_GGAUTH_INVALID_GAMEGUARD_VER 14`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L30) `#define ERROR_GGAUTH_SETSTATE_ERROR 20`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L32) `#define ERROR_GGAUTH_INVALID_GAMEMON_VER 101`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L33) `#define ERROR_GGAUTH_INVALID_GAMEMON_VER_CODE 102`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L35) `#define ERROR_GGAUTH_RETRY_QUERY 200`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L37) `#define NPGG_CHECKUPDATED_VERIFIED 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L38) `#define NPGG_CHECKUPDATED_NOTREADY 1`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L39) `#define NPGG_CHECKUPDATED_HIGH 2`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L40) `#define NPGG_CHECKUPDATED_LOW 3`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L42) `#define NPLOG_DEBUG 0x00000001`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L43) `#define NPLOG_ERROR 0x00000002`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L45) `#define NPLOG_ENABLE_DEBUG 0x00000001`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L46) `#define NPLOG_ENABLE_ERROR 0x00000002`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L166) `#define NPGG_USER_AUTH_QUERY 0x00000001`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L167) `#define NPGG_USER_AUTH_ANSWER 0x00000002`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L168) `#define NPGG_USER_AUTH_INDEX 0x00000010`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L169) `#define NPGG_USER_AUTH_VALUE1 0x00000020`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L170) `#define NPGG_USER_AUTH_VALUE2 0x00000040`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L171) `#define NPGG_USER_AUTH_VALUE3 0x00000080`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L173) `#endif`

## Function list
- [L114–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L114-L149) `class GGAUTHS_EXPORT CCSAuth2` → [`CCSAuth2`](../../../symbols/6c.md#sym-6cdb12bd759f2bea4d3aefb78a44893ee6aed8ef)
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L142) `inline void InitCSAuthState(PGG_CSAUTH_STATE m_CSAuthState)` → [`InitCSAuthState`](../../../symbols/48.md#sym-48527f61ff6f4d274ac56a858b4929796ec33068)

### CCSAuth2 — [L114–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L114-L149)

`class GGAUTHS_EXPORT CCSAuth2`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L118) **call_expression** `CCSAuth2()`

### InitCSAuthState — [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L142)

`inline void InitCSAuthState(PGG_CSAUTH_STATE m_CSAuthState)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L142) **call_expression** `memset(m_CSAuthState, 0, sizeof(GG_CSAUTH_STATE))`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L142) **sizeof_expression** `sizeof(GG_CSAUTH_STATE)`

## Call-name cross-reference candidates
- [`CCSAuth2`](../../../symbols/6c.md#sym-6cdb12bd759f2bea4d3aefb78a44893ee6aed8ef): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L118)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L142)

## Lexical fallback (review macro or parser coverage)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L56) `} GG_AUTH_DATA, *PGG_AUTH_DATA;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L66) `} GG_VERSION, *PGG_VERSION;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L74) `} GG_CSAUTH_STATE, *PGG_CSAUTH_STATE;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L76) `typedef struct _GG_AUTH_PROTOCOL *PGG_AUTH_PROTOCOL;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L78) `GGAUTHS_API unsigned long __CDECL InitGameguardAuth(char* sGGPath, unsigned long dwNumActive, int useTimer, int useLog);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L81) `GGAUTHS_API unsigned long __CDECL AddAuthProtocol(char* sDllName);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L84) `GGAUTHS_API int ModuleInfo(char* dest, int length);`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L85) `GGAUTHS_API void NpLog(int mode, char* msg);`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L102) `} GG_UPREPORT, *PGG_UPREPORT;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L147) `int Info(char* dest, int length);`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L152) `typedef void* LPGGAUTH;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L161) `GGAUTHS_API int __CDECL GGAuthUserInfo(LPGGAUTH pGGAuth, char* dest, int length);`

## Parser issue locations
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L78) ERROR
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L79) ERROR
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L80) ERROR
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L81) ERROR
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L82) ERROR
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L83) ERROR
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L84) ERROR
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L85) ERROR
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L103) ERROR
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L121) ERROR
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L154) ERROR
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L155) ERROR
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L156) ERROR
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L157) ERROR
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L158) ERROR
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L159) ERROR
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L160) ERROR
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L161) ERROR
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L162) ERROR
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L163) ERROR
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L164) ERROR
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/ggsrv25.h#L172) ERROR
