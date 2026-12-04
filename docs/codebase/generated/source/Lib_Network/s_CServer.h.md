# RanSource/Lib_Network/s_CServer.h

Source: [RanSource/Lib_Network/s_CServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h)

- Encoding: `cp949`; lines: 268
- Parsed function definitions: 16; syntax errors: 7
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L20) `s_NetGlobal.h` — relative-exact: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L22) `s_CLock.h` — relative-exact: [RanSource/Lib_Network/s_CLock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CLock.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L23) `s_COverlapped.h` — relative-exact: [RanSource/Lib_Network/s_COverlapped.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L24) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L25) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L27) `s_CSystemInfo.h` — relative-exact: [RanSource/Lib_Network/s_CSystemInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSystemInfo.h)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L28) `s_CCfg.h` — relative-exact: [RanSource/Lib_Network/s_CCfg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CCfg.h)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L29) `s_CBit.h` — relative-exact: [RanSource/Lib_Network/s_CBit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CBit.h)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L30) `s_CSMsgList.h` — relative-exact: [RanSource/Lib_Network/s_CSMsgList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L31) `s_CAddressChecker.h` — relative-exact: [RanSource/Lib_Network/s_CAddressChecker.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L32) `s_CWhiteRock.h` — relative-exact: [RanSource/Lib_Network/s_CWhiteRock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L33) `../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L36) `../Lib_Client/G-Logic/GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L37) `DaumGameAuth.h` — relative-exact: [RanSource/Lib_Network/DaumGameAuth.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.h)

