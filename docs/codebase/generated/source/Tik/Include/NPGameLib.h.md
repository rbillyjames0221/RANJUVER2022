# RanSource/Tik/Include/NPGameLib.h

Source: [RanSource/Tik/Include/NPGameLib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h)

- Encoding: `utf-8-sig`; lines: 251
- Parsed function definitions: 10; syntax errors: 25
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L10) `nProtect.h` — relative-exact: [RanSource/Tik/Include/nProtect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/nProtect.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L9-L10) **preproc_def** `#define __NPGAMELIB_H__`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L15-L16) **preproc_def** `#define NPGAMEDLL_API __declspec(dllexport)`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L17-L18) **preproc_def** `#define NPGAMEDLL_API`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L22-L23) **preproc_def** `#define NPGAMEMON_UNDEFINED 1000 // Undefined message`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L23-L24) **preproc_def** `#define NPGAMEMON_COMM_ERROR 1001 // Communication error`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L24-L25) **preproc_def** `#define NPGAMEMON_COMM_CLOSE 1002 // Communication closing`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L26-L27) **preproc_def** `#define NPGAMEMON_SPEEDHACK 1011 // SpeedHack detected`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L27-L28) **preproc_def** `#define NPGAMEMON_GAMEHACK_KILLED 1012 // GameHack killed`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L28-L29) **preproc_def** `#define NPGAMEMON_GAMEHACK_DETECT 1013 // GameHack detected`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L29-L30) **preproc_def** `#define NPGAMEMON_INIT_ERROR 1014 // GameMon Init Error`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L30-L31) **preproc_def** `#define NPGAMEMON_GAMEHACK_DOUBT 1015 // GameHack doubt`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L31-L32) **preproc_def** `#define NPGAMEMON_CHECK_CSAUTH 1016 // CSAuth`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L32-L33) **preproc_def** `#define NPGAMEMON_CHECK_CSAUTH2 1017 // CSAuth2`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L35-L36) **preproc_def** `#define NPGAMEMON_ERROR_EXIST 110 // GameMon Already Exist`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L36-L37) **preproc_def** `#define NPGAMEMON_ERROR_CREATE 111 // GameGuard Directory Create Error`
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L37-L38) **preproc_def** `#define NPGAMEMON_ERROR_NPSCAN 112 // npscan.des Error`
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L38-L39) **preproc_def** `#define NPGAMEMON_ERROR_THREAD 113 // CreateThread Error`
- [L39–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L39-L40) **preproc_def** `#define NPGAMEMON_ERROR_INIT 114 // GameMon Initialize Error`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L40-L41) **preproc_def** `#define NPGAMEMON_ERROR_GAME_EXIST 115 // Game Instance Already Exist`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L41-L42) **preproc_def** `#define NPGAMEMON_ERROR_AUTH_INI 120 // .ini Authentication Fail`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L42-L43) **preproc_def** `#define NPGAMEMON_ERROR_AUTH_NPGMUP 121 // npgmup.des Authentication Fail`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L43-L44) **preproc_def** `#define NPGAMEMON_ERROR_AUTH_GAMEMON 122 // GameMon.des Authentication Fail`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L44-L45) **preproc_def** `#define NPGAMEMON_ERROR_AUTH_NEWUP 123 // npgmup.des.new Auth Fail`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L45-L46) **preproc_def** `#define NPGAMEMON_ERROR_AUTH_GAMEGUARD 124 // GameGuard.des Authentication Fail`
- [L46–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L46-L47) **preproc_def** `#define NPGAMEMON_ERROR_AUTH_DLL 125 // NPGameDLL.dll Authentication Fail`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L47-L48) **preproc_def** `#define NPGAMEMON_ERROR_DECRYPT 130 // .ini File Decryption Fail`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L48-L49) **preproc_def** `#define NPGAMEMON_ERROR_CORRUPT_INI 141 // Corrupt ini file Error`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L49-L50) **preproc_def** `#define NPGAMEMON_ERROR_CORRUPT_INI2 142 // Not match GameName in ini file Error`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L50-L51) **preproc_def** `#define NPGAMEMON_ERROR_NFOUND_INI 150 // ini File not Found`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L51-L52) **preproc_def** `#define NPGAMEMON_ERROR_NFOUND_NPGMUP 151 // npgmup.des not found`
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L52-L53) **preproc_def** `#define NPGAMEMON_ERROR_NFOUND_NEWUP 152 // npgmup.des.new not found`
- [L53–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L53-L54) **preproc_def** `#define NPGAMEMON_ERROR_NFOUND_GG 153 // GameGuard.des not found`
- [L54–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L54-L55) **preproc_def** `#define NPGAMEMON_ERROR_NFOUND_GM 154 // GameMon.des not found`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L55-L56) **preproc_def** `#define NPGAMEMON_ERROR_CRYPTOAPI 155 // rsabase.dll is corrupted`
- [L56–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L56-L57) **preproc_def** `#define NPGAMEMON_ERROR_COMM 160 // Communication Init Error`
- [L57–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L57-L58) **preproc_def** `#define NPGAMEMON_ERROR_EXECUTE 170 // GameMon Execute Error`
- [L58–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L58-L59) **preproc_def** `#define NPGAMEMON_ERROR_EVENT 171 // GameMon Event Create Error`
- [L59–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L59-L60) **preproc_def** `#define NPGAMEMON_ERROR_NPGMUP 180 // npgmup.dll Error`
- [L60–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L60-L61) **preproc_def** `#define NPGAMEMON_ERROR_MOVE_INI 191 // Move ini Error`
- [L61–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L61-L62) **preproc_def** `#define NPGAMEMON_ERROR_MOVE_NEWUP 192 // Move npgmup.des.new Error`
- [L63–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L63-L64) **preproc_def** `#define NPGAMEMON_ERROR_ILLEGAL_PRG 200 // Detected a illegal program`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L65-L66) **preproc_def** `#define NPGAMEMON_ERROR_GAMEMON 210 // GameMon Init Error`
- [L66–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L66-L67) **preproc_def** `#define NPGAMEMON_ERROR_SPEEDCHECK 220 // SpeedCheck Init Error`
- [L67–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L67-L68) **preproc_def** `#define NPGAMEMON_ERROR_GAMEGUARD 230 // GameGuard Init Error`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L71-L72) **preproc_def** `#define NPGMUP_ERROR_DOWNCFG 340 // Download Error`
- [L72–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L72-L73) **preproc_def** `#define NPGMUP_ERROR_ABORT 350 // Canceled by User`
- [L73–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L73-L74) **preproc_def** `#define NPGMUP_ERROR_AUTH 360 // File Authentication Error`
- [L74–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L74-L75) **preproc_def** `#define NPGMUP_ERROR_AUTH_INI 361 // .ini Authentication Error`
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L75-L76) **preproc_def** `#define NPGMUP_ERROR_DECRYPT 370 // .ini Decrypt Error`
- [L76–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L76-L77) **preproc_def** `#define NPGMUP_ERROR_CONNECT 380 // Connect to update server Fail`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L77-L78) **preproc_def** `#define NPGMUP_ERROR_INI 390 // .ini is corrupted`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L79-L80) **preproc_def** `#define NPGAMEMON_SUCCESS 0x755 // GameMon Initialize Success`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L95) **declaration** `NPGAMEDLL_API DWORD __cdecl CheckNPGameMon();`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L96) **declaration** `NPGAMEDLL_API BOOL __cdecl CloseNPGameMon();`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L97) **declaration** `NPGAMEDLL_API DWORD __cdecl InitNPGameMon();`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L98) **declaration** `NPGAMEDLL_API void __cdecl SetHwndToGameMon(HWND hWnd);`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L99) **declaration** `NPGAMEDLL_API DWORD __cdecl PreInitNPGameMonA(LPCSTR szGameName);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L100) **declaration** `NPGAMEDLL_API DWORD __cdecl PreInitNPGameMonW(LPCWSTR szGameName);`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L101) **declaration** `NPGAMEDLL_API BOOL __cdecl SendUserIDToGameMonA(LPCSTR szUserID);`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L102) **declaration** `NPGAMEDLL_API BOOL __cdecl SendUserIDToGameMonW(LPCWSTR szUserID);`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L103) **declaration** `NPGAMEDLL_API BOOL __cdecl SendCSAuthToGameMon(DWORD dwAuth);`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L104) **declaration** `NPGAMEDLL_API BOOL __cdecl SendCSAuth2ToGameMon(PGG_AUTH_DATA pAuth);`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L105) **declaration** `NPGAMEDLL_API LPSTR __cdecl NPDect(LPSTR lpszString);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L106) **declaration** `NPGAMEDLL_API BOOL __cdecl NPGuardData(LPVOID lpData, DWORD dwSize);`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L107) **declaration** `NPGAMEDLL_API BOOL __cdecl NPReleaseData(LPVOID lpData, DWORD dwSize);`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L108) **declaration** `NPGAMEDLL_API LPCSTR __cdecl GetInfoFromGameMon();`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L109) **declaration** `NPGAMEDLL_API void __cdecl RunFAQWebPage(DWORD dwUpdateResult);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L111) **declaration** `NPGAMEDLL_API DWORD __cdecl InitPacketProtect(LPCTSTR lpszUserKey);`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L112) **declaration** `NPGAMEDLL_API DWORD __cdecl EncryptPacket(LPVOID lpData, DWORD dwLength);`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L113) **declaration** `NPGAMEDLL_API DWORD __cdecl DecryptPacket(LPVOID lpData, DWORD dwLength);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L114) **declaration** `NPGAMEDLL_API DWORD __cdecl EncryptPeerPacket(LPVOID lpData, DWORD dwLength);`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L115) **declaration** `NPGAMEDLL_API DWORD __cdecl DecryptPeerPacket(LPVOID lpData, DWORD dwLength);`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L116) **declaration** `NPGAMEDLL_API DWORD __cdecl PPGetLastError();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L119) **type_definition** `typedef BOOL (CALLBACK *NPGMCALLBACK)(DWORD dwMsg, DWORD dwArg);`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L120) **declaration** `NPGAMEDLL_API void __cdecl SetCallbackToGameMon(NPGMCALLBACK fnCallback);`
- [L128–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L128-L129) **preproc_def** `#define PreInitNPGameMon PreInitNPGameMonW`
- [L129–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L129-L130) **preproc_def** `#define SendUserIDToGameMon SendUserIDToGameMonW`
- [L131–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L131-L132) **preproc_def** `#define PreInitNPGameMon PreInitNPGameMonA`
- [L132–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L132-L133) **preproc_def** `#define SendUserIDToGameMon SendUserIDToGameMonA`
- [L139–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L139-L226) **class_specifier** `CNPGameLib`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L224) **declaration** `CNPGameLib(const CNPGameLib &rhs);`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L225) **field_declaration** `CNPGameLib &operator=(const CNPGameLib &rhs);`
- [L230–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L230-L246) **class_specifier** `CNPDword`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L233) **declaration** `CNPDword();`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L235) **declaration** `~CNPDword();`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L236) **field_declaration** `DWORD Get();`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L237) **field_declaration** `void Set(DWORD dwValue);`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L240) **field_declaration** `void Guard();`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L241) **field_declaration** `void Release();`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L244) **field_declaration** `LPDWORD m_pValue;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L245) **field_declaration** `DWORD m_dwSize;`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L8) `#ifndef __NPGAMELIB_H__`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L9) `#define __NPGAMELIB_H__`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L14) `#ifdef NPGAMEDLL_EXPORTS`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L15) `#define NPGAMEDLL_API __declspec(dllexport)`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L16) `#else`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L17) `#define NPGAMEDLL_API`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L18) `#endif`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L22) `#define NPGAMEMON_UNDEFINED 1000`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L23) `#define NPGAMEMON_COMM_ERROR 1001`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L24) `#define NPGAMEMON_COMM_CLOSE 1002`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L26) `#define NPGAMEMON_SPEEDHACK 1011`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L27) `#define NPGAMEMON_GAMEHACK_KILLED 1012`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L28) `#define NPGAMEMON_GAMEHACK_DETECT 1013`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L29) `#define NPGAMEMON_INIT_ERROR 1014`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L30) `#define NPGAMEMON_GAMEHACK_DOUBT 1015`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L31) `#define NPGAMEMON_CHECK_CSAUTH 1016`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L32) `#define NPGAMEMON_CHECK_CSAUTH2 1017`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L35) `#define NPGAMEMON_ERROR_EXIST 110`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L36) `#define NPGAMEMON_ERROR_CREATE 111`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L37) `#define NPGAMEMON_ERROR_NPSCAN 112`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L38) `#define NPGAMEMON_ERROR_THREAD 113`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L39) `#define NPGAMEMON_ERROR_INIT 114`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L40) `#define NPGAMEMON_ERROR_GAME_EXIST 115`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L41) `#define NPGAMEMON_ERROR_AUTH_INI 120`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L42) `#define NPGAMEMON_ERROR_AUTH_NPGMUP 121`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L43) `#define NPGAMEMON_ERROR_AUTH_GAMEMON 122`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L44) `#define NPGAMEMON_ERROR_AUTH_NEWUP 123`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L45) `#define NPGAMEMON_ERROR_AUTH_GAMEGUARD 124`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L46) `#define NPGAMEMON_ERROR_AUTH_DLL 125`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L47) `#define NPGAMEMON_ERROR_DECRYPT 130`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L48) `#define NPGAMEMON_ERROR_CORRUPT_INI 141`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L49) `#define NPGAMEMON_ERROR_CORRUPT_INI2 142`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L50) `#define NPGAMEMON_ERROR_NFOUND_INI 150`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L51) `#define NPGAMEMON_ERROR_NFOUND_NPGMUP 151`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L52) `#define NPGAMEMON_ERROR_NFOUND_NEWUP 152`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L53) `#define NPGAMEMON_ERROR_NFOUND_GG 153`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L54) `#define NPGAMEMON_ERROR_NFOUND_GM 154`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L55) `#define NPGAMEMON_ERROR_CRYPTOAPI 155`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L56) `#define NPGAMEMON_ERROR_COMM 160`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L57) `#define NPGAMEMON_ERROR_EXECUTE 170`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L58) `#define NPGAMEMON_ERROR_EVENT 171`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L59) `#define NPGAMEMON_ERROR_NPGMUP 180`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L60) `#define NPGAMEMON_ERROR_MOVE_INI 191`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L61) `#define NPGAMEMON_ERROR_MOVE_NEWUP 192`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L63) `#define NPGAMEMON_ERROR_ILLEGAL_PRG 200`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L65) `#define NPGAMEMON_ERROR_GAMEMON 210`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L66) `#define NPGAMEMON_ERROR_SPEEDCHECK 220`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L67) `#define NPGAMEMON_ERROR_GAMEGUARD 230`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L71) `#define NPGMUP_ERROR_DOWNCFG 340`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L72) `#define NPGMUP_ERROR_ABORT 350`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L73) `#define NPGMUP_ERROR_AUTH 360`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L74) `#define NPGMUP_ERROR_AUTH_INI 361`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L75) `#define NPGMUP_ERROR_DECRYPT 370`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L76) `#define NPGMUP_ERROR_CONNECT 380`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L77) `#define NPGMUP_ERROR_INI 390`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L79) `#define NPGAMEMON_SUCCESS 0x755`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L91) `#ifdef __cplusplus`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L93) `#endif`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L122) `#ifdef __cplusplus`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L124) `#endif`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L127) `#ifdef _UNICODE`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L128) `#define PreInitNPGameMon PreInitNPGameMonW`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L129) `#define SendUserIDToGameMon SendUserIDToGameMonW`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L130) `#else`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L131) `#define PreInitNPGameMon PreInitNPGameMonA`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L132) `#define SendUserIDToGameMon SendUserIDToGameMonA`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L133) `#endif`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L136) `#ifndef NPGAMELIB_C`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L144) `#ifdef NO_GAMEGUARD`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L146) `#endif`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L151) `#ifdef NO_GAMEGUARD`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L153) `#endif`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L160) `#ifdef NO_GAMEGUARD`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L162) `#endif`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L168) `#ifdef NO_GAMEGUARD`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L170) `#endif`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L176) `#ifdef NO_GAMEGUARD`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L178) `#endif`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L184) `#ifdef NO_GAMEGUARD`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L186) `#endif`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L192) `#ifdef NO_GAMEGUARD`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L194) `#endif`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L200) `#ifdef NO_GAMEGUARD`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L202) `#endif`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L208) `#ifdef NO_GAMEGUARD`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L210) `#endif`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L216) `#ifdef NO_GAMEGUARD`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L218) `#endif`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L248) `#endif`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L251) `#endif`

