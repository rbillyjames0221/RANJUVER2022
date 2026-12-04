# RanSource/Lib_Network/s_NetClientMsgLogin.cpp

Source: [RanSource/Lib_Network/s_NetClientMsgLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp)

- Encoding: `cp949`; lines: 313
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L9) `s_NetClient.h` — relative-exact: [RanSource/Lib_Network/s_NetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClient.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L10) `s_CClientConsoleMsg.h` — relative-exact: [RanSource/Lib_Network/s_CClientConsoleMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientConsoleMsg.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L11) `stdlib.h` — external/unresolved
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L12) `GLContrlMsg.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLContrlMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlMsg.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L13) `china_md5.h` — relative-exact: [RanSource/Lib_Network/china_md5.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L14) `string.h` — external/unresolved
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L15) `wchar.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L18-L19) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L17) `#ifdef _DEBUG`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L18) `#define new DEBUG_NEW`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L19) `#endif`

## Function list
- [L25–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L25-L51) `int CNetClient::SndLogin( const char* szUserID, const char* szUserPassword, const char* szRandomPassword, int nChannel)` → [`SndLogin`](../../symbols/9f.md#sym-9f3164ef3ed8e497883d893c52b95164923a9710)
- [L53–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L53-L76) `int CNetClient::JapanSndLogin( const char* szUserID, const char* szUserPassword, int nChannel )` → [`JapanSndLogin`](../../symbols/86.md#sym-860574c4d469e77b7367439ef30c31f301c85de1)
- [L82–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L82-L122) `int CNetClient::ChinaSndLogin( const TCHAR* szUserID, const TCHAR* szUserPassword, const TCHAR* szRandomPassword, int nChannel )` → [`ChinaSndLogin`](../../symbols/f2.md#sym-f2cce125496bc974d94d27632f22553f093be2f1)
- [L128–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L128-L141) `int CNetClient::DaumSndLogin(const TCHAR* szUUID, int nChannel)` → [`DaumSndLogin`](../../symbols/41.md#sym-41f38be3c0ec16caf92a68538a1f15a055a2f3af)
- [L143–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L143-L155) `int CNetClient::DaumSndPassCheck( const TCHAR* szDaumGID, const TCHAR* szUserPassword, int nCheckFlag )` → [`DaumSndPassCheck`](../../symbols/ee.md#sym-ee698824db9b91463d7f4f91ae41d7b866718582)
- [L161–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L161-L176) `int CNetClient::GspSndLogin( const TCHAR* szUUID, int nChannel )` → [`GspSndLogin`](../../symbols/5c.md#sym-5c88668fc3b24df7b1031305f227c773b7bb1567)
- [L182–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L182-L194) `int CNetClient::TerraSndLogin(const char* szTID, int nChannel)` → [`TerraSndLogin`](../../symbols/ae.md#sym-ae2cad917454531fc10b9541dd1b9b0db8e4d7bf)
- [L196–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L196-L208) `int CNetClient::TerraSndPassCheck( const TCHAR* szUserid, const TCHAR* szUserPassword, int nCheckFlag )` → [`TerraSndPassCheck`](../../symbols/35.md#sym-3599f0ed970aa847d3ba9346f1bc8f4f5c0e9cb8)
- [L219–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L219-L236) `int CNetClient::ExciteSndLogin(const char* szU, const char* szT, const char* szMD5, int nChannel)` → [`ExciteSndLogin`](../../symbols/04.md#sym-04f35850a69f45b76c8e36ae3016fa4843da73c7)
- [L239–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L239-L251) `int CNetClient::ExciteSndPassCheck( const TCHAR* szUserid, const TCHAR* szUserPassword, int nCheckFlag )` → [`ExciteSndPassCheck`](../../symbols/0e.md#sym-0eaa4ccce51b488d9188c4ec1ce204e79b5968c1)
- [L258–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L258-L287) `int CNetClient::ThaiSndLogin(const char* userid, const char* userpass, int nChannel)` → [`ThaiSndLogin`](../../symbols/40.md#sym-40a07a9c7783ddf82f4f88fbfb6f5f6a6c7ef496)
- [L293–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L293-L313) `int CNetClient::GsSndLogin( const char* szUserID, const char* szUserPassword, int nChannel)` → [`GsSndLogin`](../../symbols/d6.md#sym-d64ce7d7c3e1212b966b0cfe5de37b7100296ecd)

### CNetClient::SndLogin — [L25–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L25-L51)

`int CNetClient::SndLogin( const char* szUserID, const char* szUserPassword, const char* szRandomPassword, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L31) **assignment_expression** `nChannel = 0`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L31) **binary_expression** `nChannel < 0`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L31) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L31) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L31) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L35) **assignment_expression** `nld.nChannel = nChannel`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L37) **binary_expression** `USR_ID_LENGTH+1`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L37) **call_expression** `::StringCchCopy(nld.szUserid, USR_ID_LENGTH+1, szUserID)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L38) **binary_expression** `USR_PASS_LENGTH+1`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L38) **call_expression** `::StringCchCopy(nld.szPassword, USR_PASS_LENGTH+<number>, szUserPassword)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L39) **binary_expression** `USR_RAND_PASS_LENGTH+1`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L39) **call_expression** `::StringCchCopy(nld.szRandomPassword, USR_RAND_PASS_LENGTH+<number>, szRandomPassword)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L40) **binary_expression** `ENCRYPT_KEY+1`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L40) **call_expression** `::StringCchCopy(nld.szEnCrypt, ENCRYPT_KEY+1, m_szEncryptKey)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L44) **binary_expression** `USR_ID_LENGTH+1`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L44) **call_expression** `m_Tea.encrypt (nld.szUserid, USR_ID_LENGTH+1)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L45) **binary_expression** `USR_PASS_LENGTH+1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L45) **call_expression** `m_Tea.encrypt (nld.szPassword, USR_PASS_LENGTH+<number>)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L46) **binary_expression** `USR_RAND_PASS_LENGTH+1`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L46) **call_expression** `m_Tea.encrypt (nld.szRandomPassword, USR_RAND_PASS_LENGTH+<number>)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L47) **binary_expression** `ENCRYPT_KEY+1`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L47) **call_expression** `m_Tea.encrypt (nld.szEnCrypt, ENCRYPT_KEY+1)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L50) **call_expression** `Send((char *) &nld)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L50) **cast_expression** `(char *) &nld`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L50) **return_statement** `return Send((char *) &nld);`

### CNetClient::JapanSndLogin — [L53–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L53-L76)

`int CNetClient::JapanSndLogin( const char* szUserID, const char* szUserPassword, int nChannel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L58) **assignment_expression** `nChannel = 0`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L58) **binary_expression** `nChannel < 0`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L58) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L58) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L58) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L62) **assignment_expression** `nld.nChannel = nChannel`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L64) **binary_expression** `JAPAN_USER_ID+1`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L64) **call_expression** `::StringCchCopy(nld.szUserid, JAPAN_USER_ID+1, szUserID)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L65) **binary_expression** `JAPAN_USER_PASS+1`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L65) **call_expression** `::StringCchCopy(nld.szPassword, JAPAN_USER_PASS+<number>, szUserPassword)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L66) **binary_expression** `ENCRYPT_KEY+1`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L66) **call_expression** `::StringCchCopy(nld.szEnCrypt, ENCRYPT_KEY+1, m_szEncryptKey)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L70) **binary_expression** `JAPAN_USER_ID+1`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L70) **call_expression** `m_Tea.encrypt (nld.szUserid, JAPAN_USER_ID+1)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L71) **binary_expression** `JAPAN_USER_PASS+1`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L71) **call_expression** `m_Tea.encrypt (nld.szPassword, JAPAN_USER_PASS+<number>)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L72) **binary_expression** `ENCRYPT_KEY+1`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L72) **call_expression** `m_Tea.encrypt (nld.szEnCrypt, ENCRYPT_KEY+1)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L75) **call_expression** `Send((char *) &nld)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L75) **cast_expression** `(char *) &nld`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L75) **return_statement** `return Send((char *) &nld);`

### CNetClient::ChinaSndLogin — [L82–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L82-L122)

`int CNetClient::ChinaSndLogin( const TCHAR* szUserID, const TCHAR* szUserPassword, const TCHAR* szRandomPassword, int nChannel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L87) **assignment_expression** `nChannel = 0`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L87) **binary_expression** `nChannel < 0`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L87) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L87) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L87) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L91) **assignment_expression** `nld.nChannel = nChannel`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L95) **init_declarator** `nLength = 0`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L96) **call_expression** `StringCchLength( szUserPassword, USR_PASS_LENGTH, &nLength )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L96) **init_declarator** `sRet = StringCchLength( szUserPassword, USR_PASS_LENGTH, &nLength )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L98) **binary_expression** `sRet == STRSAFE_E_INVALID_PARAMETER`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L98) **if_statement** `if (sRet == STRSAFE_E_INVALID_PARAMETER)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L99) **return_statement** `return NET_ERROR;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L103) **call_expression** `md5.update( reinterpret_cast<const unsigned char*> (szUserPassword), nLength )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L103) **call_expression** `reinterpret_cast<const unsigned char*> (szUserPassword)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L105) **call_expression** `md5.asString()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L105) **init_declarator** `strPass = md5.asString()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L107) **binary_expression** `USR_ID_LENGTH+1`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L107) **call_expression** `StringCchCopy( nld.szUserid, USR_ID_LENGTH+1, szUserID )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L108) **call_expression** `StringCchCopy( nld.szPassword, USR_PASS_LENGTH, strPass.c_str() )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L108) **call_expression** `strPass.c_str()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L109) **binary_expression** `USR_RAND_PASS_LENGTH+1`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L109) **call_expression** `StringCchCopy( nld.szRandomPassword, USR_RAND_PASS_LENGTH+<number>, szRandomPassword)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L112) **binary_expression** `USR_ID_LENGTH+1`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L112) **call_expression** `m_Tea.encrypt( nld.szUserid, USR_ID_LENGTH+1 )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L113) **call_expression** `m_Tea.encrypt( nld.szPassword, USR_PASS_LENGTH )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L114) **binary_expression** `USR_RAND_PASS_LENGTH+1`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L114) **call_expression** `m_Tea.encrypt( nld.szRandomPassword, USR_RAND_PASS_LENGTH+<number> )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L121) **call_expression** `Send((char *) &nld)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L121) **cast_expression** `(char *) &nld`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L121) **return_statement** `return Send((char *) &nld);`