## Types, fields, declarations, enumerators and macros
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L15-L16) **preproc_def** `#define S_CSERVER_H_`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L41-L42) **preproc_def** `#define S_HEURISTIC_NUM 1 // IOCP Worker thread number per CPU`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L42-L43) **preproc_def** `#define S_HEURISTIC_QUEUE_SIZE 20 // 큐사이즈는 기본 최대사용자 X S_HEURISTIC_QUEUE_SIZE 배를 형성한다.`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L44-L45) **preproc_def** `#define S_SERVER_STOP 1`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L45-L46) **preproc_def** `#define S_SERVER_RUNING 2`
- [L46–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L46-L47) **preproc_def** `#define S_SERVER_PAUSE 3`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L48-L49) **preproc_def** `#define CHA_SAVE_TIME 1800000 // 1000 * 60 * 30 캐릭터 저장시간 30분`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L49-L50) **preproc_def** `#define CHA_SAVE_CHK_TIME 600000 // 1000 * 60 * 10 캐릭터 체크시간 10분`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L50-L51) **preproc_def** `#define FPS_UPDATE_TIME 60000 // 1000 * 60 FPS 표시 갱신시간 1분`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L51-L52) **preproc_def** `#define SERVER_STATE_CHK_TIME 3600000 // 1000 * 60 * 60 서버 상태 로그 기록 시간 60분`
- [L53–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L53-L54) **preproc_def** `#define HEARTBEAT_TIME 120000 // 1000 * 60 * 2 Heart beat time 2분`
- [L54–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L54-L55) **preproc_def** `#define SESSION_CHECK_TIME 30000// 1000 * 60 * 5 Session 상태 체크 5분`
- [L56–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L56-L57) **preproc_function_def** `#define SAFE_CLOSE_HANDLE(P) { if(P) { CloseHandle(P); P = INVALID_HANDLE_VALUE; } }`
- [L60–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L60-L224) **class_specifier** `CServer`
- [L63–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L63-L67) **declaration** `CServer( HWND hWnd, HWND hEditBox, HWND hEditBoxInfo, HWND hEditBoxStats );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L68) **declaration** `virtual ~CServer();`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L70) **type_definition** `typedef std::vector<STracingData> VEC_TRACING;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L71) **type_definition** `typedef VEC_TRACING::iterator VEC_TRACING_ITER;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L76) **field_declaration** `COverlapped* m_pRecvIOCP;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L77) **field_declaration** `COverlapped* m_pSendIOCP;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L79) **field_declaration** `COdbcManager* m_pDB;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L81) **field_declaration** `CSMsgManager* m_pRecvMsgManager;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L82) **field_declaration** `SERVER_UTIL::CBit m_Bit;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L84) **field_declaration** `DWORD m_dwHeartBeatTime;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L85) **field_declaration** `DWORD m_dwFrameTime;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L86) **field_declaration** `DWORD m_dwFrameCount;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L88) **field_declaration** `DWORD m_dwCpuCount;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L90) **field_declaration** `HANDLE m_hWorkerThread[MAX_WORKER_THREAD];`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L91) **field_declaration** `HANDLE m_hIOServer;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L92) **field_declaration** `HANDLE m_hAcceptThread;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L94) **field_declaration** `HANDLE m_hUpdateThread;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L95) **field_declaration** `HANDLE m_hUpdateQuitEvent;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L96) **field_declaration** `DWORD m_dwUpdateWaitTime;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L97) **field_declaration** `DWORD m_dwUpdateOldTime;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L98) **field_declaration** `DWORD m_dwUpdateFrame;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L102) **field_declaration** `HWND m_hEditBox;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L103) **field_declaration** `HWND m_hEditBoxInfo;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L104) **field_declaration** `HWND m_hEditBoxStats;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L105) **field_declaration** `HWND m_hWnd;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L108) **field_declaration** `SOCKET m_sServer;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L110) **field_declaration** `bool m_bTestServer;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L111) **field_declaration** `bool m_bAdult;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L112) **field_declaration** `bool m_bIsRunning;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L113) **field_declaration** `bool m_bUpdateEnd;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L114) **field_declaration** `bool m_bPK;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L115) **field_declaration** `bool m_bPKLess;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L116) **field_declaration** `int m_nStatus;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L117) **field_declaration** `int m_nPort;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L119) **field_declaration** `int m_nVersion;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L120) **field_declaration** `int m_nPatchVersion;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L122) **field_declaration** `int m_nServerGroup;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L123) **field_declaration** `int m_nServerNum;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L124) **field_declaration** `int m_nServerChannel;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L125) **field_declaration** `int m_nServerChannelNumber;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L127) **field_declaration** `int m_nMaxClient;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L128) **field_declaration** `int m_nMaxChannelUser;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L131) **field_declaration** `int m_nServiceProvider;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L132) **field_declaration** `char m_szAddress[MAX_IP_LENGTH+1];`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L133) **field_declaration** `char m_pRecvBuffer[NET_DATA_BUFSIZE];`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L135) **field_declaration** `DWORD m_dwWorkerThreadNumber;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L136) **field_declaration** `DWORD m_dwCompKey;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L138) **field_declaration** `bool m_bUseEventThread;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L140) **field_declaration** `DWORD m_dwLangSet;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L142) **field_declaration** `int m_nServerType;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L149) **field_declaration** `DWORD m_dwLastDropClient;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L151) **field_declaration** `bool m_bGameGuardInit;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L152) **field_declaration** `bool m_bGameGuardAuth;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L154) **field_declaration** `VEC_TRACING m_vecTracingData;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L156) **field_declaration** `char m_szEncrypt[ENCRYPT_KEY+1];`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L159) **field_declaration** `virtual int Start() = 0;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L160) **field_declaration** `virtual int Stop() = 0;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L161) **field_declaration** `virtual int Pause() = 0;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L162) **field_declaration** `virtual int Resume() = 0;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L163) **field_declaration** `virtual int ReStart() = 0;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L165) **field_declaration** `int StartCfg();`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L166) **field_declaration** `int StartIOCPList();`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L167) **field_declaration** `int StartMsgManager();`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L168) **field_declaration** `int StartIOCP();`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L169) **field_declaration** `virtual int StartClientManager() = 0;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L171) **field_declaration** `int StartWorkThread();`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L172) **field_declaration** `int StartUpdateThread();`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L173) **field_declaration** `int StartListenThread();`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L175) **field_declaration** `int StartDatabaseThread();`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L176) **field_declaration** `int StartLogDatabaseThread();`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L177) **field_declaration** `int StartUserDatabaseThread();`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L178) **field_declaration** `int StartWebDatabaseThread();`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L180) **field_declaration** `int StopListenThread();`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L181) **field_declaration** `int StopIOCPList();`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L182) **field_declaration** `int StopWorkThread();`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L183) **field_declaration** `int StopIOCP();`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L195) **field_declaration** `virtual int WorkProc() = 0;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L196) **field_declaration** `virtual int ListenProc() = 0;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L198) **field_declaration** `virtual int UpdateProc() = 0;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L199) **field_declaration** `virtual int DatabaseProc() = 0;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L200) **field_declaration** `virtual int LogDatabaseProc() = 0;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L201) **field_declaration** `virtual int UserDatabaseProc()= 0;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L202) **field_declaration** `virtual int WebDatabaseProc() = 0;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L204) **field_declaration** `void setUpdateFrame( DWORD dwFrame );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L206) **field_declaration** `virtual int InsertMsg( int nClient, void* pMsg ) = 0;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L213) **field_declaration** `LPPER_IO_OPERATION_DATA GetFreeOverIO( int nType=0 );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L214) **field_declaration** `void ReleaseOperationData( PER_IO_OPERATION_DATA* pData );`