## Function list
- [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L142-L148) `explicit CNPGameLib(LPCTSTR lpszGameName)` → [`CNPGameLib`](../../../symbols/47.md#sym-478753952c8ec33ec15c17e529424a90c85960b4)
- [L149–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L149-L155) `~CNPGameLib()` → [`~CNPGameLib`](../../../symbols/57.md#sym-577fc11cb285db43357c0d3008deae15b1df47d3)
- [L158–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L158-L164) `DWORD Init()` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L166–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L166-L172) `void SetHwnd(HWND hWnd)` → [`SetHwnd`](../../../symbols/bb.md#sym-bb5fc69ff5851d36d675b4ae31ac893b6a4b607d)
- [L174–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L174-L180) `DWORD Check()` → [`Check`](../../../symbols/4b.md#sym-4b5e84be0e45d1f4cc38276a4ec0e7fdea116bcf)
- [L182–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L182-L188) `DWORD Send(LPCTSTR lpszUserId)` → [`Send`](../../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66)
- [L190–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L190-L196) `LPCSTR GetInfo()` → [`GetInfo`](../../../symbols/aa.md#sym-aa8397c4ef5838f3a5284059d08aa9d83750f6fd)
- [L198–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L198-L204) `DWORD Auth(DWORD dwAuth)` → [`Auth`](../../../symbols/35.md#sym-35d0f5fbca4b84a0ac3992970ff0119954a9281f)
- [L206–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L206-L212) `DWORD Auth2(PGG_AUTH_DATA pAuth)` → [`Auth2`](../../../symbols/17.md#sym-17e71533cc8e1309f5ddd178051ecfee83fb8215)
- [L214–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L214-L220) `void RunFAQ(DWORD dwErrcode)` → [`RunFAQ`](../../../symbols/31.md#sym-317f823bba7d63e332f4eed0d3f91c75b46e655d)

### CNPGameLib — [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L142-L148)

`explicit CNPGameLib(LPCTSTR lpszGameName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L145) **return_statement** `return;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L147) **call_expression** `PreInitNPGameMon(lpszGameName)`

### ~CNPGameLib — [L149–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L149-L155)

`~CNPGameLib()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L152) **return_statement** `return;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L154) **call_expression** `CloseNPGameMon()`

### Init — [L158–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L158-L164)

`DWORD Init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L161) **return_statement** `return NPGAMEMON_SUCCESS;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L163) **call_expression** `InitNPGameMon()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L163) **return_statement** `return (InitNPGameMon());`

### SetHwnd — [L166–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L166-L172)

`void SetHwnd(HWND hWnd)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L169) **return_statement** `return;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L171) **call_expression** `SetHwndToGameMon(hWnd)`

### Check — [L174–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L174-L180)

`DWORD Check()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L177) **return_statement** `return NPGAMEMON_SUCCESS;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L179) **call_expression** `CheckNPGameMon()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L179) **return_statement** `return (CheckNPGameMon());`

### Send — [L182–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L182-L188)

`DWORD Send(LPCTSTR lpszUserId)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L185) **return_statement** `return NPGAMEMON_SUCCESS;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L187) **call_expression** `SendUserIDToGameMon(lpszUserId)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L187) **return_statement** `return (SendUserIDToGameMon(lpszUserId));`

### GetInfo — [L190–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L190-L196)

`LPCSTR GetInfo()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L193) **return_statement** `return NULL;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L195) **call_expression** `GetInfoFromGameMon()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L195) **return_statement** `return (GetInfoFromGameMon());`