### CNetClient::DaumSndLogin — [L128–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L128-L141)

`int CNetClient::DaumSndLogin(const TCHAR* szUUID, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L130) **binary_expression** `szUUID == NULL`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L130) **if_statement** `if (szUUID == NULL)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L130) **return_statement** `return NET_ERROR;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L132) **assignment_expression** `nChannel = 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L132) **binary_expression** `nChannel < 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L132) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L132) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L132) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L136) **assignment_expression** `dnld.nChannel = nChannel`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L137) **call_expression** `::StringCchCopy( dnld.szUUID, UUID_STR_LENGTH, szUUID )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L140) **call_expression** `Send((char *) &dnld)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L140) **cast_expression** `(char *) &dnld`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L140) **return_statement** `return Send((char *) &dnld);`

### CNetClient::DaumSndPassCheck — [L143–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L143-L155)

`int CNetClient::DaumSndPassCheck( const TCHAR* szDaumGID, const TCHAR* szUserPassword, int nCheckFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L145) **binary_expression** `szDaumGID == NULL`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L145) **binary_expression** `szDaumGID == NULL \|\| szUserPassword == NULL`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L145) **binary_expression** `szUserPassword == NULL`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L145) **if_statement** `if( szDaumGID == NULL \|\| szUserPassword == NULL )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L145) **return_statement** `return NET_ERROR;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L149) **binary_expression** `DAUM_MAX_GID_LENGTH+1`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L149) **call_expression** `::StringCchCopy( nld.szDaumGID, DAUM_MAX_GID_LENGTH+1, szDaumGID )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L150) **binary_expression** `DAUM_USERPASS+1`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L150) **call_expression** `::StringCchCopy( nld.szUserPass, DAUM_USERPASS+<number>, szUserPassword )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L151) **assignment_expression** `nld.nCheckFlag = nCheckFlag`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L154) **call_expression** `Send((char *) &nld)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L154) **cast_expression** `(char *) &nld`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L154) **return_statement** `return Send((char *) &nld);`

### CNetClient::GspSndLogin — [L161–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L161-L176)

`int CNetClient::GspSndLogin( const TCHAR* szUUID, int nChannel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L165) **binary_expression** `szUUID == NULL`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L165) **if_statement** `if (szUUID == NULL)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L165) **return_statement** `return NET_ERROR;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L167) **assignment_expression** `nChannel = 0`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L167) **binary_expression** `nChannel < 0`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L167) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L167) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L167) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L171) **assignment_expression** `msg.nChannel = nChannel`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L172) **call_expression** `::StringCchCopy( msg.szUUID, GSP_USERID, szUUID )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L175) **call_expression** `Send( (char *) &msg )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L175) **cast_expression** `(char *) &msg`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L175) **return_statement** `return Send( (char *) &msg );`