## Conditional compilation and directives
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L14) `#ifndef S_CSERVER_H_`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L15) `#define S_CSERVER_H_`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L17) `#if _MSC_VER > 1000`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L19) `#endif`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L41) `#define S_HEURISTIC_NUM 1`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L42) `#define S_HEURISTIC_QUEUE_SIZE 20`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L44) `#define S_SERVER_STOP 1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L45) `#define S_SERVER_RUNING 2`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L46) `#define S_SERVER_PAUSE 3`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L48) `#define CHA_SAVE_TIME 1800000`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L49) `#define CHA_SAVE_CHK_TIME 600000`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L50) `#define FPS_UPDATE_TIME 60000`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L51) `#define SERVER_STATE_CHK_TIME 3600000`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L53) `#define HEARTBEAT_TIME 120000`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L54) `#define SESSION_CHECK_TIME 30000`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L56) `#define SAFE_CLOSE_HANDLE(P) { if(P) { CloseHandle(P); P = INVALID_HANDLE_VALUE; } }`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L268) `#endif`

## Function list
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L185) `int GetGameVersion()` → [`GetGameVersion`](../../symbols/35.md#sym-35778305ed4a7998bb5286c7e8eb7282d975379d)
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L186) `int GetLauncherVersion()` → [`GetLauncherVersion`](../../symbols/35.md#sym-3577181746abf9f560f3538ac9d82b980a5f3ca9)
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L188) `int GetServerGroup()` → [`GetServerGroup`](../../symbols/75.md#sym-75ff3b603db574e413f2df79c7f63527493d9fe8)
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L189) `int GetServerNum()` → [`GetServerNum`](../../symbols/0b.md#sym-0b710f3b837f4d350bd1f0aab49c3a227205d0e4)
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L190) `int GetServerChannel()` → [`GetServerChannel`](../../symbols/39.md#sym-3938f69e211afa9ffef5e79990a8a43a4be6fc32)
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L192) `int GetTypeServer()` → [`GetTypeServer`](../../symbols/33.md#sym-33cca987d1f44a14e3ba502ee9191ac1cf7d892e)
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L208) `bool IsRunning()` → [`IsRunning`](../../symbols/5c.md#sym-5c7c00d73e62f551a11c989c8ca9606dd71d77e9)
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L209) `int GetStatus()` → [`GetStatus`](../../symbols/55.md#sym-5575be3876a35616f2ed778ac0b73ebe184bae5b)
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L210) `void SetStatus(int nStatus)` → [`SetStatus`](../../symbols/31.md#sym-311f98437b49629edab961e13d39e7956d4f552f)
- [L226–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L226-L230) `static unsigned int WINAPI CServerListenProc( void* pThis )` → [`CServerListenProc`](../../symbols/b4.md#sym-b4a2f3028052bdc852af0a2d3ecfdcc4c00da37e)
- [L232–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L232-L236) `static unsigned int WINAPI CServerWorkProc( void* pThis )` → [`CServerWorkProc`](../../symbols/70.md#sym-70a5c77cb7d66c2e31a344533ebfa9b8de920e46)
- [L238–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L238-L242) `static unsigned int WINAPI CServerUpdateProc( void* pThis )` → [`CServerUpdateProc`](../../symbols/3d.md#sym-3df9652ee2bf7766c8cfb7489bbea38430842ef1)
- [L244–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L244-L248) `static unsigned int WINAPI CServerDatabaseProc( void* pThis )` → [`CServerDatabaseProc`](../../symbols/f1.md#sym-f1ab86e032f8b86aaf8003f2383eac383054a23f)
- [L250–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L250-L254) `static unsigned int WINAPI CServerLogDatabaseProc( void* pThis )` → [`CServerLogDatabaseProc`](../../symbols/2b.md#sym-2bb2253c12a7ce8dc88cb8fb8aa7d3a97fbbe15e)
- [L256–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L256-L260) `static unsigned int WINAPI CServerUserDatabaseProc( void* pThis )` → [`CServerUserDatabaseProc`](../../symbols/ea.md#sym-ea16b1bf22f8d1ef2ea268ccb9d661e5ccea0dc2)
- [L262–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L262-L266) `static unsigned int WINAPI CServerWebDatabaseProc( void* pThis )` → [`CServerWebDatabaseProc`](../../symbols/9f.md#sym-9f409d99ad9022a6f715e5ff00baa3a690c9987a)

### GetGameVersion — [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L185)

`int GetGameVersion()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L185) **return_statement** `return m_nVersion;`

### GetLauncherVersion — [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L186)

`int GetLauncherVersion()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L186) **return_statement** `return m_nPatchVersion;`

### GetServerGroup — [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L188)

`int GetServerGroup()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L188) **return_statement** `return m_nServerGroup;`

### GetServerNum — [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L189)

`int GetServerNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L189) **return_statement** `return m_nServerNum;`

### GetServerChannel — [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L190)

`int GetServerChannel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L190) **return_statement** `return m_nServerChannel;`

### GetTypeServer — [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L192)

`int GetTypeServer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L192) **return_statement** `return m_nServerType;`

### IsRunning — [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L208)

`bool IsRunning()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L208) **return_statement** `return m_bIsRunning;`

### GetStatus — [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L209)

`int GetStatus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L209) **return_statement** `return m_nStatus;`

### SetStatus — [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L210)

`void SetStatus(int nStatus)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L210) **assignment_expression** `m_nStatus = nStatus`

### CServerListenProc — [L226–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L226-L230)

`static unsigned int WINAPI CServerListenProc( void* pThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L228) **cast_expression** `(CServer*) pThis`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L228) **init_declarator** `* pTemp = (CServer*) pThis`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L229) **call_expression** `pTemp->ListenProc()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L229) **return_statement** `return pTemp->ListenProc();`

### CServerWorkProc — [L232–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L232-L236)

`static unsigned int WINAPI CServerWorkProc( void* pThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L234) **cast_expression** `(CServer*) pThis`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L234) **init_declarator** `* pTemp = (CServer*) pThis`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L235) **call_expression** `pTemp->WorkProc()`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L235) **return_statement** `return pTemp->WorkProc();`

