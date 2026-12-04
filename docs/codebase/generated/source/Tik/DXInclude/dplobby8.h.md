# RanSource/Tik/DXInclude/dplobby8.h

Source: [RanSource/Tik/DXInclude/dplobby8.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h)

- Encoding: `utf-8-sig`; lines: 407
- Parsed function definitions: 2; syntax errors: 40
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L12) `ole2.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L11-L12) **preproc_def** `#define __DPLOBBY_H__`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L53) **struct_specifier** `IDirectPlay8LobbiedApplication`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L54) **struct_specifier** `IDirectPlay8LobbyClient`
- [L62–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L62-L63) **preproc_def** `#define DPL_MSGID_LOBBY 0x8000`
- [L63–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L63-L64) **preproc_def** `#define DPL_MSGID_RECEIVE (0x0001 \| DPL_MSGID_LOBBY)`
- [L64–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L64-L65) **preproc_def** `#define DPL_MSGID_CONNECT (0x0002 \| DPL_MSGID_LOBBY)`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L65-L66) **preproc_def** `#define DPL_MSGID_DISCONNECT (0x0003 \| DPL_MSGID_LOBBY)`
- [L66–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L66-L67) **preproc_def** `#define DPL_MSGID_SESSION_STATUS (0x0004 \| DPL_MSGID_LOBBY)`
- [L67–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L67-L68) **preproc_def** `#define DPL_MSGID_CONNECTION_SETTINGS (0x0005 \| DPL_MSGID_LOBBY)`
- [L78–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L78-L79) **preproc_def** `#define DPLHANDLE_ALLCONNECTIONS 0xFFFFFFFF`
- [L83–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L83-L84) **preproc_def** `#define DPLSESSION_CONNECTED 0x0001`
- [L87–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L87-L88) **preproc_def** `#define DPLSESSION_COULDNOTCONNECT 0x0002`
- [L92–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L92-L93) **preproc_def** `#define DPLSESSION_DISCONNECTED 0x0003`
- [L97–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L97-L98) **preproc_def** `#define DPLSESSION_TERMINATED 0x0004`
- [L102–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L102-L103) **preproc_def** `#define DPLSESSION_HOSTMIGRATED 0x0005`
- [L107–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L107-L108) **preproc_def** `#define DPLSESSION_HOSTMIGRATEDHERE 0x0006`
- [L119–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L119-L120) **preproc_def** `#define DPLAVAILABLE_ALLOWMULTIPLECONNECT 0x0001`
- [L124–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L124-L125) **preproc_def** `#define DPLCONNECT_LAUNCHNEW 0x0001`
- [L129–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L129-L130) **preproc_def** `#define DPLCONNECT_LAUNCHNOTFOUND 0x0002`
- [L134–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L134-L135) **preproc_def** `#define DPLCONNECTSETTINGS_HOST 0x0001`
- [L139–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L139-L140) **preproc_def** `#define DPLINITIALIZE_DISABLEPARAMVAL 0x0001`
- [L150–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L150-L156) **struct_specifier** `_DPL_APPLICATION_INFO`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L151) **field_declaration** `GUID guidApplication;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L152) **field_declaration** `PWSTR pwszApplicationName;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L153) **field_declaration** `DWORD dwNumRunning;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L154) **field_declaration** `DWORD dwNumWaiting;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L155) **field_declaration** `DWORD dwFlags;`
- [L161–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L161-L169) **struct_specifier** `_DPL_CONNECTION_SETTINGS`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L162) **field_declaration** `DWORD dwSize;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L163) **field_declaration** `DWORD dwFlags;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L164) **field_declaration** `DPN_APPLICATION_DESC dpnAppDesc;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L165) **field_declaration** `IDirectPlay8Address *pdp8HostAddress;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L166) **field_declaration** `IDirectPlay8Address **ppdp8DeviceAddresses;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L167) **field_declaration** `DWORD cNumDeviceAddresses;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L168) **field_declaration** `PWSTR pwszPlayerName;`
- [L175–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L175-L184) **struct_specifier** `_DPL_CONNECT_INFO`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L176) **field_declaration** `DWORD dwSize;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L177) **field_declaration** `DWORD dwFlags;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L178) **field_declaration** `GUID guidApplication;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L179) **field_declaration** `PDPL_CONNECTION_SETTINGS pdplConnectionSettings;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L181) **field_declaration** `PVOID pvLobbyConnectData;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L182) **field_declaration** `DWORD dwLobbyConnectDataSize;`
- [L190–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L190-L202) **struct_specifier** `_DPL_PROGRAM_DESC`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L191) **field_declaration** `DWORD dwSize;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L192) **field_declaration** `DWORD dwFlags;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L193) **field_declaration** `GUID guidApplication;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L194) **field_declaration** `PWSTR pwszApplicationName;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L195) **field_declaration** `PWSTR pwszCommandLine;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L196) **field_declaration** `PWSTR pwszCurrentDirectory;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L197) **field_declaration** `PWSTR pwszDescription;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L198) **field_declaration** `PWSTR pwszExecutableFilename;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L199) **field_declaration** `PWSTR pwszExecutablePath;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L200) **field_declaration** `PWSTR pwszLauncherFilename;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L201) **field_declaration** `PWSTR pwszLauncherPath;`
- [L214–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L214-L222) **struct_specifier** `_DPL_MESSAGE_CONNECT`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L216) **field_declaration** `DWORD dwSize;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L217) **field_declaration** `DPNHANDLE hConnectId;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L218) **field_declaration** `PDPL_CONNECTION_SETTINGS pdplConnectionSettings;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L219) **field_declaration** `PVOID pvLobbyConnectData;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L220) **field_declaration** `DWORD dwLobbyConnectDataSize;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L221) **field_declaration** `PVOID pvConnectionContext;`
- [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L228-L234) **struct_specifier** `_DPL_MESSAGE_CONNECTION_SETTINGS`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L230) **field_declaration** `DWORD dwSize;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L231) **field_declaration** `DPNHANDLE hSender;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L232) **field_declaration** `PDPL_CONNECTION_SETTINGS pdplConnectionSettings;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L233) **field_declaration** `PVOID pvConnectionContext;`
- [L240–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L240-L246) **struct_specifier** `_DPL_MESSAGE_DISCONNECT`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L242) **field_declaration** `DWORD dwSize;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L243) **field_declaration** `DPNHANDLE hDisconnectId;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L244) **field_declaration** `HRESULT hrReason;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L245) **field_declaration** `PVOID pvConnectionContext;`
- [L252–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L252-L259) **struct_specifier** `_DPL_MESSAGE_RECEIVE`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L254) **field_declaration** `DWORD dwSize;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L255) **field_declaration** `DPNHANDLE hSender;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L256) **field_declaration** `BYTE *pBuffer;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L257) **field_declaration** `DWORD dwBufferSize;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L258) **field_declaration** `PVOID pvConnectionContext;`
- [L265–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L265-L271) **struct_specifier** `_DPL_MESSAGE_SESSION_STATUS`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L267) **field_declaration** `DWORD dwSize;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L268) **field_declaration** `DPNHANDLE hSender;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L269) **field_declaration** `DWORD dwStatus;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L270) **field_declaration** `PVOID pvConnectionContext;`
- [L297–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L297-L298) **preproc_def** `#define INTERFACE IDirectPlay8LobbyClient`
- [L320–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L320-L321) **preproc_def** `#define INTERFACE IDirectPlay8LobbiedApplication`
- [L348–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L348-L349) **preproc_function_def** `#define IDirectPlay8LobbyClient_QueryInterface(p,a,b) (p)->lpVtbl->QueryInterface(p,a,b)`
- [L349–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L349-L350) **preproc_function_def** `#define IDirectPlay8LobbyClient_AddRef(p) (p)->lpVtbl->AddRef(p)`
- [L350–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L350-L351) **preproc_function_def** `#define IDirectPlay8LobbyClient_Release(p) (p)->lpVtbl->Release(p)`
- [L351–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L351-L352) **preproc_function_def** `#define IDirectPlay8LobbyClient_Initialize(p,a,b,c) (p)->lpVtbl->Initialize(p,a,b,c)`
- [L352–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L352-L353) **preproc_function_def** `#define IDirectPlay8LobbyClient_EnumLocalPrograms(p,a,b,c,d,e) (p)->lpVtbl->EnumLocalPrograms(p,a,b,c,d,e)`
- [L353–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L353-L354) **preproc_function_def** `#define IDirectPlay8LobbyClient_ConnectApplication(p,a,b,c,d,e) (p)->lpVtbl->ConnectApplication(p,a,b,c,d,e)`
- [L354–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L354-L355) **preproc_function_def** `#define IDirectPlay8LobbyClient_Send(p,a,b,c,d) (p)->lpVtbl->Send(p,a,b,c,d)`
- [L355–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L355-L356) **preproc_function_def** `#define IDirectPlay8LobbyClient_ReleaseApplication(p,a,b) (p)->lpVtbl->ReleaseApplication(p,a,b)`
- [L356–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L356-L357) **preproc_function_def** `#define IDirectPlay8LobbyClient_Close(p,a) (p)->lpVtbl->Close(p,a)`
- [L357–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L357-L358) **preproc_function_def** `#define IDirectPlay8LobbyClient_GetConnectionSettings(p,a,b,c,d) (p)->lpVtbl->GetConnectionSettings(p,a,b,c,d)`
- [L358–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L358-L359) **preproc_function_def** `#define IDirectPlay8LobbyClient_SetConnectionSettings(p,a,b,c) (p)->lpVtbl->SetConnectionSettings(p,a,b,c)`
- [L360–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L360-L361) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_QueryInterface(p,a,b) (p)->lpVtbl->QueryInterface(p,a,b)`
- [L361–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L361-L362) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_AddRef(p) (p)->lpVtbl->AddRef(p)`
- [L362–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L362-L363) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Release(p) (p)->lpVtbl->Release(p)`
- [L363–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L363-L364) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Initialize(p,a,b,c,d) (p)->lpVtbl->Initialize(p,a,b,c,d)`
- [L364–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L364-L365) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_RegisterProgram(p,a,b) (p)->lpVtbl->RegisterProgram(p,a,b)`
- [L365–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L365-L366) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_UnRegisterProgram(p,a,b) (p)->lpVtbl->UnRegisterProgram(p,a,b)`
- [L366–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L366-L367) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Send(p,a,b,c,d) (p)->lpVtbl->Send(p,a,b,c,d)`
- [L367–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L367-L368) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_SetAppAvailable(p,a,b) (p)->lpVtbl->SetAppAvailable(p,a,b)`
- [L368–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L368-L369) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_UpdateStatus(p,a,b,c) (p)->lpVtbl->UpdateStatus(p,a,b,c)`
- [L369–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L369-L370) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Close(p,a) (p)->lpVtbl->Close(p,a)`
- [L370–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L370-L371) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_GetConnectionSettings(p,a,b,c,d) (p)->lpVtbl->GetConnectionSettings(p,a,b,c,d)`
- [L371–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L371-L372) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_SetConnectionSettings(p,a,b,c) (p)->lpVtbl->SetConnectionSettings(p,a,b,c)`
- [L375–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L375-L376) **preproc_function_def** `#define IDirectPlay8LobbyClient_QueryInterface(p,a,b) (p)->QueryInterface(a,b)`
- [L376–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L376-L377) **preproc_function_def** `#define IDirectPlay8LobbyClient_AddRef(p) (p)->AddRef()`
- [L377–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L377-L378) **preproc_function_def** `#define IDirectPlay8LobbyClient_Release(p) (p)->Release()`
- [L378–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L378-L379) **preproc_function_def** `#define IDirectPlay8LobbyClient_Initialize(p,a,b,c) (p)->Initialize(a,b,c)`
- [L379–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L379-L380) **preproc_function_def** `#define IDirectPlay8LobbyClient_EnumLocalPrograms(p,a,b,c,d,e) (p)->EnumLocalPrograms(a,b,c,d,e)`
- [L380–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L380-L381) **preproc_function_def** `#define IDirectPlay8LobbyClient_ConnectApplication(p,a,b,c,d,e) (p)->ConnectApplication(a,b,c,d,e)`
- [L381–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L381-L382) **preproc_function_def** `#define IDirectPlay8LobbyClient_Send(p,a,b,c,d) (p)->Send(a,b,c,d)`
- [L382–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L382-L383) **preproc_function_def** `#define IDirectPlay8LobbyClient_ReleaseApplication(p,a,b) (p)->ReleaseApplication(a,b)`
- [L383–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L383-L384) **preproc_function_def** `#define IDirectPlay8LobbyClient_Close(p,a) (p)->Close(a)`
- [L384–385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L384-L385) **preproc_function_def** `#define IDirectPlay8LobbyClient_GetConnectionSettings(p,a,b,c,d) (p)->GetConnectionSettings(a,b,c,d)`
- [L385–386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L385-L386) **preproc_function_def** `#define IDirectPlay8LobbyClient_SetConnectionSettings(p,a,b,c) (p)->SetConnectionSettings(a,b,c)`
- [L387–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L387-L388) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_QueryInterface(p,a,b) (p)->QueryInterface(a,b)`
- [L388–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L388-L389) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_AddRef(p) (p)->AddRef()`
- [L389–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L389-L390) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Release(p) (p)->Release()`
- [L390–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L390-L391) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Initialize(p,a,b,c,d) (p)->Initialize(a,b,c,d)`
- [L391–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L391-L392) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_RegisterProgram(p,a,b) (p)->RegisterProgram(a,b)`
- [L392–393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L392-L393) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_UnRegisterProgram(p,a,b) (p)->UnRegisterProgram(a,b)`
- [L393–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L393-L394) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Send(p,a,b,c,d) (p)->Send(a,b,c,d)`
- [L394–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L394-L395) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_SetAppAvailable(p,a,b) (p)->SetAppAvailable(a,b)`
- [L395–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L395-L396) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_UpdateStatus(p,a,b,c) (p)->UpdateStatus(a,b,c)`
- [L396–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L396-L397) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_Close(p,a) (p)->Close(a)`
- [L397–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L397-L398) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_GetConnectionSettings(p,a,b,c,d) (p)->GetConnectionSettings(a,b,c,d)`
- [L398–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L398-L399) **preproc_function_def** `#define IDirectPlay8LobbiedApplication_SetConnectionSettings(p,a,b,c) (p)->SetConnectionSettings(a,b,c)`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L10) `#ifndef __DPLOBBY_H__`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L11) `#define __DPLOBBY_H__`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L15) `#ifdef __cplusplus`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L17) `#endif`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L62) `#define DPL_MSGID_LOBBY 0x8000`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L63) `#define DPL_MSGID_RECEIVE (0x0001 \| DPL_MSGID_LOBBY)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L64) `#define DPL_MSGID_CONNECT (0x0002 \| DPL_MSGID_LOBBY)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L65) `#define DPL_MSGID_DISCONNECT (0x0003 \| DPL_MSGID_LOBBY)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L66) `#define DPL_MSGID_SESSION_STATUS (0x0004 \| DPL_MSGID_LOBBY)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L67) `#define DPL_MSGID_CONNECTION_SETTINGS (0x0005 \| DPL_MSGID_LOBBY)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L78) `#define DPLHANDLE_ALLCONNECTIONS 0xFFFFFFFF`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L83) `#define DPLSESSION_CONNECTED 0x0001`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L87) `#define DPLSESSION_COULDNOTCONNECT 0x0002`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L92) `#define DPLSESSION_DISCONNECTED 0x0003`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L97) `#define DPLSESSION_TERMINATED 0x0004`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L102) `#define DPLSESSION_HOSTMIGRATED 0x0005`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L107) `#define DPLSESSION_HOSTMIGRATEDHERE 0x0006`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L119) `#define DPLAVAILABLE_ALLOWMULTIPLECONNECT 0x0001`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L124) `#define DPLCONNECT_LAUNCHNEW 0x0001`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L129) `#define DPLCONNECT_LAUNCHNOTFOUND 0x0002`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L134) `#define DPLCONNECTSETTINGS_HOST 0x0001`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L139) `#define DPLINITIALIZE_DISABLEPARAMVAL 0x0001`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L296) `#undef INTERFACE`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L297) `#define INTERFACE IDirectPlay8LobbyClient`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L319) `#undef INTERFACE`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L320) `#define INTERFACE IDirectPlay8LobbiedApplication`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L346) `#if !defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L348) `#define IDirectPlay8LobbyClient_QueryInterface(p,a,b) (p)->lpVtbl->QueryInterface(p,a,b)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L349) `#define IDirectPlay8LobbyClient_AddRef(p) (p)->lpVtbl->AddRef(p)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L350) `#define IDirectPlay8LobbyClient_Release(p) (p)->lpVtbl->Release(p)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L351) `#define IDirectPlay8LobbyClient_Initialize(p,a,b,c) (p)->lpVtbl->Initialize(p,a,b,c)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L352) `#define IDirectPlay8LobbyClient_EnumLocalPrograms(p,a,b,c,d,e) (p)->lpVtbl->EnumLocalPrograms(p,a,b,c,d,e)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L353) `#define IDirectPlay8LobbyClient_ConnectApplication(p,a,b,c,d,e) (p)->lpVtbl->ConnectApplication(p,a,b,c,d,e)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L354) `#define IDirectPlay8LobbyClient_Send(p,a,b,c,d) (p)->lpVtbl->Send(p,a,b,c,d)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L355) `#define IDirectPlay8LobbyClient_ReleaseApplication(p,a,b) (p)->lpVtbl->ReleaseApplication(p,a,b)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L356) `#define IDirectPlay8LobbyClient_Close(p,a) (p)->lpVtbl->Close(p,a)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L357) `#define IDirectPlay8LobbyClient_GetConnectionSettings(p,a,b,c,d) (p)->lpVtbl->GetConnectionSettings(p,a,b,c,d)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L358) `#define IDirectPlay8LobbyClient_SetConnectionSettings(p,a,b,c) (p)->lpVtbl->SetConnectionSettings(p,a,b,c)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L360) `#define IDirectPlay8LobbiedApplication_QueryInterface(p,a,b) (p)->lpVtbl->QueryInterface(p,a,b)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L361) `#define IDirectPlay8LobbiedApplication_AddRef(p) (p)->lpVtbl->AddRef(p)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L362) `#define IDirectPlay8LobbiedApplication_Release(p) (p)->lpVtbl->Release(p)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L363) `#define IDirectPlay8LobbiedApplication_Initialize(p,a,b,c,d) (p)->lpVtbl->Initialize(p,a,b,c,d)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L364) `#define IDirectPlay8LobbiedApplication_RegisterProgram(p,a,b) (p)->lpVtbl->RegisterProgram(p,a,b)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L365) `#define IDirectPlay8LobbiedApplication_UnRegisterProgram(p,a,b) (p)->lpVtbl->UnRegisterProgram(p,a,b)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L366) `#define IDirectPlay8LobbiedApplication_Send(p,a,b,c,d) (p)->lpVtbl->Send(p,a,b,c,d)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L367) `#define IDirectPlay8LobbiedApplication_SetAppAvailable(p,a,b) (p)->lpVtbl->SetAppAvailable(p,a,b)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L368) `#define IDirectPlay8LobbiedApplication_UpdateStatus(p,a,b,c) (p)->lpVtbl->UpdateStatus(p,a,b,c)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L369) `#define IDirectPlay8LobbiedApplication_Close(p,a) (p)->lpVtbl->Close(p,a)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L370) `#define IDirectPlay8LobbiedApplication_GetConnectionSettings(p,a,b,c,d) (p)->lpVtbl->GetConnectionSettings(p,a,b,c,d)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L371) `#define IDirectPlay8LobbiedApplication_SetConnectionSettings(p,a,b,c) (p)->lpVtbl->SetConnectionSettings(p,a,b,c)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L373) `#else`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L375) `#define IDirectPlay8LobbyClient_QueryInterface(p,a,b) (p)->QueryInterface(a,b)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L376) `#define IDirectPlay8LobbyClient_AddRef(p) (p)->AddRef()`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L377) `#define IDirectPlay8LobbyClient_Release(p) (p)->Release()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L378) `#define IDirectPlay8LobbyClient_Initialize(p,a,b,c) (p)->Initialize(a,b,c)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L379) `#define IDirectPlay8LobbyClient_EnumLocalPrograms(p,a,b,c,d,e) (p)->EnumLocalPrograms(a,b,c,d,e)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L380) `#define IDirectPlay8LobbyClient_ConnectApplication(p,a,b,c,d,e) (p)->ConnectApplication(a,b,c,d,e)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L381) `#define IDirectPlay8LobbyClient_Send(p,a,b,c,d) (p)->Send(a,b,c,d)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L382) `#define IDirectPlay8LobbyClient_ReleaseApplication(p,a,b) (p)->ReleaseApplication(a,b)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L383) `#define IDirectPlay8LobbyClient_Close(p,a) (p)->Close(a)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L384) `#define IDirectPlay8LobbyClient_GetConnectionSettings(p,a,b,c,d) (p)->GetConnectionSettings(a,b,c,d)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L385) `#define IDirectPlay8LobbyClient_SetConnectionSettings(p,a,b,c) (p)->SetConnectionSettings(a,b,c)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L387) `#define IDirectPlay8LobbiedApplication_QueryInterface(p,a,b) (p)->QueryInterface(a,b)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L388) `#define IDirectPlay8LobbiedApplication_AddRef(p) (p)->AddRef()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L389) `#define IDirectPlay8LobbiedApplication_Release(p) (p)->Release()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L390) `#define IDirectPlay8LobbiedApplication_Initialize(p,a,b,c,d) (p)->Initialize(a,b,c,d)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L391) `#define IDirectPlay8LobbiedApplication_RegisterProgram(p,a,b) (p)->RegisterProgram(a,b)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L392) `#define IDirectPlay8LobbiedApplication_UnRegisterProgram(p,a,b) (p)->UnRegisterProgram(a,b)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L393) `#define IDirectPlay8LobbiedApplication_Send(p,a,b,c,d) (p)->Send(a,b,c,d)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L394) `#define IDirectPlay8LobbiedApplication_SetAppAvailable(p,a,b) (p)->SetAppAvailable(a,b)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L395) `#define IDirectPlay8LobbiedApplication_UpdateStatus(p,a,b,c) (p)->UpdateStatus(a,b,c)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L396) `#define IDirectPlay8LobbiedApplication_Close(p,a) (p)->Close(a)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L397) `#define IDirectPlay8LobbiedApplication_GetConnectionSettings(p,a,b,c,d) (p)->GetConnectionSettings(a,b,c,d)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L398) `#define IDirectPlay8LobbiedApplication_SetConnectionSettings(p,a,b,c) (p)->SetConnectionSettings(a,b,c)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L400) `#endif`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L402) `#ifdef __cplusplus`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L404) `#endif`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L406) `#endif`