### CNetClient::TerraSndLogin — [L182–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L182-L194)

`int CNetClient::TerraSndLogin(const char* szTID, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L184) **binary_expression** `szTID == NULL`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L184) **if_statement** `if (szTID == NULL)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L184) **return_statement** `return NET_ERROR;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L186) **assignment_expression** `nChannel = 0`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L186) **binary_expression** `nChannel < 0`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L186) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L186) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L186) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L190) **assignment_expression** `tnld.nChannel = nChannel`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L191) **binary_expression** `TERRA_TID_ENCODE+1`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L191) **call_expression** `::StringCchCopy(tnld.szTID, TERRA_TID_ENCODE+1, szTID)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L193) **call_expression** `Send((char *) &tnld)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L193) **cast_expression** `(char *) &tnld`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L193) **return_statement** `return Send((char *) &tnld);`

### CNetClient::TerraSndPassCheck — [L196–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L196-L208)

`int CNetClient::TerraSndPassCheck( const TCHAR* szUserid, const TCHAR* szUserPassword, int nCheckFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L198) **binary_expression** `szUserPassword == NULL`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L198) **binary_expression** `szUserid == NULL`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L198) **binary_expression** `szUserid == NULL \|\| szUserPassword == NULL`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L198) **if_statement** `if( szUserid == NULL \|\| szUserPassword == NULL )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L198) **return_statement** `return NET_ERROR;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L202) **binary_expression** `TERRA_TLOGIN_NAME+1`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L202) **call_expression** `::StringCchCopy( nld.szTLoginName, TERRA_TLOGIN_NAME+1, szUserid )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L203) **binary_expression** `TERRA_USERPASS+1`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L203) **call_expression** `::StringCchCopy( nld.szUserPass, TERRA_USERPASS+<number>, szUserPassword )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L204) **assignment_expression** `nld.nCheckFlag = nCheckFlag`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L207) **call_expression** `Send((char *) &nld)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L207) **cast_expression** `(char *) &nld`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L207) **return_statement** `return Send((char *) &nld);`

### CNetClient::ExciteSndLogin — [L219–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L219-L236)

`int CNetClient::ExciteSndLogin(const char* szU, const char* szT, const char* szMD5, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L224) **binary_expression** `szMD5 == NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L224) **binary_expression** `szT == NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L224) **binary_expression** `szU == NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L224) **binary_expression** `szU == NULL \|\| szT == NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L224) **binary_expression** `szU == NULL \|\| szT == NULL \|\| szMD5 == NULL`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L224) **if_statement** `if (szU == NULL \|\| szT == NULL \|\| szMD5 == NULL)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L224) **return_statement** `return NET_ERROR;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L226) **assignment_expression** `nChannel = 0`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L226) **binary_expression** `nChannel < 0`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L226) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L226) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L226) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L230) **assignment_expression** `enld.nChannel = nChannel`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L231) **binary_expression** `EXCITE_USER_ID+1`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L231) **call_expression** `::StringCchCopy(enld.szUID, EXCITE_USER_ID+1, szU)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L232) **binary_expression** `EXCITE_TDATE+1`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L232) **call_expression** `::StringCchCopy(enld.szTDATE, EXCITE_TDATE+1, szT)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L233) **binary_expression** `EXCITE_MD5+1`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L233) **call_expression** `::StringCchCopy(enld.szMD5, EXCITE_MD5+1, szMD5)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L235) **call_expression** `Send((char *) &enld)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L235) **cast_expression** `(char *) &enld`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L235) **return_statement** `return Send((char *) &enld);`