### Auth — [L198–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L198-L204)

`DWORD Auth(DWORD dwAuth)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L201) **return_statement** `return NPGAMEMON_SUCCESS;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L203) **call_expression** `SendCSAuthToGameMon(dwAuth)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L203) **return_statement** `return (SendCSAuthToGameMon(dwAuth));`

### Auth2 — [L206–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L206-L212)

`DWORD Auth2(PGG_AUTH_DATA pAuth)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L209) **return_statement** `return NPGAMEMON_SUCCESS;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L211) **call_expression** `SendCSAuth2ToGameMon(pAuth)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L211) **return_statement** `return (SendCSAuth2ToGameMon(pAuth));`

### RunFAQ — [L214–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L214-L220)

`void RunFAQ(DWORD dwErrcode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L217) **return_statement** `return;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L219) **call_expression** `RunFAQWebPage(dwErrcode)`

## Call-name cross-reference candidates
- [`CheckNPGameMon`](../../../symbols/4a.md#sym-4a035bc58976035d2220afa53ad7c65846afc5cc): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L179)
- [`CloseNPGameMon`](../../../symbols/1e.md#sym-1ee499bc9241e247e674f3e19d6f543b3250de8d): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L154)
- [`GetInfoFromGameMon`](../../../symbols/f7.md#sym-f71e9ddbac8a368b72b505ab45662051680306e6): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L195)
- [`InitNPGameMon`](../../../symbols/cc.md#sym-cca911fc664f7995c00d0d3dcc9d1789597e6a51): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L163)
- [`PreInitNPGameMon`](../../../symbols/ec.md#sym-ec85cbdbb464f579af42bca0c17c8e100ebaa66b): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L147)
- [`RunFAQWebPage`](../../../symbols/c9.md#sym-c99cb36a7b5d82043f295538b59fb0c6154159cc): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L219)
- [`SendCSAuth2ToGameMon`](../../../symbols/20.md#sym-206617b22d0b0ff9821d3e43ed0452544cf0d059): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L211)
- [`SendCSAuthToGameMon`](../../../symbols/6c.md#sym-6c156cc2b43eddd05638e4e052c1d0518bb49a20): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L203)
- [`SendUserIDToGameMon`](../../../symbols/0d.md#sym-0d06eba358958cf53224395b4fa2a8bee937c334): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L187)
- [`SetHwndToGameMon`](../../../symbols/8a.md#sym-8a84f518824f63024dd6713629c9c99ee04e161e): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L171)

## Lexical fallback (review macro or parser coverage)
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L119) `typedef BOOL (CALLBACK *NPGMCALLBACK)(DWORD dwMsg, DWORD dwArg);`

## Parser issue locations
- [L8–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L8-L252) ERROR
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L95) ERROR
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L96) ERROR
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L97) ERROR
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L98) ERROR
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L99) ERROR
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L100) ERROR
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L101) ERROR
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L102) ERROR
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L103) ERROR
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L104) ERROR
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L105) ERROR
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L106) ERROR
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L107) ERROR
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L108) ERROR
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L109) ERROR
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L111) ERROR
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L112) ERROR
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L113) ERROR
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L114) ERROR
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L115) ERROR
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L116) ERROR
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L119) ERROR
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L120) ERROR
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/NPGameLib.h#L123) ERROR