### CServerUpdateProc — [L238–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L238-L242)

`static unsigned int WINAPI CServerUpdateProc( void* pThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L240) **cast_expression** `(CServer*) pThis`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L240) **init_declarator** `* pTemp = (CServer*) pThis`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L241) **call_expression** `pTemp->UpdateProc()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L241) **return_statement** `return pTemp->UpdateProc();`

### CServerDatabaseProc — [L244–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L244-L248)

`static unsigned int WINAPI CServerDatabaseProc( void* pThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L246) **cast_expression** `(CServer*) pThis`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L246) **init_declarator** `* pTemp = (CServer*) pThis`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L247) **call_expression** `pTemp->DatabaseProc()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L247) **return_statement** `return pTemp->DatabaseProc();`

### CServerLogDatabaseProc — [L250–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L250-L254)

`static unsigned int WINAPI CServerLogDatabaseProc( void* pThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L252) **cast_expression** `(CServer*) pThis`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L252) **init_declarator** `* pTemp = (CServer*) pThis`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L253) **call_expression** `pTemp->LogDatabaseProc()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L253) **return_statement** `return pTemp->LogDatabaseProc();`

### CServerUserDatabaseProc — [L256–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L256-L260)

`static unsigned int WINAPI CServerUserDatabaseProc( void* pThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L258) **cast_expression** `(CServer*) pThis`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L258) **init_declarator** `* pTemp = (CServer*) pThis`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L259) **call_expression** `pTemp->UserDatabaseProc()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L259) **return_statement** `return pTemp->UserDatabaseProc();`