### CNetClient::ExciteSndPassCheck — [L239–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L239-L251)

`int CNetClient::ExciteSndPassCheck( const TCHAR* szUserid, const TCHAR* szUserPassword, int nCheckFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L241) **binary_expression** `szUserPassword == NULL`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L241) **binary_expression** `szUserid == NULL`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L241) **binary_expression** `szUserid == NULL \|\| szUserPassword == NULL`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L241) **if_statement** `if( szUserid == NULL \|\| szUserPassword == NULL )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L241) **return_statement** `return NET_ERROR;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L245) **binary_expression** `EXCITE_SEC_ID+1`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L245) **call_expression** `::StringCchCopy( nld.szExciteUserID, EXCITE_SEC_ID+1, szUserid )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L246) **binary_expression** `EXCITE_SEC_PASS+1`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L246) **call_expression** `::StringCchCopy( nld.szUserPass, EXCITE_SEC_PASS+<number>, szUserPassword )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L247) **assignment_expression** `nld.nCheckFlag = nCheckFlag`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L250) **call_expression** `Send((char *) &nld)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L250) **cast_expression** `(char *) &nld`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L250) **return_statement** `return Send((char *) &nld);`

### CNetClient::ThaiSndLogin — [L258–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L258-L287)

`int CNetClient::ThaiSndLogin(const char* userid, const char* userpass, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L262) **assignment_expression** `nChannel = 0`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L262) **binary_expression** `nChannel < 0`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L262) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L262) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L262) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L266) **assignment_expression** `tnld.nChannel = nChannel`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L268) **binary_expression** `USR_ID_LENGTH+1`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L268) **call_expression** `::StringCchCopy(tnld.szUserid, USR_ID_LENGTH+1, userid)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L269) **binary_expression** `USR_PASS_LENGTH+1`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L269) **call_expression** `::StringCchCopy(tnld.szPassword, USR_PASS_LENGTH+<number>, userpass)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L283) **binary_expression** `USR_ID_LENGTH+1`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L283) **call_expression** `m_Tea.encrypt( tnld.szUserid, USR_ID_LENGTH+1 )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L284) **binary_expression** `USR_PASS_LENGTH+1`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L284) **call_expression** `m_Tea.encrypt( tnld.szPassword, USR_PASS_LENGTH+<number> )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L286) **call_expression** `Send((char *) &tnld)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L286) **cast_expression** `(char *) &tnld`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L286) **return_statement** `return Send((char *) &tnld);`