## Function list
- [L298–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L298-L313) `DECLARE_INTERFACE_(IDirectPlay8LobbyClient,IUnknown)` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L321–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L321-L337) `DECLARE_INTERFACE_(IDirectPlay8LobbiedApplication,IUnknown)` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)

### DECLARE_INTERFACE_ — [L298–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L298-L313)

`DECLARE_INTERFACE_(IDirectPlay8LobbyClient,IUnknown)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DECLARE_INTERFACE_ — [L321–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L321-L337)

`DECLARE_INTERFACE_(IDirectPlay8LobbiedApplication,IUnknown)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L26-L27) **call_expression** `DEFINE_GUID(CLSID_DirectPlay8LobbiedApplication, 0x667955ad, 0x6b3b, 0x43ca, 0xb9, 0x49, 0xbc, 0x69, 0xb5, 0xba, 0xff, 0x7f)`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L30-L31) **call_expression** `DEFINE_GUID(CLSID_DirectPlay8LobbyClient, 0x3b2b6775, 0x70b6, 0x45af, 0x8d, 0xea, 0xa2, 0x9, 0xc6, 0x95, 0x59, 0xf3)`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L40-L41) **call_expression** `DEFINE_GUID(IID_IDirectPlay8LobbiedApplication, 0x819074a3, 0x16c, 0x11d3, 0xae, 0x14, 0x0, 0x60, 0x97, 0xb0, 0x14, 0x11)`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L44-L45) **call_expression** `DEFINE_GUID(IID_IDirectPlay8LobbyClient, 0x819074a2, 0x16c, 0x11d3, 0xae, 0x14, 0x0, 0x60, 0x97, 0xb0, 0x14, 0x11)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L346) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L346) **unary_expression** `!defined(__cplusplus)`

## Call-name cross-reference candidates
- [`DEFINE_GUID`](../../../symbols/8c.md#sym-8cf309a10b07b2c5dea50178f38010ad4ef17606): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L26), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L30), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L40), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L44)

## Lexical fallback (review macro or parser coverage)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L53) `typedef struct IDirectPlay8LobbiedApplication *PDIRECTPLAY8LOBBIEDAPPLICATION;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L54) `typedef struct IDirectPlay8LobbyClient *PDIRECTPLAY8LOBBYCLIENT;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L156) `} DPL_APPLICATION_INFO, *PDPL_APPLICATION_INFO;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L165) `IDirectPlay8Address *pdp8HostAddress;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L166) `IDirectPlay8Address **ppdp8DeviceAddresses;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L169) `} DPL_CONNECTION_SETTINGS, *PDPL_CONNECTION_SETTINGS;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L184) `} DPL_CONNECT_INFO, *PDPL_CONNECT_INFO;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L202) `} DPL_PROGRAM_DESC, *PDPL_PROGRAM_DESC;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L222) `} DPL_MESSAGE_CONNECT, *PDPL_MESSAGE_CONNECT;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L234) `} DPL_MESSAGE_CONNECTION_SETTINGS, *PDPL_MESSAGE_CONNECTION_SETTINGS;`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L246) `} DPL_MESSAGE_DISCONNECT, *PDPL_MESSAGE_DISCONNECT;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L256) `BYTE *pBuffer;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L259) `} DPL_MESSAGE_RECEIVE, *PDPL_MESSAGE_RECEIVE;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L271) `} DPL_MESSAGE_SESSION_STATUS, *PDPL_MESSAGE_SESSION_STATUS;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L301) `STDMETHOD(QueryInterface) (THIS_ REFIID riid, LPVOID *ppvObj) PURE;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L306) `STDMETHOD(EnumLocalPrograms) (THIS_ GUID *const pGuidApplication,BYTE *const pEnumData,DWORD *const pdwEnumData,DWORD *const pdwItems, const DWORD dwFlags) PURE;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L307) `STDMETHOD(ConnectApplication) (THIS_ DPL_CONNECT_INFO *const pdplConnectionInfo,const PVOID pvConnectionContext,DPNHANDLE *const hApplication,const DWORD dwTimeOut,const DWORD dwFlags) PURE;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L308) `STDMETHOD(Send) (THIS_ const DPNHANDLE hConnection,BYTE *const pBuffer,const DWORD pBufferSize,const DWORD dwFlags) PURE;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L311) `STDMETHOD(GetConnectionSettings) (THIS_ const DPNHANDLE hConnection, DPL_CONNECTION_SETTINGS * const pdplSessionInfo, DWORD *pdwInfoSize, const DWORD dwFlags ) PURE;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L312) `STDMETHOD(SetConnectionSettings) (THIS_ const DPNHANDLE hConnection, const DPL_CONNECTION_SETTINGS * const pdplSessionInfo, const DWORD dwFlags ) PURE;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L324) `STDMETHOD(QueryInterface) (THIS_ REFIID riid,LPVOID *ppvObj) PURE;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L328) `STDMETHOD(Initialize) (THIS_ const PVOID pvUserContext,const PFNDPNMESSAGEHANDLER pfn,DPNHANDLE * const pdpnhConnection, const DWORD dwFlags) PURE;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L330) `STDMETHOD(UnRegisterProgram) (THIS_ GUID *pguidApplication,const DWORD dwFlags) PURE;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L331) `STDMETHOD(Send) (THIS_ const DPNHANDLE hConnection,BYTE *const pBuffer,const DWORD pBufferSize,const DWORD dwFlags) PURE;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L335) `STDMETHOD(GetConnectionSettings) (THIS_ const DPNHANDLE hConnection, DPL_CONNECTION_SETTINGS * const pdplSessionInfo, DWORD *pdwInfoSize, const DWORD dwFlags ) PURE;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L336) `STDMETHOD(SetConnectionSettings) (THIS_ const DPNHANDLE hConnection, const DPL_CONNECTION_SETTINGS * const pdplSessionInfo, const DWORD dwFlags ) PURE;`

## Parser issue locations
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L301) ERROR
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L301) ERROR
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L302) ERROR
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L303) ERROR
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L305) ERROR
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L305) ERROR
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L306) ERROR
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L306) ERROR
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L307) ERROR
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L308) ERROR
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L308) ERROR
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L309) ERROR
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L309) ERROR
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L310) ERROR
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L310) ERROR
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L311) ERROR
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L311) ERROR
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L312) ERROR
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L312) ERROR
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L324) ERROR
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L324) ERROR
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L325) ERROR
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L326) ERROR
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L328) ERROR
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L328) ERROR
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L329) ERROR
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L330) ERROR
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L330) ERROR
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L331) ERROR
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L331) ERROR
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L332) ERROR
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L332) ERROR
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L333) ERROR
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L333) ERROR
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L334) ERROR
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L334) ERROR
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L335) ERROR
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L335) ERROR
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L336) ERROR
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dplobby8.h#L336) ERROR