### CServerWebDatabaseProc — [L262–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L262-L266)

`static unsigned int WINAPI CServerWebDatabaseProc( void* pThis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L264) **cast_expression** `(CServer*) pThis`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L264) **init_declarator** `* pTemp = (CServer*) pThis`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L265) **call_expression** `pTemp->WebDatabaseProc()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L265) **return_statement** `return pTemp->WebDatabaseProc();`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L17) **binary_expression** `_MSC_VER > 1000`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L132) **binary_expression** `MAX_IP_LENGTH+1`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L156) **binary_expression** `ENCRYPT_KEY+1`

## Call-name cross-reference candidates
- [`DatabaseProc`](../../symbols/15.md#sym-150b83b639629df23f82a9c80bbeffe878e3e40e): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L247)
- [`ListenProc`](../../symbols/eb.md#sym-eb825741d24e5c59271f8a288975b657b7a3dfb9): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L229)
- [`LogDatabaseProc`](../../symbols/ed.md#sym-ed8ec18ed2ae8d88fac3d5c57ede1d774bd43bfb): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L253)
- [`UpdateProc`](../../symbols/8d.md#sym-8d9f75712abb01057c371726f7e31c1a684421e7): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L241)
- [`UserDatabaseProc`](../../symbols/0e.md#sym-0e80e4e196b6ecd716f1c9f3aef1148dab99d6ae): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L259)
- [`WebDatabaseProc`](../../symbols/6a.md#sym-6a530701de7881f77501797a6ac57f7c4c334657): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L265)
- [`WorkProc`](../../symbols/d9.md#sym-d94638fdeb37981c911fbca0163d10df48567104): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L235)

## Lexical fallback (review macro or parser coverage)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L76) `COverlapped* m_pRecvIOCP;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L77) `COverlapped* m_pSendIOCP;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L79) `COdbcManager* m_pDB;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L81) `CSMsgManager* m_pRecvMsgManager;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L159) `virtual int Start() = 0;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L160) `virtual int Stop() = 0;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L161) `virtual int Pause() = 0;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L162) `virtual int Resume() = 0;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L163) `virtual int ReStart() = 0;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L169) `virtual int StartClientManager() = 0;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L195) `virtual int WorkProc() = 0;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L196) `virtual int ListenProc() = 0;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L198) `virtual int UpdateProc() = 0;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L199) `virtual int DatabaseProc() = 0;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L200) `virtual int LogDatabaseProc() = 0;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L201) `virtual int UserDatabaseProc()= 0;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L202) `virtual int WebDatabaseProc() = 0;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L206) `virtual int InsertMsg( int nClient, void* pMsg ) = 0;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L214) `void ReleaseOperationData( PER_IO_OPERATION_DATA* pData );`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L226) `static unsigned int WINAPI CServerListenProc( void* pThis )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L232) `static unsigned int WINAPI CServerWorkProc( void* pThis )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L238) `static unsigned int WINAPI CServerUpdateProc( void* pThis )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L244) `static unsigned int WINAPI CServerDatabaseProc( void* pThis )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L250) `static unsigned int WINAPI CServerLogDatabaseProc( void* pThis )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L256) `static unsigned int WINAPI CServerUserDatabaseProc( void* pThis )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L262) `static unsigned int WINAPI CServerWebDatabaseProc( void* pThis )`

## Parser issue locations
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L226) ERROR
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L232) ERROR
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L238) ERROR
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L244) ERROR
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L250) ERROR
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L256) ERROR
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CServer.h#L262) ERROR