### CNetClient::GsSndLogin — [L293–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L293-L313)

`int CNetClient::GsSndLogin( const char* szUserID, const char* szUserPassword, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L295) **assignment_expression** `nChannel = 0`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L295) **binary_expression** `nChannel < 0`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L295) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L295) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L295) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L299) **assignment_expression** `nld.nChannel = nChannel`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L301) **binary_expression** `GS_USER_ID+1`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L301) **call_expression** `::StringCchCopy(nld.szUserid, GS_USER_ID+1, szUserID)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L302) **binary_expression** `GS_USER_PASS+1`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L302) **call_expression** `::StringCchCopy(nld.szPassword, GS_USER_PASS+<number>, szUserPassword)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L303) **binary_expression** `ENCRYPT_KEY+1`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L303) **call_expression** `::StringCchCopy(nld.szEnCrypt, ENCRYPT_KEY+1, m_szEncryptKey)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L306) **binary_expression** `GS_USER_ID+1`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L306) **call_expression** `m_Tea.encrypt (nld.szUserid, GS_USER_ID+1)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L307) **binary_expression** `GS_USER_PASS+1`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L307) **call_expression** `m_Tea.encrypt (nld.szPassword, GS_USER_PASS+<number>)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L308) **binary_expression** `ENCRYPT_KEY+1`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L308) **call_expression** `m_Tea.encrypt (nld.szEnCrypt, ENCRYPT_KEY+1)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L311) **call_expression** `Send((char *) &nld)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L311) **cast_expression** `(char *) &nld`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L311) **return_statement** `return Send((char *) &nld);`

## Call-name cross-reference candidates
- [`Send`](../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L50), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L75), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L121), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L140), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L154), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L175), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L193), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L207), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L235), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L250), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L286), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L311)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L40), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L66), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L108), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L109), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L137), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L149), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L150), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L172), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L191), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L202), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L203), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L231), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L232), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L233), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L245), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L246), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L268), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L269), [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L301), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L302), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L303)
- [`StringCchLength`](../../symbols/08.md#sym-08480e0441c408150f53afc7affe610739554300): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L96)
- [`asString`](../../symbols/0b.md#sym-0bca93700cfc31e700b32e3cd516c0b3ecb38c8e): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L105)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L108)
- [`encrypt`](../../symbols/dc.md#sym-dc65dfc08b64ac13cf3fcb3e954576bcc619061e): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L47), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L72), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L114), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L283), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L284), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L306), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L307), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L308)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L103)
- [`update`](../../symbols/0a.md#sym-0a25ba5991316bdda4a9b3abcee2106016df28a0): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L103)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L26) `const char* szUserID,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L27) `const char* szUserPassword,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L28) `const char* szRandomPassword,`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L54) `const char* szUserID,`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L55) `const char* szUserPassword,`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L82) `int CNetClient::ChinaSndLogin( const TCHAR* szUserID,`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L83) `const TCHAR* szUserPassword,`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L84) `const TCHAR* szRandomPassword,`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L128) `int CNetClient::DaumSndLogin(const TCHAR* szUUID, int nChannel)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L143) `int CNetClient::DaumSndPassCheck( const TCHAR* szDaumGID, const TCHAR* szUserPassword, int nCheckFlag )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L162) `const TCHAR* szUUID,`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L182) `int CNetClient::TerraSndLogin(const char* szTID, int nChannel)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L196) `int CNetClient::TerraSndPassCheck( const TCHAR* szUserid, const TCHAR* szUserPassword, int nCheckFlag )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L219) `int CNetClient::ExciteSndLogin(const char* szU,`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L220) `const char* szT,`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L221) `const char* szMD5,`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L239) `int CNetClient::ExciteSndPassCheck( const TCHAR* szUserid, const TCHAR* szUserPassword, int nCheckFlag )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L258) `int CNetClient::ThaiSndLogin(const char* userid,`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L259) `const char* userpass,`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClientMsgLogin.cpp#L293) `int CNetClient::GsSndLogin( const char* szUserID, const char* szUserPassword, int nChannel)`
